"""Streamlit chat UI.  Run with:  streamlit run app.py"""
import pandas as pd
import streamlit as st

from src import config
from src.assistant import SupportAssistant
from src.knowledge_base import KnowledgeBase
from src.llm import LLMClient
from src.tickets import TicketStore

st.set_page_config(page_title="AI Customer Support Assistant", page_icon="🤖", layout="wide")


@st.cache_resource
def load_assistant() -> SupportAssistant:
    return SupportAssistant(KnowledgeBase(config.FAQ_PATH), TicketStore(config.TICKET_DB_PATH), LLMClient())


assistant = load_assistant()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "stats" not in st.session_state:
    st.session_state.stats = []

# ---------------- Sidebar ----------------
with st.sidebar:
    st.title("⚙️ Assistant")
    st.write("**Mode:** " + ("LLM + retrieval (RAG)" if assistant.llm.enabled else "Retrieval only (no API key)"))
    st.write(f"**FAQs loaded:** {len(assistant.kb.faqs)}")
    st.divider()
    st.subheader("Open tickets")
    tickets = assistant.tickets.list_open()
    if tickets:
        st.dataframe(pd.DataFrame(tickets, columns=["ID", "Created", "Reason", "Message", "Sentiment", "Status"]),
                     hide_index=True, use_container_width=True)
    else:
        st.caption("No open tickets.")
    if st.button("Clear chat"):
        st.session_state.messages, st.session_state.stats = [], []
        st.rerun()

# ---------------- Main ----------------
st.title("🤖 AI-Powered Customer Support Assistant")
chat_col, insight_col = st.columns([2, 1])

with chat_col:
    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    prompt = st.chat_input("Ask about orders, shipping, returns, payments...")
    if prompt:
        history = [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
        st.session_state.messages.append({"role": "user", "content": prompt})
        res = assistant.respond(prompt, history)
        st.session_state.messages.append({"role": "assistant", "content": res.answer})
        st.session_state.stats.append({
            "message": prompt, "intent": res.intent, "category": res.category or "-",
            "confidence": round(res.confidence, 2), "sentiment": round(res.sentiment, 2),
            "escalated": res.escalated,
        })
        st.rerun()

with insight_col:
    st.subheader("📊 Conversation insights")
    if st.session_state.stats:
        df = pd.DataFrame(st.session_state.stats)
        last = df.iloc[-1]
        c1, c2, c3 = st.columns(3)
        c1.metric("Confidence", last["confidence"])
        c2.metric("Sentiment", last["sentiment"])
        c3.metric("Escalated", "Yes" if last["escalated"] else "No")
        st.caption(f"Last intent: **{last['intent']}** | category: **{last['category']}**")
        st.line_chart(df["sentiment"], height=160)
        st.dataframe(df, hide_index=True, use_container_width=True)
    else:
        st.info("Send a message to see intent, confidence and sentiment here.")
