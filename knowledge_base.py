"""Knowledge base: TF-IDF retrieval over a JSON list of FAQs."""
import json
from dataclasses import dataclass
from pathlib import Path
from typing import List

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class Match:
    id: str
    category: str
    question: str
    answer: str
    score: float


class KnowledgeBase:
    def __init__(self, path: Path):
        self.faqs = json.loads(Path(path).read_text(encoding="utf-8"))
        corpus = [
            f"{f['question']} {' '.join(f.get('keywords', []))} {f['answer']}"
            for f in self.faqs
        ]
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2), stop_words="english", sublinear_tf=True
        )
        self.matrix = self.vectorizer.fit_transform(corpus)

    def search(self, query: str, top_k: int = 3) -> List[Match]:
        if not query.strip():
            return []
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix).ravel()
        ranked = scores.argsort()[::-1][:top_k]
        return [
            Match(
                id=self.faqs[i]["id"],
                category=self.faqs[i]["category"],
                question=self.faqs[i]["question"],
                answer=self.faqs[i]["answer"],
                score=float(scores[i]),
            )
            for i in ranked
            if scores[i] > 0
        ]
