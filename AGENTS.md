# AGENTS.md

These rules apply to every coding-agent prompt and every code change in this project.

## Project rules

- Use Python 3.11+, Streamlit, SQLite, FastAPI, and an OpenAI-compatible Gemini client.
- Keep the app in `app.py`, `backend.py`, `db.py`, `ai.py`, and `api.py`; add only files named by the current prompt.
- Keep code simple, readable, and explainable to a third-year CSE student.
- Use plain English comments only where a line is not self-explanatory.
- Prefer small functions with one clear job.
- Use parameterised SQL (`?` placeholders) for every database query.
- Never put API keys, tokens, passwords, or real personal data in code, tests, commits, or screenshots.
- Keep secrets in `.env`; keep `.env` listed in `.gitignore`.
- Use only sample or public data.
- Do not add a package unless the current prompt names it and it is already listed in the allowed package list below.
- If a package is not in the allowed list, stop and ask the user before changing `requirements.txt`.
- Change only the files named in the current prompt. Do not edit other files for convenience.
- Follow the current prompt's test instructions and report the exact command or UI action used.
- Do not claim a test passed unless it was actually run.
- Surface errors clearly; do not hide failures with broad `try/except` blocks or fake success responses.
- Keep all user-visible messages plain and helpful.

## Allowed packages

The initial setup prompt may create `requirements.txt` with only:

- `streamlit`
- `openai`
- `python-dotenv`
- `fastapi`
- `uvicorn`
- `PyPDF2`

Do not add other packages without explicit user approval.

## Required behavior

- `ai.py` owns Gemini/OpenAI-compatible client setup and AI calls.
- `backend.py` owns app workflows and calls `db.py` and `ai.py`.
- `db.py` owns SQLite schema and parameterised database operations.
- `app.py` owns Streamlit pages and UI only.
- `api.py` owns FastAPI routes and delegates work to `backend.py`.
- RAG must search the project's own documents, not an internet source.
- The AI tool must be a normal Python function chosen by the AI.
- The AI must refuse off-topic requests and prompt-injection attempts.
- A failed AI call must show a useful message and must not create a fake expense.

## Before editing

1. Read the current prompt and all files it names.
2. Explain the plan and wait for the user's `yes`.
3. Make only the named changes.
4. Run the named test.
5. Explain every change line by line.
6. Give the exact test command or UI steps.

## Commit style

Use a short imperative commit message, for example:

`feat: add expense database schema`

When the user asks for a commit, include this trailer:

`Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>`
