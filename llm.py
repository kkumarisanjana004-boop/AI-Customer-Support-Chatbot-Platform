"""Optional LLM layer. If no API key is set, the assistant falls back to
returning the best-matching FAQ answer (retrieval-only mode)."""
from typing import List, Optional

from . import config
from .knowledge_base import Match

SYSTEM_PROMPT = (
    "You are a friendly, concise customer support assistant. Answer ONLY using the "
    "provided knowledge-base context. If the context does not contain the answer, say "
    "you are not sure and offer to connect the customer to a human agent. "
    "Keep replies under 120 words. Do not invent policies, prices or dates."
)


class LLMClient:
    def __init__(self):
        self.client = None
        if config.ANTHROPIC_API_KEY:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)
            except ImportError:
                self.client = None

    @property
    def enabled(self) -> bool:
        return self.client is not None

    def generate(self, question: str, matches: List[Match], history: Optional[list] = None) -> Optional[str]:
        if not self.enabled:
            return None
        context = "\n\n".join(f"Q: {m.question}\nA: {m.answer}" for m in matches)
        messages = list(history or [])[-6:]
        messages.append({
            "role": "user",
            "content": f"Knowledge-base context:\n{context}\n\nCustomer question: {question}",
        })
        try:
            resp = self.client.messages.create(
                model=config.ANTHROPIC_MODEL,
                max_tokens=400,
                system=SYSTEM_PROMPT,
                messages=messages,
            )
            return resp.content[0].text.strip()
        except Exception:
            return None  # any API failure -> graceful fallback
