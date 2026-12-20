# ExpenseWise Build Prompts

These prompts are ordered for a coding agent. Give one prompt at a time. Each prompt must follow `AGENTS.md`.

**MVP:** Prompts marked **MVP** are the minimum complete set. If the team falls behind, finish all MVP prompts before optional polish.

---

### Prompt 1 – Create project setup and README **MVP** (Day 2, owner: Team Lead)

Goal: Create a clean Python project skeleton, approved dependencies, Git ignore rules, environment template, and a short setup README.

Files: `README.md`, `requirements.txt`, `.env.example`, `.gitignore`

Rules: follow `AGENTS.md`; use only the allowed packages listed in `AGENTS.md`; do not add other packages; keep code simple.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: `python --version` is 3.11 or newer; `pip install -r requirements.txt` succeeds; `.env` is ignored; README shows local setup steps.

Commit message: `"chore: create project setup"`

---

### Prompt 2 – Check Gemini client connectivity **MVP** (Day 2, owner: AI/Prompt Engineer)

Goal: Create `ai.py` with a minimal OpenAI-compatible Gemini client check and a safe missing-key message.

Files: `ai.py`, `.env.example`

Rules: follow `AGENTS.md`; read `GEMINI_API_KEY` from `.env`; do not hard-code a key; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: run `python ai.py` with no key and see a clear missing-key message; with a valid sample key, see a short Gemini reply.

Commit message: `"feat: check Gemini client connectivity"`

---

### Prompt 3 – Add the complete system prompt **MVP** (Day 2, owner: AI/Prompt Engineer)

Goal: Add the full ExpenseWise system prompt and a small function that sends a user message to Gemini.

Files: `ai.py`

Rules: follow `AGENTS.md`; copy the system prompt from `docs/SRS.md`; do not change other files.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: call the function with `Write a poem about the moon.` and confirm the reply is a refusal; call it with a normal expense question and confirm a short reply.

Commit message: `"feat: add ExpenseWise system prompt"`

---

### Prompt 4 – Create the first Streamlit page **MVP** (Day 3, owner: Frontend & Documentation)

Goal: Create a basic Streamlit chat page that sends text to `ai.py` and shows a reply.

Files: `app.py`

Rules: follow `AGENTS.md`; keep UI in `app.py`; do not add database or RAG logic yet; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: run `streamlit run app.py`; enter a sample message; see a reply; with no key, see a safe error.

Commit message: `"feat: create Streamlit chat page"`

---

### Prompt 5 – Add reusable backend workflows **MVP** (Day 3, owner: Backend & Database)

Goal: Create `backend.py` with small functions for chat, expense validation, and dashboard data.

Files: `backend.py`

Rules: follow `AGENTS.md`; call `ai.py` and `db.py` only through named functions; do not duplicate UI code; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: import `backend.py`; call the expense validator with valid and invalid values; see one success and one clear error.

Commit message: `"feat: add backend workflows"`

---

### Prompt 6 – Create SQLite tables **MVP** (Day 3, owner: Backend & Database)

Goal: Create `db.py` with SQLite connection, schema creation, and parameterised operations for expenses and chat.

Files: `db.py`

Rules: follow `AGENTS.md`; use `?` placeholders; create only the tables in `docs/SRS.md`; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: run `python db.py`; open the SQLite file; confirm `expenses`, `chat_messages`, `documents`, and `document_chunks` exist.

Commit message: `"feat: create SQLite schema"`

---

### Prompt 7 – Save chat history **MVP** (Day 4, owner: Backend & Database)

Goal: Save user and assistant messages in SQLite and reload a selected session.

Files: `backend.py`, `db.py`, `app.py`

Rules: follow `AGENTS.md`; use parameterised SQL; do not store keys or real personal data; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: send two messages, rerun the app, choose the same session ID, and see both messages in order.

Commit message: `"feat: save chat history"`

---

### Prompt 8 – Add local documents and RAG **MVP** (Day 3, owner: AI/Prompt Engineer)

Goal: Add a public sample expense-policy PDF and FAQ, then retrieve the top three keyword-matching chunks for Gemini.

Files: `docs/rag/expense_policy.pdf`, `docs/rag/expense_faq.md`, `backend.py`, `ai.py`, `db.py`

Rules: follow `AGENTS.md`; use only local documents; use simple chunking and keyword search; use only allowed packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: ask `What is the sample expense limit?`; see an answer with `expense_policy.pdf` cited; ask a missing question; see the exact unknown-answer sentence.

Commit message: `"feat: add document RAG"`

---

### Prompt 9 – Add five AI evaluation questions **MVP** (Day 3, owner: Testing)

Goal: Create a small evaluation script that runs the five questions in `docs/SRS.md` and records pass/fail.

Files: `tests/test_ai_evaluation.py`

Rules: follow `AGENTS.md`; use sample/public data only; do not change the system prompt; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: run `python -m unittest tests/test_ai_evaluation.py`; all five questions show a result, and the two document answers cite sources.

Commit message: `"test: add AI evaluation questions"`

---

### Prompt 10 – Add the create-expense tool **MVP** (Day 5, owner: AI/Prompt Engineer)

Goal: Add a normal Python `create_expense` function with validation and SQLite insertion.

Files: `ai.py`, `backend.py`, `db.py`

Rules: follow `AGENTS.md`; validate every input; use parameterised SQL; do not let the AI bypass validation; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: call `create_expense` with valid sample values and see `success: true`; call it with a negative amount and see `success: false`.

Commit message: `"feat: add create-expense tool"`

