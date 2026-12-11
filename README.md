# Data Whisperer — Build Your Own AI

**Don't just use AI. Build your own.**

[Deutsche Anleitung](README.de.md) · [How it works](docs/ARCHITECTURE.md) · [Learning path](docs/LEARNING_PATH.md)

A small, readable starting point for building a local AI assistant with Python and Ollama. This is a learning project, not another feature-heavy JARVIS clone or a claim to have trained a new language model.

## Why another AI project?

Many excellent assistants already offer more features. This project deliberately starts with less: a short, inspectable Python client, an explicit local model choice, a temporary conversation history and reproducible tests. The goal is to understand each component before adding the next one. No paid AI API, no API key and no third-party Python packages are needed for the starter itself.

This is a design choice, not a measured superiority claim. Installation time, usability and performance have not yet been benchmarked against competing projects.

## Quick start (Windows)

1. Install [Python 3.12](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download/windows) from their official sites. Start Ollama. Internet is required to obtain these dependencies and the model.
2. For local-only operation, set the Windows user environment variables `OLLAMA_NO_CLOUD=1` and `OLLAMA_HOST=127.0.0.1:11434`, then fully quit and restart Ollama. See the [official configuration guide](https://docs.ollama.com/faq). This affects Ollama for the current Windows user, including other clients. Do not expose its port to your network.
3. Extract this repository into its own folder. Open a terminal there and run:

```powershell
ollama pull qwen2.5:1.5b
py -3.12 -m local_ai --check
py -3.12 -m local_ai
```

Alternatively double-click `START_WINDOWS.bat` after installing the model. Type `/reset` to clear the conversation or `/exit` to stop. If `ollama` is not recognized, reopen the terminal after installation.

Already have the 7B variant? Use `py -3.12 -m local_ai --model qwen2.5:7b` (or `ollama pull qwen2.5:7b` if missing). The [model library](https://ollama.com/library/qwen2.5) lists approximately 1 GB for the 1.5B model and 4.7 GB for the 7B model. Model storage is not the same as runtime memory; the smaller model may be less reliable. Python and Ollama require additional disk space. Linux/macOS users can replace `py -3.12` with `python3` if Python 3.12+ and Ollama are installed; these platforms are not part of a verified deployment yet.

## Try it

Ask for a simple explanation, then ask a follow-up. Read `local_ai/client.py` to see the JSON request; change the assistant instructions in `local_ai/session.py` and restart. Try `/reset` and compare the results. The model may make mistakes, and instructions do not guarantee truthful answers.

## Test it

```powershell
py -3.12 -m unittest discover -s tests -v
```

Tests use an in-process fake HTTP server or mock client, without a model download or external network access. The workflow in `.github/workflows/tests.yml` is prepared for Windows and Linux CI; it has not yet run on GitHub. `--check` is a separate real-model connectivity test. For a real offline check, disconnect Wi-Fi and Ethernet after model setup, then run `--check` again.

## Boundaries

The Python client targets only `127.0.0.1` and does not follow redirects or use a proxy. It writes no chat history to disk. This is not a firewall or an audit of Ollama, the OS or other apps. Ollama can update itself and may retain its own logs; disable its cloud features and disconnect the network for a strict offline trial. No voice, persistent memory, file access, tools, web browsing or autonomous execution is included. Electricity, hardware and downloads are not free simply because no paid API is used.

## Project context

Created as an AI-assisted software engineering learning project under the Data Whisperer brand. The public starter is intentionally separate from a broader private local-AI development initiative. The present Git history starts with this scaffold, not the earlier private prototypes. See [development notes](docs/LEARNING_PATH.md).

**Status:** v0.1.0, private review candidate. Distribution license and live Windows/offline checks pending. See [release checklist](docs/RELEASE_CHECKLIST.md). Third-party software and models retain their own licenses.
