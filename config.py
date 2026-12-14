"""Central configuration for the assistant."""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

FAQ_PATH = BASE_DIR / "faqs.json"
TICKET_DB_PATH = BASE_DIR / "data" / "tickets.db"

TOP_K = 3
MIN_CONFIDENCE = 0.15
ESCALATION_SENTIMENT = -0.5

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-latest")
