# myharness

We’re building our own AI harness from scratch, starting with a small Streamlit chat app that keeps conversation history and streams replies.

For now, the harness runs models locally through Ollama. Later, we’ll add Amazon Bedrock as a provider so the same chat app can use models hosted on AWS.

![The Streamlit chat app showing a user greeting and an assistant reply](assets/streamlit-chat.png)

## Run locally

With Ollama running and `qwen3-vl:2b-instruct` available, run these commands from the repository root in PowerShell:

```powershell
python -m venv src/.venv
.\src\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
.\src\.venv\Scripts\python.exe -m streamlit run frontend/app.py
```

Set `MODEL=practice` in `.env` to try the chat offline with an echo model.
