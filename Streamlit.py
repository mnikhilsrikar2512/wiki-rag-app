# Streamlit.py
import streamlit as st
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import re

st.set_page_config(
    page_title="WikiRAG",
    page_icon="📘",
    layout="centered"
)

st.markdown("""
# WikiRAG
A lightweight Retrieval-Augmented Generation system over curated Wikipedia content.

Ask a question and receive answers grounded strictly in the indexed knowledge base.
""")

@st.cache_resource
def load_rag():
    index = faiss.read_index("wiki.index")
    chunks = np.load("wiki_chunks.npy", allow_pickle=True)
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return index, chunks, model

index, chunks, model = load_rag()

query = st.text_input("Enter your question", placeholder="e.g., What is machine learning?")

def synthesize(results):
    seen = set()
    clean = []

    for r in results:
        t = re.sub(r"\s+", " ", r.strip())
        if t and t not in seen:
            seen.add(t)
            clean.append(t)

    text = " ".join(clean)

    # Trim to a reasonable length
    text = text[:1200]

    # Ensure it ends on a full sentence
    last_period = text.rfind(".")
    if last_period != -1:
        text = text[: last_period + 1]

    return text


if st.button("Search") and query:
    q_emb = model.encode([query]).astype("float32")
    D, I = index.search(q_emb, 5)

    scores = D[0]
    results = [chunks[i] for i in I[0]]

    st.divider()

    if scores[0] > 1.2:
        st.warning(
            "No strong matches were found in the knowledge base. "
            "Try rephrasing your question or narrowing the scope."
        )
    else:
        answer = synthesize(results)

        st.subheader("Answer")
        st.write(answer)

        with st.expander("Source Passages"):
            for i, r in enumerate(results, 1):
                st.markdown(f"**Source {i}**")
                st.write(r.strip())
                st.markdown("---")
