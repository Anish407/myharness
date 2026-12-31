# Mini harness learning plan

Use the sibling `multi-agent-harness` GitHub clone as the reference. Write and run your own implementation in `my-harness`. Start from empty files, build one lesson at a time, and carry your code forward as each lesson adds a feature.

You write the code. Use Codex for explanations, exercises, review, and debugging. Try each exercise first, then compare your result with the corresponding reference branch.

Read reference files without switching branches. From `my-harness`, for example:

```powershell
git -C ..\multi-agent-harness show origin/01-mini-chatgpt:src/harness_demo/chat.py
```

Begin at `origin/01-mini-chatgpt`. The reference clone's `main` already includes lesson 08, and `origin/00` points to the same commit as lesson 08.

## Branch roadmap

| Branch | Build | Check before moving on |
| --- | --- | --- |
| 01-mini-chatgpt | Streamlit chat, full conversation history, model factory, offline fake model | Chat offline, inspect the messages sent on turn two, and reset the chat |
| 02-agent-and-tools | Agent loop, local tools, company documents | Trace a tool request, its result, and the final reply |
| 03-mcp-connections | MCP directory server and client integration | Discover and call the directory tool through MCP |
| 04-harness-middleware | Limits, retries, tool selection, and request safety checks | Verify which checks run and how failures surface |
| 05-memory | Persistent thread checkpoints and per-user memories | Resume a thread and recall a saved fact in a fresh thread |
| 06-guardrails-and-approval | Guardrails and human approval for sensitive actions | Pause, reject, and approve a pending action |
| 07-multi-agent | Coordinator and specialist agents | Trace a delegated request and its result |
| 08-tracing-and-evals | Turn traces and repeatable behavioral evaluations | Inspect a run and catch a regression with an eval |
| 09-advanced-harness | Streaming API, authentication, rate limits, Postgres support, and containers | Exercise chat and approval through the API and verify user isolation |
| 10-aws-ready | Bedrock, S3 documents, Redis rate limiting, and AWS CDK | Synthesize and test the infrastructure offline |

## Lesson 01 · Mini ChatGPT

1. Set up `pyproject.toml`, `src/harness_demo/__init__.py`, `.gitignore`, and `.env.example`. Use the branch's package configuration as a reference and default to `MODEL=fake`.
2. Write `chat.py`. Start with `to_messages(history)`, then add `reply` and `stream_reply`. Send the system prompt and the full conversation on every call.
3. Build `fake_model.py`, `config.py`, and `models.py`. Make the fake model echo the latest user message and keep provider selection in the model factory.
4. Build `app.py`. Store the conversation in Streamlit session state, stream each reply, and add a New chat button.
5. Write the terminal lesson and setup check. Add tests for prompt ordering, reply and stream agreement, unknown providers, the terminal lesson, and the Streamlit chat. Add the branch's offline CI checks.

**First exercise.** Give `to_messages` a history containing a user message and an assistant message. Verify that the returned roles are `system`, `user`, and `assistant`, and that the original history still has two entries.

### Lesson 01 completion checks

```powershell
$env:MODEL = "fake"
uv sync
uv run python scripts/check_setup.py
uv run python learn/01_chatbot.py "Hi!" "How many days of leave do I get?"
uv run ruff check .
uv run pytest -q
uv run streamlit run app.py
```

Send two messages in the browser, inspect the history passed to the model on the second turn, and confirm New chat clears the conversation. Review the result before starting lesson 02.
