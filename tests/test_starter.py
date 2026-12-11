import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest.mock import Mock
from local_ai.client import LocalAIError, MODELS, OllamaClient
from local_ai.session import Session
from local_ai.__main__ import terminal_text


class FakeOllama(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, body, status=200):
        self.send_response(status)
        if status == 302:
            self.send_header('Location', 'https://example.invalid/')
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def do_GET(self):
        self.reply({'models': [{'name': MODELS[0]}]})

    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        self.server.last_request = request
        if self.server.mode == 'redirect':
            self.reply({}, 302)
        elif self.server.mode == 'missing':
            self.reply({}, 404)
        elif self.server.mode == 'empty':
            self.reply({'message': {'content': ''}})
        else:
            self.reply({'message': {'content': 'Moin!'}})


class ClientTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(('127.0.0.1', 0), FakeOllama)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.client = OllamaClient(port=cls.server.server_port, timeout=2)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def setUp(self):
        self.server.mode = 'ok'

    def test_list_models(self):
        self.assertEqual(self.client.models(), [MODELS[0]])

    def test_chat_http_payload(self):
        messages = [{'role': 'user', 'content': 'Hallo'}]
        self.assertEqual(self.client.chat(MODELS[0], messages), 'Moin!')
        self.assertEqual(self.server.last_request['messages'], messages)
        self.assertFalse(self.server.last_request['stream'])

    def test_unknown_model(self):
        with self.assertRaises(LocalAIError):
            self.client.chat('example:cloud', [])

    def test_redirect_rejected(self):
        self.server.mode = 'redirect'
        with self.assertRaisesRegex(LocalAIError, '302'):
            self.client.chat(MODELS[0], [])

    def test_missing_model(self):
        self.server.mode = 'missing'
        with self.assertRaisesRegex(LocalAIError, '404'):
            self.client.chat(MODELS[0], [])

    def test_empty_response(self):
        self.server.mode = 'empty'
        with self.assertRaises(LocalAIError):
            self.client.chat(MODELS[0], [])


class SessionTests(unittest.TestCase):
    def setUp(self):
        self.client = Mock()
        self.client.chat.return_value = 'Antwort'
        self.session = Session(self.client, MODELS[0])

    def test_follow_up(self):
        self.session.ask('Mein Name ist Ada.')
        self.session.ask('Wie heisse ich?')
        messages = self.client.chat.call_args.args[1]
        self.assertEqual(messages[1]['content'], 'Mein Name ist Ada.')
        self.assertEqual(messages[2]['role'], 'assistant')

    def test_reset(self):
        self.session.ask('Hallo')
        self.session.reset()
        self.assertEqual(self.session.history, [])

    def test_bounds(self):
        for i in range(10):
            self.session.ask(str(i))
        self.assertEqual(len(self.session.history), 4)

    def test_invalid_input(self):
        for text in ('  ', 'a'*4001):
            with self.assertRaises(ValueError):
                self.session.ask(text)
        self.client.chat.assert_not_called()

    def test_failed_request_no_history(self):
        self.client.chat.side_effect = LocalAIError('broken')
        with self.assertRaises(LocalAIError):
            self.session.ask('Hello')
        self.assertEqual(self.session.history, [])

    def test_terminal_controls_removed(self):
        self.assertEqual(terminal_text('Hi\x1b[2J\x07\n'), 'Hi[2J\n')


if __name__ == '__main__':
    unittest.main()
