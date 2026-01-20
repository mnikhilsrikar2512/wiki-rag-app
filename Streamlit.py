# Streamlit.py
import streamlit as st
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

st.set_page_config(page_title="Wiki RAG", layout="centered")
st.title("📚 Wikipedia RAG Assistant")
st.caption("Ask questions across multiple Wikipedia topics. Answers are grounded in real content.")

@st.cache_resource
def load_rag():
    index = faiss.read_index("wiki.index")
    chunks = np.load("wiki_chunks.npy", allow_pickle=True)
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return index, chunks, model

index, chunks, model = load_rag()

query = st.text_input("Ask a question:")

def synthesize(results):
    # Simple synthesis: deduplicate + shorten
    seen = set()
    clean = []
    for r in results:
        t = r.strip()
        if t and t not in seen:
            seen.add(t)
            clean.append(t)

    combined = " ".join(clean)
    return combined[:1200] + ("..." if len(combined) > 1200 else "")

if st.button("Search") and query:
    q_emb = model.encode([query]).astype("float32")
    D, I = index.search(q_emb, 5)

    scores = D[0]
    results = [chunks[i] for i in I[0]]

    # If everything is weak, say so
    if scores[0] > 1.2:
        st.warning("I could not find strong matches in the knowledge base.")
    else:
        answer = synthesize(results)

        st.subheader("Answer")
        st.write(answer)

        with st.expander("Sources"):
            for r in results:
                st.markdown(f"- {r.strip()}")
