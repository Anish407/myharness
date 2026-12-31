# Branch 01 learning progress

Read PLAN.md for the roadmap. Work in my-harness. Build from scratch and skip the sibling reference implementation, per the learner's updated preference. Teach one exercise at a time, show exact code changes with placement, and explain them slowly for a Python and AI beginner. The learner normally makes the edits and will explicitly ask when they want edits applied.

## Current code

- src/chat.py builds a new message list with the system instruction first, followed by the full conversation. The Exercise 1 role and history length checks passed.
- reply calls model.invoke and returns response.content. The learner confirmed that a complete reply through ChatOllama worked.
- stream_reply reads .content from chunks and skips empty ones. The terminal prints each piece immediately on the same line. Streaming with PracticeModel was verified. The assistant's live Ollama streaming check timed out, so live streaming is unverified.
- PracticeModel echoes the final message. create_model(provider) is already present and selects "practice" or "ollama", raising ValueError for other names. The current demo selects "ollama" and uses qwen3-vl:2b-instruct. The saved factory has been inspected, with its provider paths still to verify.

## Local setup

Use PowerShell from the my-harness root. The existing virtual environment is inside src and the dependency is in requirements.txt. Use pip and venv. The learner does not have uv.

~~~powershell
.\src\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\chat.py
~~~

You can also run the script directly with .\src\.venv\Scripts\python.exe src\chat.py. Select src\.venv\Scripts\python.exe in VS Code. Keep Ollama running for the Qwen check.

## Resume here

Start with the model factory exercise already in the file. Show how to change the demo line to model = create_model("practice") and verify that it prints "You said: Can you help me?". Then switch to "ollama" and verify that Qwen streams. After that, the next coding exercise is to put the demo under if __name__ == "__main__": so the future Streamlit app can import the chat code without running the terminal demo.

Remaining Branch 01 work includes project setup and provider configuration, the Streamlit chat with session history and a New chat button, the terminal lesson and setup check, and automated tests and offline CI. Finish by checking what the model receives on turn two and verifying that New chat clears history.
