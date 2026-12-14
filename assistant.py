"""Orchestrates intent detection, retrieval, sentiment, LLM and escalation."""
from dataclasses import dataclass, field
from typing import List, Optional

import config
from intent import detect_intent
from knowledge_base import KnowledgeBase, Match
from llm import LLMClient
from sentiment import label, score_sentiment
from tickets import TicketStore


@dataclass
class Response:
    answer: str
    intent: str
    sentiment: float
    sentiment_label: str
    confidence: float = 0.0
    category: Optional[str] = None
    sources: List[Match] = field(default_factory=list)
    escalated: bool = False
    ticket_id: Optional[int] = None
    used_llm: bool = False


class SupportAssistant:
    def __init__(self, kb: KnowledgeBase, tickets: TicketStore, llm: Optional[LLMClient] = None):
        self.kb = kb
        self.tickets = tickets
        self.llm = llm or LLMClient()

    def _escalate(self, message: str, reason: str, sentiment: float) -> int:
        return self.tickets.create(message, reason, sentiment)

    def respond(self, message: str, history: Optional[list] = None) -> Response:
        message = message.strip()
        if not message:
            return Response("Please enter a message so I can help.", "question", 0.0, "neutral")

        sent = score_sentiment(message)
        base = dict(sentiment=sent, sentiment_label=label(sent))
        intent = detect_intent(message)

        if intent == "greeting":
            return Response("Hi there! 👋 I'm your support assistant. Ask me about orders, shipping, returns, payments or your account.", intent, **base)
        if intent == "thanks":
            return Response("You're welcome! Is there anything else I can help with?", intent, **base)
        if intent == "goodbye":
            return Response("Thanks for contacting us. Have a great day!", intent, **base)
        if intent == "human_request":
            ticket_id = self._escalate(message, "customer asked for a human", sent)
            return Response(f"Of course — I've created ticket #{ticket_id}. A human agent can follow up through your support team.",
                            intent, escalated=True, ticket_id=ticket_id, **base)

        matches = self.kb.search(message, config.TOP_K)
        confidence = matches[0].score if matches else 0.0
        category = matches[0].category if matches else None

        if confidence < config.MIN_CONFIDENCE:
            ticket_id = self._escalate(message, "low confidence answer", sent)
            return Response(
                f"I'm not confident enough to answer that, so I've created support ticket #{ticket_id}.",
                intent, confidence=confidence, category=category, sources=matches,
                escalated=True, ticket_id=ticket_id, **base)

        answer = self.llm.generate(message, matches, history)
        used_llm = answer is not None
        if answer is None:
            answer = matches[0].answer

        escalated, ticket_id = False, None
        if sent <= config.ESCALATION_SENTIMENT:
            ticket_id = self._escalate(message, "negative sentiment", sent)
            escalated = True
            answer = f"I'm sorry for the trouble. {answer}\n\nI've created support ticket #{ticket_id} for human follow-up."

        return Response(answer, "question", confidence=confidence, category=category,
                        sources=matches, escalated=escalated, ticket_id=ticket_id,
                        used_llm=used_llm, **base)
