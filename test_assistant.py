import pytest

from src import config
from src.assistant import SupportAssistant
from src.knowledge_base import KnowledgeBase
from src.llm import LLMClient
from src.sentiment import score_sentiment
from src.tickets import TicketStore


class NoLLM(LLMClient):
    def __init__(self):
        self.client = None


@pytest.fixture()
def bot(tmp_path):
    return SupportAssistant(KnowledgeBase(config.FAQ_PATH), TicketStore(tmp_path / "t.db"), NoLLM())


def test_retrieval_track_order(bot):
    r = bot.respond("how can I track my order?")
    assert r.category == "orders"
    assert "Track" in r.answer
    assert not r.escalated


def test_retrieval_refund(bot):
    r = bot.respond("when will I get my money back refund")
    assert r.category == "returns"


def test_greeting(bot):
    assert bot.respond("hello").intent == "greeting"


def test_human_request_creates_ticket(bot):
    r = bot.respond("I want to talk to a human agent")
    assert r.escalated and r.ticket_id
    assert len(bot.tickets.list_open()) == 1


def test_unknown_question_escalates(bot):
    r = bot.respond("what is the airspeed velocity of a swallow")
    assert r.escalated


def test_angry_customer_escalates(bot):
    r = bot.respond("This is the worst service ever, my order is delayed and I am very angry!!")
    assert r.sentiment < 0
    assert r.escalated


def test_sentiment_negation():
    assert score_sentiment("this is not good") < 0
    assert score_sentiment("great, thanks") > 0
