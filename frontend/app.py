import streamlit as st

from src.chat import create_model, get_provider, stream_reply

st.title("Mini ChatGPT")

if "history" not in st.session_state:
    st.session_state.history = []

history = st.session_state.history

for message in history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Type a message")

if prompt:
    history.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)

    model = create_model(get_provider())

    with st.chat_message("assistant"):
        answer = st.write_stream(stream_reply(model, history))

    history.append({"role": "assistant", "content": answer})