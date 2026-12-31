import streamlit as st

from src.chat import agent_reply, create_model, get_provider, stream_reply

st.title("my ChatGPT")

if "history" not in st.session_state:
    st.session_state.history = []

if st.button("New chat"):
    st.session_state.history.clear()

history = st.session_state.history

for message in history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Type a message")

if prompt:
    history.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)
    provider = get_provider()
    model = create_model(provider)

    with st.chat_message("assistant"):
        if provider == "practice":
            answer = st.write_stream(stream_reply(model, history))
        else:
            answer = st.write_stream(agent_reply(model, history))

    history.append({"role": "assistant", "content": answer})