import contextlib
import io
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest.mock import Mock, patch

from local_ai.client import LocalAIError, MODELS, OllamaClient
from local_ai.setup import choose_model
from local_ai.__main__ import main


class SetupTests(unittest.TestCase):
    def setUp(self):
        self.client = Mock()
        self.client.models.return_value = []
        self.ask = Mock(side_effect=AssertionError('unexpected prompt'))
        self.say = Mock()

    def choose(self, requested=None, guided=True):
        return choose_model(self.client, requested, guided=guided, ask=self.ask, say=self.say, language='de')

    def test_existing_small(self):
        self.client.models.return_value = [MODELS[0]]
        self.assertEqual(self.choose(), MODELS[0])
        self.client.pull.assert_not_called()

    def test_regression_existing_large(self):
        self.client.models.return_value = [MODELS[1]]
        self.assertEqual(self.choose(), MODELS[1])
        self.client.pull.assert_not_called()
        self.ask.assert_not_called()

    def test_both_choose_large(self):
        self.client.models.return_value = list(MODELS)
        self.ask.side_effect = ['invalid', '2']
        self.assertEqual(self.choose(), MODELS[1])
        self.client.pull.assert_not_called()

    def test_both_default_small(self):
        self.client.models.return_value = list(MODELS)
        self.ask.side_effect = ['']
        self.assertEqual(self.choose(), MODELS[0])

    def test_both_cancel(self):
        self.client.models.return_value = list(MODELS)
        self.ask.side_effect = ['x']
        self.assertIsNone(self.choose())
        self.client.pull.assert_not_called()

    def test_no_model_download_consent(self):
        self.client.models.side_effect = [[], [MODELS[0]]]
        self.ask.side_effect = ['j']
        self.assertEqual(self.choose(), MODELS[0])
        self.client.pull.assert_called_once_with(MODELS[0], progress=self.say)

    def test_no_model_download_refused(self):
        self.ask.side_effect = ['']
        self.assertIsNone(self.choose())
        self.client.pull.assert_not_called()

    def test_noninteractive_never_downloads(self):
        with self.assertRaises(LocalAIError):
            self.choose(guided=False)
        self.client.pull.assert_not_called()
        self.ask.assert_not_called()

    def test_requested_model_not_silently_substituted(self):
        self.client.models.return_value = [MODELS[1]]
        with self.assertRaises(LocalAIError):
            self.choose(MODELS[0], guided=False)
        self.client.pull.assert_not_called()

    def test_download_rechecked(self):
        self.ask.side_effect = ['j']
        with self.assertRaises(LocalAIError):
            self.choose()

    def test_download_error_propagates(self):
        self.ask.side_effect = ['j']
        self.client.pull.side_effect = LocalAIError('network')
        with self.assertRaisesRegex(LocalAIError, 'network'):
            self.choose()

    def test_service_retry(self):
        self.client.models.side_effect = [LocalAIError('offline'), [MODELS[1]]]
        self.ask.side_effect = ['']
        self.assertEqual(self.choose(), MODELS[1])

    def test_service_cancel(self):
        self.client.models.side_effect = LocalAIError('offline')
        self.ask.side_effect = ['x']
        self.assertIsNone(self.choose())
        self.client.pull.assert_not_called()

    def test_service_second_failure(self):
        self.client.models.side_effect = LocalAIError('offline')
        self.ask.side_effect = ['']
        with self.assertRaises(LocalAIError):
            self.choose()

    def test_cloud_model_not_selected(self):
        self.client.models.return_value = ['qwen3:cloud']
        self.ask.side_effect = ['n']
        self.assertIsNone(self.choose())
        self.client.pull.assert_not_called()

    def test_real_model_check_path_reuses_large(self):
        self.client.models.return_value = [MODELS[1]]
        self.client.chat.return_value = 'ready'
        with patch('local_ai.__main__.OllamaClient', return_value=self.client), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(['--check']), 0)
        self.assertIn('OK', out.getvalue())
        self.client.chat.assert_called_once()
        self.assertEqual(self.client.chat.call_args.args[0], MODELS[1])
        self.client.pull.assert_not_called()

    def test_failed_check_returns_error(self):
        self.client.models.return_value = [MODELS[0]]
        self.client.chat.side_effect = LocalAIError('failed')
        with patch('local_ai.__main__.OllamaClient', return_value=self.client), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(['--check']), 1)


class PullHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        self.server.request_path = self.path
        self.server.payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        if self.server.mode == 'redirect':
            self.send_response(302)
            self.send_header('Location', 'https://example.invalid/')
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        entries = [{'status':'pulling', 'total':100, 'completed':50}]
        if self.server.mode == 'ok':
            entries.append({'status':'success'})
        elif self.server.mode == 'error':
            entries.append({'error':'disk full'})
        elif self.server.mode == 'bad':
            self.wfile.write(b'not-json\n')
            return
        for item in entries:
            self.wfile.write((json.dumps(item)+'\n').encode())


class PullTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(('127.0.0.1', 0), PullHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.client = OllamaClient(port=cls.server.server_port, timeout=2)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def test_stream_progress_and_payload(self):
        self.server.mode = 'ok'
        progress = []
        self.client.pull(MODELS[0], progress.append)
        self.assertIn('Download: 50%', progress)
        self.assertEqual(progress[-1], 'Download OK')
        self.assertEqual(self.server.request_path, '/api/pull')
        self.assertEqual(self.server.payload, {'model': MODELS[0], 'stream': True})

    def test_server_error(self):
        self.server.mode = 'error'
        with self.assertRaises(LocalAIError):
            self.client.pull(MODELS[0], lambda _: None)

    def test_incomplete_stream(self):
        self.server.mode = 'incomplete'
        with self.assertRaisesRegex(LocalAIError, 'without success'):
            self.client.pull(MODELS[0], lambda _: None)

    def test_bad_json(self):
        self.server.mode = 'bad'
        with self.assertRaises(LocalAIError):
            self.client.pull(MODELS[0], lambda _: None)

    def test_redirect_rejected(self):
        self.server.mode = 'redirect'
        with self.assertRaisesRegex(LocalAIError, '302'):
            self.client.pull(MODELS[0], lambda _: None)

    def test_unknown_model_rejected(self):
        with self.assertRaises(LocalAIError):
            self.client.pull('anything:cloud', lambda _: None)
