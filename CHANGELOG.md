# Changelog

## Unreleased – Publication preparation

- Add MIT license for the starter source and documentation.
- Document successful Windows and Linux smoke tests, Linux Wi-Fi-off check and initial GitHub Actions runs.
- No application code changes.

## v0.1.1 – Guided first-run setup

- Fix: reuse an installed supported 7B model instead of requiring a second download.
- Add model choice, explicit download consent, progress and post-download check.
- Add a real-model smoke test before interactive guided chat.
- Improve Windows Python detection and missing-prerequisite guidance.
- Add German/English startup and chat controls; technical diagnostic details may remain English.
- Add 23 regression and setup tests (35 total). Windows and real offline tests remain pending.

## 0.1.0 — Starter review candidate

- Minimal local Ollama API client and two explicit Qwen model choices.
- CLI with temporary history and real-model connectivity check.
- Windows launcher, German and English setup guides, architecture and learning notes.
- 12 local automated tests; CI workflow prepared (not yet executed on GitHub).

This is the first independent starter release candidate. Earlier private project versions are deliberately not included.
