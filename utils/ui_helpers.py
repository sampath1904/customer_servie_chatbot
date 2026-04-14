import streamlit as st

def sidebar_about():
    with st.sidebar:
        st.info("This Agent uses **LangGraph** and **Groq** to provide real-time customer support.")
        st.markdown("---")
        st.markdown("### 🛠️ Tech Stack")
        st.write("- Llama 3.3 (Brain)")
        st.write("- FAISS (Vector Store)")