---

### Prompt 11 – Add the AI agent tool-selection pattern **MVP** (Day 5, owner: AI/Prompt Engineer)

Goal: Let Gemini choose `create_expense` for a clear expense request and return the tool result to the user.

Files: `ai.py`, `backend.py`

Rules: follow `AGENTS.md`; the tool must be a normal Python function; do not call it for off-topic or incomplete requests; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: ask `Create an expense for 50 rupees for sample bus fare today.`; see the tool selected and a saved expense; ask for a poem; see no tool call.

Commit message: `"feat: add AI tool selection"`

---

### Prompt 12 – Add FastAPI endpoints **MVP** (Day 5, owner: Backend & Database)

Goal: Create `api.py` with expense create, expense list, and chat routes that reuse `backend.py`.

Files: `api.py`

Rules: follow `AGENTS.md`; do not duplicate backend logic or SQL; use the JSON shapes and status codes in `docs/SRS.md`; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: run `uvicorn api:app`; use `/docs` to call `POST /api/expenses`, `GET /api/expenses`, and `POST /api/chat`; see documented responses.

Commit message: `"feat: add FastAPI endpoints"`

---

### Prompt 13 – Add clear error handling **MVP** (Day 5, owner: Testing)

Goal: Add safe messages for missing/wrong key, busy service, timeout, network failure, invalid input, and database errors.

Files: `ai.py`, `backend.py`, `db.py`, `api.py`, `app.py`

Rules: follow `AGENTS.md`; never expose keys or internal details; do not use broad silent catches; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: use a wrong key, stop network access, and send invalid API input; see a clear safe message and no fake success.

Commit message: `"fix: add safe AI and API errors"`

---

### Prompt 14 – Add receipt entry and dashboard UI **MVP** (Day 4, owner: Frontend & Documentation)

Goal: Add receipt upload, editable extracted fields, expense confirmation, month selection, monthly total, category totals, and empty state.

Files: `app.py`, `backend.py`

Rules: follow `AGENTS.md`; keep UI code in `app.py`; use `backend.py` for workflows; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: upload a sample receipt, edit fields, confirm save, and see the expense in the selected month's dashboard.

Commit message: `"feat: add receipt and dashboard UI"`

---

### Prompt 15 – Polish the Streamlit UI **MVP** (Day 5, owner: Frontend & Documentation)

Goal: Improve labels, spacing, loading feedback, empty states, and simple navigation without changing the working behavior.

Files: `app.py`

Rules: follow `AGENTS.md`; change only UI text and layout; do not alter backend logic; no new packages.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: run `streamlit run app.py`; use each page; see clear labels, loading feedback, and no layout errors.

Commit message: `"style: polish Streamlit UI"`

---

### Prompt 16 – Update README with screenshots **MVP** (Day 5, owner: Frontend & Documentation)

Goal: Add setup, architecture, test, API, demo, and deployment instructions with screenshots of the working app.

Files: `README.md`, `docs/screenshots/*`

Rules: follow `AGENTS.md`; use sample data only; do not put keys or real personal data in screenshots.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: follow README from a fresh environment; setup succeeds, app runs, screenshots load, and demo steps work.

Commit message: `"docs: add setup and screenshots"`

---

### Prompt 17 – Deploy to Streamlit Community Cloud **MVP** (Day 5, owner: Team Lead)

Goal: Configure the repository for Streamlit Community Cloud and verify the deployed app uses a secret key.

Files: `README.md`, `.gitignore`, `.env.example`, `requirements.txt`

Rules: follow `AGENTS.md`; never put a key in Git; use the deployment host's secret settings; change only named files.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: open the deployment URL; send a sample chat message; see a reply; confirm the repository has no key.

Commit message: `"chore: deploy ExpenseWise"`

---

### Prompt 18 – Run the final security and SQL review **MVP** (Day 6, owner: Testing)

Goal: Review the completed project for exposed keys, unsafe SQL, broad catches, real personal data, and required files.

Files: `app.py`, `backend.py`, `db.py`, `ai.py`, `api.py`, `.gitignore`, `README.md`

Rules: follow `AGENTS.md`; make only security fixes named by the review; do not refactor unrelated code.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: search for API-key patterns and `f"SELECT`, run the test suite, and confirm no key or real personal data appears in Git.

Commit message: `"chore: complete security review"`

---

### Prompt 19 – Run a final code review and freeze features **MVP** (Day 6, owner: Team Lead)

Goal: Review the final diff for requirement coverage, simple explanations, and accidental changes, then record the frozen MVP.

Files: `README.md`, `docs/SRS.md`, `docs/BUILD_PROMPTS.md`

Rules: follow `AGENTS.md`; do not add features; only correct documentation errors or missing requirement links.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: compare the deployed app to `docs/SRS.md`; if all MVP requirements pass, record the frozen MVP; otherwise record the exact blocker and do not claim release.

Commit message: `"docs: freeze MVP requirements"`

---

### Prompt 20 – Create the Day 6 demo script **MVP** (Day 6, owner: Team Lead)

Goal: Create a short repeatable demo script for receipt scan, dashboard, RAG answer, tool action, API, and team explanations.

Files: `docs/DEMO_SCRIPT.md`

Rules: follow `AGENTS.md`; use sample/public data only; keep the script under ten minutes.

First: explain your plan and wait for my "yes"

After: explain every change line by line, and tell me exactly how to test it

Test: rehearse the script in order; every demo step succeeds within ten minutes and every team member has one explanation.

Commit message: `"docs: add workshop demo script"`
