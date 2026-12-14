# AI-Powered Customer Support Assistant

A Streamlit customer-support chatbot portfolio project. It searches a local FAQ knowledge base with TF-IDF and cosine similarity, estimates sentiment with a small rule-based lexicon, and creates SQLite tickets when a customer requests a human agent, the query has low retrieval confidence, or sentiment is strongly negative.

The app runs in **retrieval-only mode without an API key**. An optional Anthropic integration can generate responses grounded in retrieved FAQ context.

## Features

- TF-IDF FAQ retrieval and top-match confidence score.
- Optional context-grounded Anthropic response generation.
- Rule-based intent detection and lexicon sentiment scoring.
- Human escalation and persistent SQLite ticket storage.
- Streamlit chat interface and conversation-insights panel.
- Pytest unit tests.

## Project structure

This repository currently uses a **flat root-level layout**:

```text
.
├── app.py
├── assistant.py
├── config.py
├── env.example
├── faqs.json
├── intent.py
├── knowledge_base.py
├── llm.py
├── sentiment.py
├── tickets.py
├── test_assistant.py
├── requirements.txt
├── project_report_template.md
├── .gitignore
└── LICENSE
```

The SQLite database is created at `data/tickets.db` when the app first writes a ticket.

## Setup (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Clone the repository and open its folder in PowerShell.
3. Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Start the app:

```powershell
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`.

## Optional Anthropic mode

Copy `env.example` to `.env`, add your API key locally, and restart the app:

```powershell
Copy-Item env.example .env
```

Never commit `.env` or expose API keys in screenshots, logs, or source code. The app falls back to FAQ retrieval if the key is absent or the API call fails.

## Run tests

```powershell
python -m pytest -q
```

## Example questions

| Customer message | Expected behavior |
|---|---|
| How do I track my order? | Retrieve the orders FAQ |
| How long does delivery take? | Retrieve the shipping FAQ |
| I want to talk to a human | Create a support ticket |
| What is the airspeed velocity of a swallow? | Escalate if FAQ confidence is below threshold |

## How it works

1. Detect simple conversational intent.
2. Search FAQ question, keywords, and answer text with TF-IDF.
3. Compare the top cosine-similarity score with a configurable threshold.
4. Return the matching FAQ answer or an optional LLM-generated answer grounded in retrieved FAQ context.
5. Escalate qualifying conversations into a local SQLite ticket table.
6. Display recent chat analytics in Streamlit.

## Important limitations

- The FAQ content and support policies are illustrative sample data, not policies of a real company.
- Job/order systems are not connected; the chatbot cannot look up real orders, issue refunds, or contact an agent.
- Sentiment and intent are rule-based demonstrations, not validated ML classifiers.
- TF-IDF is lexical retrieval and can miss paraphrases or synonyms.
- LLM mode sends the customer's message and retrieved FAQ context to Anthropic. Do not enter real personal, payment, or account information.
- A ticket is stored locally; no human agent is automatically notified.
- This is an educational prototype, not a production customer-support system.

## Tech stack

Python, Streamlit, scikit-learn, pandas, SQLite, python-dotenv, optional Anthropic API, pytest.

## License

MIT. See [LICENSE](LICENSE).
