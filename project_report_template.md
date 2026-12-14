# Project Report – AI-Powered Customer Support Assistant

## 1. Problem statement
Support teams spend most of their time on repetitive questions. Goal: automate FAQs, detect upset customers, and hand over to humans when needed.

## 2. Approach
1. Knowledge base of FAQs -> TF-IDF vectors
2. Cosine-similarity retrieval for each customer query
3. Optional LLM answers grounded in retrieved context (RAG)
4. Lexicon sentiment + confidence threshold -> escalation rules
5. SQLite tickets + Streamlit dashboard

## 3. Results (fill in after testing)
- Test queries tried: __
- Correct-answer rate (top-1): __ %
- Correct escalations: __ / __

## 4. Limitations
- TF-IDF misses synonyms; lexicon sentiment misses sarcasm.

## 5. Future work
See README roadmap.
