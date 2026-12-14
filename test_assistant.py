import pytest

import config
from assistant import SupportAssistant
from knowledge_base import KnowledgeBase
from llm import LLMClient
from sentiment import score_sentiment
from tickets import TicketStore


class NoLLM(LLMClient):
    def __init__(self):
        self.client = None


@pytest.fixture()
def bot(tmp_path):
    return SupportAssistant(KnowledgeBase(config.FAQ_PATH), TicketStore(tmp_path / "nested" / "tickets.db"), NoLLM())


def test_retrieval_track_order(bot):
    response = bot.respond("how can I track my order?")
    assert response.category == "orders"
    assert "Track" in response.answer
    assert not response.escalated


def test_retrieval_refund(bot):
    response = bot.respond("when will I get my money back refund")
    assert response.category == "returns"


def test_greeting(bot):
    assert bot.respond("hello").intent == "greeting"


def test_human_request_creates_ticket(bot):
    response = bot.respond("I want to talk to a human agent")
    assert response.escalated and response.ticket_id
    assert len(bot.tickets.list_open()) == 1


def test_unknown_question_escalates(bot):
    response = bot.respond("what is the airspeed velocity of a swallow")
    assert response.escalated


def test_angry_customer_escalates(bot):
    response = bot.respond("This is the worst service ever, my order is delayed and I am very angry!!")
    assert response.sentiment < 0
    assert response.escalated


def test_sentiment_negation():
    assert score_sentiment("this is not good") < 0
    assert score_sentiment("great, thanks") > 0


def test_blank_message_does_not_create_ticket(bot):
    response = bot.respond("   ")
    assert response.answer
    assert not response.escalated
