import streamlit as st
from assistant import answer_question, load_knowledge_base

st.set_page_config(page_title="Python Basics Grounded Assistant", page_icon="📘", layout="centered")
st.title("📘 Python Basics Grounded Assistant")
st.caption("A small, evaluated assistant that answers only from its approved Python-basics knowledge base.")

with st.sidebar:
    st.subheader("Assistant scope")
    st.write("**In scope:** beginner Python basics covered in the bundled knowledge base.")
    st.write("**Out of scope:** other programming languages, advanced topics, personal advice, and unrelated requests.")
    st.info("If the knowledge base does not support an answer, the assistant will say so.")
    st.caption("No external API calls. Token counts are approximate estimates.")

kb = load_knowledge_base()
if "history" not in st.session_state:
    st.session_state.history = []

for item in st.session_state.history:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])

prompt = st.chat_input("Ask a question about beginner Python...")
if prompt:
    st.session_state.history.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    result = answer_question(prompt, kb)
    with st.chat_message("assistant"):
        st.markdown(result["answer"])
        with st.expander("Evaluation and usage details"):
            st.write(f"**Decision:** {result['decision']}")
            st.write(f"**Matched source:** {result['source'] or 'None'}")
            st.write(f"**Estimated input tokens:** {result['input_tokens']}")
            st.write(f"**Estimated output tokens:** {result['output_tokens']}")
            st.write(f"**Estimated total tokens:** {result['total_tokens']}")
            st.write(f"**Estimated API cost:** $0.00 (local rule-based app; no paid model is called)")
    st.session_state.history.append({"role": "assistant", "content": result["answer"]})

if st.button("Clear conversation"):
    st.session_state.history = []
    st.rerun()
