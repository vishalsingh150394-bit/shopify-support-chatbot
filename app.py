"""Step 13 (owner: P4, shadow: P3) - Streamlit chat app.

Run: streamlit run app.py
"""
import streamlit as st

st.set_page_config(page_title="Store Support Assistant")
st.title("Store Support Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

if prompt := st.chat_input("Ask about orders, returns, refunds or policies"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    # TODO (P4/P3): from src.generation import answer; reply = answer(prompt, st.session_state)
    reply = "The assistant is not connected yet (Step 9 and Step 13)."
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
