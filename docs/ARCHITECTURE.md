# Architecture / Architektur

```mermaid
flowchart LR
    U[User / Nutzer] --> C[Python CLI]
    C --> S[Session: temporary context]
    S --> A[HTTP client: loopback only]
    A --> O[Ollama at 127.0.0.1:11434]
    O --> M[Downloaded Qwen model]
```

| File | Responsibility |
|---|---|
| `local_ai/__main__.py` | CLI, model selection, connectivity test, error messages |
| `local_ai/setup.py` | First-run model selection and explicit download consent |
| `local_ai/session.py` | System instructions and bounded in-memory chat state |
| `local_ai/client.py` | HTTP and JSON, model list, chat response validation |
| `tests/` | Chat and setup tests using local HTTP simulations and mocks |
| `START_WINDOWS.bat` | Launch from Windows Explorer |

## Design decisions

- Standard library only: fewer dependencies for learners, no pip installation.
- Explicit allowlist of two model tags: no arbitrary remote endpoints or cloud model selection. A local Ollama installation remains a separate trust boundary.
- Model pulls are streamed with bounded status lines, explicit consent and an allowlisted model name; success is followed by a fresh model-list check.
- Non-streaming chat output: easier to understand and debug; slower perceived responsiveness.
- Temporary history: four recent conversation pairs and a character budget. Not an exact tokenizer limit and not long-term memory.
- No tools: model text remains text; there is no shell execution.
- HTTP redirects rejected, output size bounded and terminal control characters filtered. These are limited safeguards, not a security certification.

API references: [chat](https://docs.ollama.com/api/chat), [list models](https://docs.ollama.com/api/tags), [local settings](https://docs.ollama.com/faq).
