"""Run with: python -m local_ai"""
import argparse
import sys
import time
from .client import LocalAIError, MODELS, OllamaClient
from .session import Session


def terminal_text(text):
    """Drop terminal control characters from untrusted model output."""
    return ''.join(c for c in text if c in '\n\t' or (ord(c) >= 32 and not 127 <= ord(c) <= 159))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Data Whisperer | Local AI Starter")
    parser.add_argument("--model", choices=MODELS, default=MODELS[0])
    parser.add_argument("--check", action="store_true", help="Check the model and make a real local request")
    args = parser.parse_args(argv)
    client = OllamaClient()
    try:
        if args.model not in client.models():
            print(f"Model missing. Run: ollama pull {args.model}", file=sys.stderr)
            return 1
        session = Session(client, args.model)
        if args.check:
            start = time.monotonic()
            reply = session.ask("Reply briefly with: Local AI is ready.")
            print(f"Local response received in {time.monotonic()-start:.1f} s: {terminal_text(reply)}")
            return 0
        print(f"Data Whisperer | Build Your Own AI | {args.model}\n/reset = clear chat, /exit = quit")
        while True:
            text = input("\nYou > ").strip()
            if text == "/exit":
                return 0
            if text == "/reset":
                session.reset()
                print("Conversation cleared.")
                continue
            if not text:
                continue
            try:
                print("AI > " + terminal_text(session.ask(text)))
            except (LocalAIError, ValueError) as exc:
                print(f"Error: {exc}", file=sys.stderr)
    except (EOFError, KeyboardInterrupt):
        print("\nBye.")
        return 0
    except LocalAIError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
