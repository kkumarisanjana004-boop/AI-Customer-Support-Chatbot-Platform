"""Tiny lexicon-based sentiment scorer (no model download needed).

Returns a score in [-1, 1]. Handles simple negation ("not good") and
intensifiers ("very bad"). Good enough to detect angry customers.
"""
import re

POSITIVE = {
    "good", "great", "love", "excellent", "amazing", "thanks", "thank", "awesome",
    "happy", "perfect", "helpful", "nice", "wonderful", "satisfied", "fast", "easy",
}
NEGATIVE = {
    "bad", "terrible", "worst", "awful", "angry", "horrible", "useless", "broken",
    "late", "delay", "delayed", "scam", "fraud", "rude", "disappointed", "unacceptable",
    "refund", "complaint", "cheated", "damaged", "wrong", "never", "waste", "pathetic",
    "frustrated", "annoyed", "ridiculous", "stolen", "missing",
}
NEGATIONS = {"not", "no", "never", "isn't", "wasn't", "don't", "didn't", "can't", "won't"}
INTENSIFIERS = {"very", "extremely", "really", "so", "totally", "absolutely"}


def score_sentiment(text: str) -> float:
    words = re.findall(r"[a-z']+", text.lower())
    total, hits = 0.0, 0
    for i, w in enumerate(words):
        val = 1.0 if w in POSITIVE else -1.0 if w in NEGATIVE else 0.0
        if val == 0.0:
            continue
        prev = words[max(0, i - 2):i]
        if any(p in NEGATIONS for p in prev) and w != "never":
            val = -val
        if any(p in INTENSIFIERS for p in prev):
            val *= 1.5
        total += val
        hits += 1
    if hits == 0:
        return 0.0
    exclaim_boost = 0.1 if text.count("!") >= 2 and total < 0 else 0.0
    score = total / hits - exclaim_boost
    return max(-1.0, min(1.0, score))


def label(score: float) -> str:
    if score <= -0.25:
        return "negative"
    if score >= 0.25:
        return "positive"
    return "neutral"
