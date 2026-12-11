"""Run with: python -m local_ai"""
import argparse
import sys
import time
from .client import LocalAIError, MODELS, OllamaClient
from .session import Session
from .setup import choose_model


def terminal_text(text):
    """Drop terminal control characters from untrusted model output."""
    return ''.join(c for c in text if c in '\n\t' or (ord(c) >= 32 and not 127 <= ord(c) <= 159))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Data Whisperer | Local AI Starter")
    parser.add_argument("--model", choices=MODELS, default=None)
    parser.add_argument("--check", action="store_true", help="Check a real local response and exit")
    parser.add_argument("--setup", action="store_true", help="Guide setup and check the selected model")
    parser.add_argument("--language", choices=('de', 'en'), default='en')
    args = parser.parse_args(argv)

    def tr(de, en):
        return de if args.language == 'de' else en

    client = OllamaClient()
    try:
        print('Data Whisperer | Build Your Own AI | v0.1.1')
        model = choose_model(client, args.model, guided=args.setup, language=args.language)
        if model is None:
            return 2 if args.check else 0
        print(tr(f'Lokales Modell: {model}', f'Local model: {model}'))
        if args.check or args.setup:
            print(tr('Funktionstest: Modell wird geladen ...', 'Self-check: loading model ...'), flush=True)
            start = time.monotonic()
            reply = Session(client, model).ask('Reply briefly with: Local AI is ready.')
            elapsed = time.monotonic() - start
            print(tr(f'OK - Lokale Antwort erhalten ({elapsed:.1f} s): ',
                     f'OK - Local response received ({elapsed:.1f} s): ') + terminal_text(reply))
            if args.check:
                return 0
        session = Session(client, model)
        print(tr('/reset = Chat leeren, /exit = beenden', '/reset = clear chat, /exit = quit'))
        while True:
            text = input(tr('\nDu > ', '\nYou > ')).strip()
            if text == '/exit':
                return 0
            if text == '/reset':
                session.reset()
                print(tr('Verlauf geloescht.', 'Conversation cleared.'))
                continue
            if not text:
                continue
            try:
                print(tr('KI > ', 'AI > ') + terminal_text(session.ask(text)))
            except (LocalAIError, ValueError) as exc:
                print(tr('Fehler bei der Antwort: ', 'Error: ') + terminal_text(str(exc)), file=sys.stderr)
    except (EOFError, KeyboardInterrupt):
        print(tr('\nBeendet.', '\nBye.'))
        return 0
    except LocalAIError as exc:
        print(tr('Start fehlgeschlagen. Pruefe Ollama, Internet (nur Download) und Speicher.\nDetails: ',
                 'Startup failed. Check Ollama, internet (download only) and disk space.\nDetails: ')
              + terminal_text(str(exc)), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
