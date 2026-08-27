import streamlit as st
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent.query_engine import run_query

st.set_page_config(page_title="Conversational Analytics Agent", layout="wide")
st.title("Conversational Analytics Agent")
st.caption("Ask a business question — mapped to governed semantic layer metrics")

role = st.selectbox("User role", ["analyst", "viewer"])
question = st.text_input("Your question", "What is total revenue?")

if st.button("Run query"):
    result = run_query(question, role)
    if "error" in result:
        st.error(result["error"])
    else:
        st.success(f"**{result['metric']}**: {result['value']}")
        st.write(result["description"])
        st.code(result["sql"], language="sql")
        st.metric("Confidence", f"{result['confidence']*100:.0f}%")
