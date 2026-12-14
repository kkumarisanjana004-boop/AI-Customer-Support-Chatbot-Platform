# 🤖 AI-Powered Customer Support Assistant

An end-to-end customer support chatbot that answers questions from a knowledge base using **TF-IDF retrieval (RAG)**, detects **customer sentiment**, **escalates** unhappy or unanswerable cases to a human by creating **tickets**, and shows live **conversation insights** in a Streamlit dashboard.

It works **out of the box with no API key** (retrieval-only mode). Add an Anthropic API key to switch on LLM-generated, context-grounded answers.

## ✨ Features
- **Knowledge-base retrieval** – TF-IDF + cosine similarity over 20 FAQs (orders, shipping, returns, payments, account, products, technical)
- **Optional LLM answers (RAG)** – Claude answers *only* from retrieved FAQ context to reduce hallucination
- **Sentiment analysis** – lexicon-based scorer with negation and intensifier handling
- **Smart escalation** – human request, negative sentiment, or low confidence -> ticket stored in SQLite
- **Intent detection** – greeting, thanks, goodbye, human request, question
- **Analytics UI** – confidence, sentiment trend, intent and category per message
- **Unit tests** with pytest

## 🏗️ Architecture
```mermaid
flowchart LR
    U[Customer message] --> I[Intent detection]
    I -->|small talk / human request| R[Direct reply or ticket]
    I -->|question| K[TF-IDF retrieval]
    K --> C{Confidence >= threshold?}
    C -->|No| T[Create ticket]
    C -->|Yes| L[LLM answer or top FAQ]
    U --> S[Sentiment score]
    S -->|very negative| T
    L --> A[Reply + insights]
    T --> A
```

## 📁 Project structure
```
ai-customer-support-assistant/
├── app.py                  # Streamlit chat UI
├── requirements.txt
├── .env.example            # copy to .env (optional API key)
├── data/
│   └── faqs.json           # knowledge base (edit/extend this!)
├── src/
│   ├── config.py           # thresholds, paths, model name
│   ├── knowledge_base.py   # TF-IDF retrieval
│   ├── intent.py           # rule-based intents
│   ├── sentiment.py        # lexicon sentiment scorer
│   ├── llm.py              # optional Claude integration
│   ├── tickets.py          # SQLite ticket store
│   └── assistant.py        # orchestrates everything
├── tests/
│   └── test_assistant.py
└── docs/
    └── project_report_template.md
```

## 🚀 Quick start
```bash
git clone https://github.com/<your-username>/ai-customer-support-assistant.git
cd ai-customer-support-assistant

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

streamlit run app.py
```
Optional LLM mode: `cp .env.example .env` and set `ANTHROPIC_API_KEY`.

Run tests: `pytest -q`

## 🧪 Try these messages
| Message | Expected behaviour |
|---|---|
| "How do I track my order?" | Answers from the orders FAQ |
| "My payment failed but money was deducted" | Payments FAQ |
| "Worst service ever, my order is late!!" | Answers + opens a ticket (negative sentiment) |
| "I want to talk to a human" | Creates a ticket |
| "What's the weather today?" | Low confidence -> ticket |

## 🔧 Customising
- Add Q&A pairs to `data/faqs.json` (fields: `id`, `category`, `question`, `answer`, `keywords`).
- Tune `MIN_CONFIDENCE` and `ESCALATION_SENTIMENT` in `src/config.py`.

## 🗺️ Roadmap
- [ ] Sentence-embedding retrieval (sentence-transformers / FAISS)
- [ ] Train a supervised intent classifier on real tickets
- [ ] Replace lexicon sentiment with a transformer model
- [ ] FastAPI backend + Docker
- [ ] Evaluation notebook (precision@k, escalation accuracy)
- [ ] Admin page to resolve tickets and add FAQs

## 🛠️ Tech stack
Python, scikit-learn, pandas, Streamlit, SQLite, Anthropic API (optional), pytest

## 👩‍💻 Author
**Kumari Sanjana** – Final-year CSE student | Aspiring Data / Business Analyst
