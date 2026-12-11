"""Conversation state: no database, no actions, no persistent history."""
SYSTEM = ("You are a helpful local AI assistant. Reply in the user's language. "
          "Be concise. State uncertainty. You have no tools or live web access; "
          "do not claim to have performed actions.")


class Session:
    def __init__(self, client, model):
        self.client = client
        self.model = model
        self.history = []

    def reset(self):
        self.history.clear()

    def ask(self, text):
        text = text.strip()
        if not text or len(text) > 4000:
            raise ValueError("Please enter 1–4000 characters.")
        # Keep at most four recent turns, with a second character budget.
        recent = []
        budget = 6000
        for pair in reversed(self.history[-4:]):
            size = sum(len(item["content"]) for item in pair)
            if size > budget:
                break
            recent[0:0] = pair
            budget -= size
        user = {"role": "user", "content": text}
        messages = [{"role": "system", "content": SYSTEM}, *recent, user]
        answer = self.client.chat(self.model, messages)
        # A failed request never adds a partial conversation turn.
        self.history.append([user, {"role": "assistant", "content": answer}])
        self.history = self.history[-4:]
        return answer
