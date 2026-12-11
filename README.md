# Data Whisperer — Build Your Own AI

**Don't just use AI. Build your own.**

[Deutsche Anleitung](README.de.md) · [How it works](docs/ARCHITECTURE.md) · [Learning path](docs/LEARNING_PATH.md)

A small, readable starting point for building a local AI assistant with Python and Ollama. This is a learning project, not another feature-heavy JARVIS clone or a claim to have trained a new language model.

## Why another AI project?

Many excellent assistants already offer more features. This project deliberately starts with less: a short, inspectable Python client, an explicit local model choice, a temporary conversation history and reproducible tests. The goal is to understand each component before adding the next one. No paid AI API, no API key and no third-party Python packages are needed for the starter itself.

This is a design choice, not a measured superiority claim. Installation time, usability and performance have not yet been benchmarked against competing projects.

## Quick start (Windows)

1. Extract the complete project into a separate folder and double-click `START_WINDOWS.bat`.
2. If Python 3.12+ or Ollama is missing, follow the instructions in the window. Install them from their official sites ([Python](https://www.python.org/downloads/), [Ollama](https://ollama.com/download/windows)). Start Ollama from the Windows Start menu. Neither application is silently installed or updated by this starter.
3. The starter reuses a supported installed model. If both Qwen tags are present, choose one. If neither is present, approve the approximately 1 GB download of `qwen2.5:1.5b`. Internet and sufficient disk space are required for downloads. Existing models are not removed.
4. A real local response check runs before the chat opens. Type `/reset` to clear the conversation or `/exit` to stop.

For local-only operation, set the Windows user environment variables `OLLAMA_NO_CLOUD=1` and `OLLAMA_HOST=127.0.0.1:11434`, then fully quit and restart Ollama. See the [official configuration guide](https://docs.ollama.com/faq). This affects Ollama for the current Windows user, including other clients. Do not expose its port to your network. The starter does not modify these settings automatically; disconnect the network for a strict offline trial.

For the command-line learning path, open a terminal in the project directory:

```powershell
py -3.12 -m local_ai --setup
py -3.12 -m local_ai --check
py -3.12 -m local_ai --model qwen2.5:7b
```

`--setup` is interactive and asks before requesting a download through the local Ollama API. Without `--setup`, the program never requests a model download. `--check` alone sends one short synthetic prompt and exits; it does not judge answer quality. The launcher defaults to German, `START_WINDOWS.bat --language en` selects English. The model library lists roughly 1 GB for 1.5B and 4.7 GB for 7B: [Qwen model library](https://ollama.com/library/qwen2.5). Ollama and Python need extra disk space.
## Quick start (Linux)

Install Python 3.12+ and [Ollama](https://docs.ollama.com/linux), and make sure Ollama is running. Open a terminal in the extracted project directory:

```bash
python3 -m local_ai --setup
python3 -m local_ai --check
```

Linux Mint 22.3 has been tested. macOS remains untested.

## Try it

Ask for a simple explanation, then ask a follow-up. Read `local_ai/client.py` to see the JSON request; change the assistant instructions in `local_ai/session.py` and restart. Try `/reset` and compare the results. The model may make mistakes, and instructions do not guarantee truthful answers.

## Test it

```powershell
py -3.12 -m unittest discover -s tests -v
```

35 automated tests use local fake HTTP servers or mock clients, without a model download or external network access. They cover model reuse, consent, retry, download progress and errors as well as chat. The workflow in `.github/workflows/tests.yml` is prepared for Windows and Linux CI, including a Windows launcher help smoke test; all three initial GitHub workflow runs (main, v0.1.0 and v0.1.1) completed successfully. `--check` is a separate real-model connectivity test. For a real offline check, disconnect Wi-Fi and Ethernet after model setup, then run `--check` again.

## Boundaries

The Python client targets only `127.0.0.1` and does not follow redirects or use a proxy. It writes no chat history to disk. This is not a firewall or an audit of Ollama, the OS or other apps. Ollama can update itself and may retain its own logs; disable its cloud features and disconnect the network for a strict offline trial. No voice, persistent memory, file access, tools, web browsing or autonomous execution is included. Electricity, hardware and downloads are not free simply because no paid API is used.

## Project context

Created as an AI-assisted software engineering learning project under the Data Whisperer brand. The public starter is intentionally separate from a broader private local-AI development initiative. The present Git history starts with this scaffold, not the earlier private prototypes. See [development notes](docs/LEARNING_PATH.md).

**Status:** v0.1.1 — early learning release candidate. See [release checklist](docs/RELEASE_CHECKLIST.md).

### Validation (2026-12-11)

- Windows: starter launch and chat confirmed by the project owner on an existing Ollama installation.
- Linux Mint 22.3, Python 3.12.3, 8 GB RAM, CPU-only: real local chat confirmed with Qwen 2.5 1.5B; 35 automated tests passed.
- Linux check with Wi-Fi disabled, as confirmed by the owner: local response in 1.7 seconds, exit code 0. This is a single short check, not a performance benchmark or a network security audit.
- GitHub Actions: three initial workflow runs successful.
- Independent beginner onboarding and broader clean-install testing remain open.

## License

The starter source code and documentation are offered under the [MIT License](LICENSE), to the extent of the applicable rights. Ollama and Qwen are separate third-party projects and retain their own licenses. Models are not distributed in this repository.
