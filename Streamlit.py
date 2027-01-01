import streamlit as st

import rag

st.set_page_config(
    page_title="WikiRAG",
    page_icon="📘",
    layout="centered"
)

st.markdown("""
# WikiRAG
A lightweight Retrieval-Augmented Generation system over curated Wikipedia content.

Ask a question about AI, machine learning, deep learning, data science or neural networks.
""")

query = st.text_input("Enter your question", placeholder="e.g., What is machine learning?")

if st.button("Search") and query.strip():
    try:
        with st.spinner("Writing an answer..."):
            answer, matches = rag.answer(query)
    except rag.LLMError as e:
        st.error(str(e))
        st.stop()

    st.divider()
    st.subheader("Answer")
    st.write(answer)

    if matches:
        with st.expander("Source Passages"):
            for i, m in enumerate(matches, 1):
                st.markdown(f"**Source {i}:** {m['source']}")
                st.write(m["text"])
                st.markdown("---")
