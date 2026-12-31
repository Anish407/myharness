# Mini harness learning progress

Read [PLAN.md](PLAN.md) for the roadmap. Work in `my-harness` and build from scratch. The learner prefers to skip the sibling reference implementation, use pip and venv, and write the code themselves unless they explicitly ask for edits. Teach one exercise at a time with exact placement and a slow explanation.

## What works so far

- `src/chat.py` prepends the system message to the full history. The role order and original history length checks passed.
- `reply()` returns the complete response, and `stream_reply()` yields nonempty chunks. The learner confirmed a complete Ollama reply, and streaming was verified with the practice model. The assistant's direct live Ollama streaming check timed out.
- `get_provider()` loads the project-root `.env` and reads `MODEL`, defaulting to `ollama`. A PowerShell environment variable takes precedence. The factory selects `PracticeModel` or Ollama with `qwen3-vl:2b-instruct` and raises `ValueError` for unknown providers. The terminal demo uses a main guard so importing the module stays quiet.
- `frontend/app.py` imports the chat functions, displays a chat input, streams replies, and stores both roles in `st.session_state.history`. The app redraws earlier messages on each rerun. A Streamlit test confirmed a practice reply before the session-history exercise. The turn-two check is still pending.
- The public repository is [Anish407/myharness](https://github.com/Anish407/myharness). Before this progress update, local and remote-tracking `main` were at `d8f220c`. The README includes a chat screenshot and describes the plan to use Ollama now and add Amazon Bedrock later. Git ignores the local `.env`, virtual environment, caches, and VS Code files. The repository includes `.env.example`.

## Run locally

Use PowerShell from the project root. The existing virtual environment is in `src/.venv`.

```powershell
.\src\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:MODEL = "practice"
.\src\.venv\Scripts\python.exe -m streamlit run frontend/app.py
```

For Ollama, clear the override with `Remove-Item Env:MODEL`, set `MODEL=ollama` in the local `.env`, and keep Ollama running.

## Branch 02 complete

- **New chat** clears the Streamlit session history. The learner confirmed it works.
- `src/tools.py` defines `lookup_policy(question)` and `lookup_name_info(name)`. The policy tool reads `docs/leave_policy.txt` on each matching lookup. The learner confirmed the document-backed lookup works in Streamlit.
- `agent_reply()` in `src/chat.py` binds both tools, runs every tool call from the first Ollama response, and appends a `ToolMessage` with the matching call ID for each result. It then streams the final reply. Streamlit uses `st.write_stream()` and stores the combined answer in history. The practice provider still uses `stream_reply()`.
- The learner traced the tool request, tool result, and final UI answer for each tool individually. An offline test exercised two calls in one response and verified dispatch, call IDs, and final streaming. A live Ollama turn requesting both tools together was not verified.

## Branch 03 starts here

- **MCP connections.** Build a small directory MCP server and connect a client that can discover and call its lookup tool.
- First exercise. Start the server and verify that the client can list its tools and call the directory lookup directly. Add the MCP tool to the agent loop in a later exercise.
- Keep the existing layout and use pip with the current virtual environment.

## Deferred work

- Deferred packaging work includes `pyproject.toml`, the installable package layout, and editable installation.
- Open Branch 01 follow-up work includes inspecting the exact model input on turn two, the command-line lesson, setup checks, automated tests, and offline CI.
