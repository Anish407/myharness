import os
from types import SimpleNamespace

from dotenv import load_dotenv
from langchain_ollama import ChatOllama

def to_messages(history):
    system_message = {"role": "system", "content": "You are a helpful assistant."}
    return [system_message] + history

def reply(model, history):
    messages = to_messages(history)
    response = model.invoke(messages)
    return response.content

def stream_reply(model, history):
    messages = to_messages(history)
    for chunk in model.stream(messages):
        if chunk.content:
            yield chunk.content

def get_provider():
    load_dotenv()
    return os.environ.get("MODEL", "ollama")


def create_model(provider):
    if provider == "practice":
        return PracticeModel()

    if provider == "ollama":
        return ChatOllama(model="qwen3-vl:2b-instruct")

    raise ValueError(f"Unknown model provider: {provider}")


class PracticeModel:
    def invoke(self, messages):
        latest_message = messages[-1]
        user_text = latest_message["content"]
        return SimpleNamespace(content=f"You said: {user_text}")

    def stream(self, messages):
        yield SimpleNamespace(content="You said: ")
        yield SimpleNamespace(content=messages[-1]["content"])

if __name__ == "__main__":
    history = [
        {"role": "user", "content": "Hi!"},
        {"role": "assistant", "content": "Hello!"},
    ]

    messages = to_messages(history)
    assert [message["role"] for message in messages] == ["system", "user", "assistant"]
    assert len(history) == 2
    print(messages)
    print("Exercise 1 passed")

    history.append({"role": "user", "content": "Can you help me?"})
    provider = get_provider()
    model = create_model(provider)

    for piece in stream_reply(model, history):
        print(piece, end="", flush=True)
    print()
