# app_streamlit.py
import streamlit as st
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

st.set_page_config(page_title="Wiki RAG", layout="centered")
st.title("Wikipedia RAG Search")

# Load RAG assets
@st.cache_resource
def load_rag():
    index = faiss.read_index("wiki.index")
    chunks = np.load("wiki_chunks.npy", allow_pickle=True)
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return index, chunks, model

index, chunks, model = load_rag()

query = st.text_input("Ask a question:")

if st.button("Search") and query:
    q_emb = model.encode([query]).astype("float32")
    D, I = index.search(q_emb, 5)
    results = [chunks[i] for i in I[0]]

    st.subheader("Answer")
    st.write("\n\n".join(results))

    with st.expander("Sources"):
        for r in results:
            st.write(r)
            st.markdown("---")
