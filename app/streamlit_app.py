from __future__ import annotations

import os

import requests
import streamlit as st

from app.env import load_dotenv

load_dotenv()
BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="PEP RAG", layout="wide")
st.title("PEP Retrieval-Augmented QA")
st.write("Ask questions about PEP 8, 20, 257, 484, and 572.")

question = st.text_input("Question", placeholder="What does PEP 8 say about comparing to None?")
mode = st.selectbox("Mode", ["llm", "extractive"], index=1)
top_k = st.slider("Top chunks", 1, 10, 5)

if st.button("Ask") and question:
    resp = requests.post(f"{BACKEND_URL}/ask", json={"question": question, "mode": mode, "top_k": top_k}, timeout=60)
    resp.raise_for_status()
    data = resp.json()
    st.subheader("Answer")
    st.write(data["answer"])
    st.subheader("Citations")
    for citation in data["citations"]:
        st.write(f"PEP {citation['pep']} - {citation['section']}")
    st.subheader("Retrieved chunks")
    for chunk in data["retrieved"]:
        st.markdown(f"**PEP {chunk['pep']} - {chunk['section']}**  ")
        st.caption(chunk["source_url"])
        st.write(chunk["text"])
