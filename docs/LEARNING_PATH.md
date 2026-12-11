# Learning path / Entwicklungsschritte

The aim is to learn software engineering through one small local AI application. The commits in this repository record the actual creation of this new starter, not a reconstruction of private development dates.

| Stage | Exercise | Evidence |
|---|---|---|
| 01 | Run a downloaded model through Ollama | `ollama run qwen2.5:1.5b` |
| 02 | Send a JSON chat request in Python | `client.py` and the real local `--check` |
| 03 | Maintain a short conversation | `session.py` and `/reset` |
| 04 | Handle errors and test the interface | `tests/test_starter.py` |
| 05 | Make setup repeatable | Windows launcher and bilingual README |
| 06 | Change one feature yourself | Modify the system instruction and rerun tests |

Suggested extension: add a `--language` option for the instruction text, then write a unit test. Do not add a cloud service or system-command execution just to increase feature count.

The project originated from an interest in developing local AI applications and grew into a wider private initiative. The separate public starter demonstrates a small, explainable foundation. Its code was substantially produced with AI assistance; the project owner directs requirements and will review and validate the application on real hardware. No claims are made about skills or results not independently demonstrated.
