"""Central configuration for the assistant."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
FAQ_PATH = BASE_DIR / "data" / "faqs.json"
TICKET_DB_PATH = BASE_DIR / "data" / "tickets.db"

# Retrieval
TOP_K = 3
MIN_CONFIDENCE = 0.15          # below this, we don't trust the match -> escalate

# Sentiment (-1 .. +1). At or below this, the customer is upset -> escalate.
ESCALATION_SENTIMENT = -0.5

# Optional LLM
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5")
