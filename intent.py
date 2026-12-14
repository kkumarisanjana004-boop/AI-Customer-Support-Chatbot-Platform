"""Rule-based detection of conversational intents (greeting, human request...)."""
import re

PATTERNS = {
    "human_request": r"\b(human|agent|representative|real person|talk to (someone|a person)|customer care|supervisor|manager)\b",
    "greeting": r"^\s*(hi|hello|hey|good (morning|afternoon|evening)|namaste)\b",
    "thanks": r"\b(thanks|thank you|thx|appreciate)\b",
    "goodbye": r"\b(bye|goodbye|see you|that'?s all)\b",
}


def detect_intent(text: str) -> str:
    """Return a conversational intent, or 'question' if it needs the knowledge base."""
    t = text.lower().strip()
    for intent in ("human_request", "greeting", "goodbye"):
        if re.search(PATTERNS[intent], t):
            # a long message that merely starts with "hi" is still a question
            if intent == "greeting" and len(t.split()) > 6:
                continue
            return intent
    if re.search(PATTERNS["thanks"], t) and len(t.split()) <= 6:
        return "thanks"
    return "question"
