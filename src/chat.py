import os
from types import SimpleNamespace
from langchain_core.messages import ToolMessage
from src.tools import lookup_policy

from dotenv import load_dotenv
from langchain_ollama import ChatOllama

def to_messages(history):
    system_message = {"role": "system", "content": "You are a helpful assistant."}
    return [system_message] + history

def reply(model, history):
    messages = to_messages(history)
    response = model.invoke(messages)
    return response.content
from langchain_core.messages import ToolMessage

from src.tools import lookup_policy, lookup_name_info


def agent_reply(model, history):
    # Map each tool name the model can request to a Python function.
    registered_tools = {
        "lookup_policy": lookup_policy,
        "lookup_name_info": lookup_name_info
    }

    # Send the conversation and tool descriptions to the model.
    messages = to_messages(history)
    model_with_tools = model.bind_tools(list(registered_tools.values()))
    response = model_with_tools.invoke(messages)

    # The model can answer directly without requesting a tool.
    if not response.tool_calls:
        if response.content:
            yield response.content
        return

    # Keep the assistant message that records all of its tool requests.
    messages.append(response)

    for call in response.tool_calls:
        tool_name = call["name"]
        print(f"Tool request: {tool_name}({call['args']})")

        # Look up the function and pass the argument dictionary as keyword arguments.
        tool = registered_tools[tool_name]
        result = tool(**call["args"]) #invoke the tool function with the provided arguments
        print(f"Tool result: {result}")

        # Match this result to its request, even if the same tool was called twice.
        messages.append(
            ToolMessage(content=result, tool_call_id=call["id"])
        )

    # Send all tool results back together so the model can write its final answer.
    for chunk in model.stream(messages):
        if chunk.content:
            yield chunk.content

def stream_reply(model, history):
    messages = to_messages(history)
    for chunk in model.stream(messages): # Call the model and read its chunks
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
