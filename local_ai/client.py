"""Small, readable Ollama client using only Python's standard library."""
import http.client
import json

MODELS = ("qwen2.5:1.5b", "qwen2.5:7b")
MAX_RESPONSE = 2_000_000


class LocalAIError(Exception):
    """An expected service or response error."""


class OllamaClient:
    def __init__(self, port=11434, timeout=180):
        # Fixed loopback address: no remote URLs, proxy or redirect handling.
        self.port = port
        self.timeout = timeout

    def _request(self, method, path, payload=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port,
                                         timeout=self.timeout)
        try:
            body = None if payload is None else json.dumps(payload).encode("utf-8")
            headers = {"Content-Type": "application/json"} if body else {}
            conn.request(method, path, body=body, headers=headers)
            response = conn.getresponse()
            if response.status != 200:
                raise LocalAIError(f"Ollama HTTP {response.status}; check service/model.")
            raw = response.read(MAX_RESPONSE + 1)
            if len(raw) > MAX_RESPONSE:
                raise LocalAIError("Response exceeds the size limit.")
            result = json.loads(raw)
            if not isinstance(result, dict) or result.get("error"):
                raise LocalAIError("Unexpected response from Ollama.")
            return result
        except (OSError, http.client.HTTPException, ValueError) as exc:
            raise LocalAIError("Cannot use local Ollama. Check whether it is running; "
                               "a slow model may also time out.") from exc
        finally:
            conn.close()

    def models(self):
        result = self._request("GET", "/api/tags")
        entries = result.get("models")
        if not isinstance(entries, list):
            raise LocalAIError("Invalid model list.")
        return [entry["name"] for entry in entries
                if isinstance(entry, dict) and isinstance(entry.get("name"), str)]

    def chat(self, model, messages):
        if model not in MODELS:
            raise LocalAIError("Choose one of the supported local model tags.")
        result = self._request("POST", "/api/chat", {
            "model": model, "messages": messages, "stream": False,
            "options": {"num_ctx": 4096, "num_predict": 512},
        })
        message = result.get("message")
        answer = message.get("content") if isinstance(message, dict) else None
        if not isinstance(answer, str) or not answer.strip():
            raise LocalAIError("Model returned no usable text.")
        return answer.strip()
