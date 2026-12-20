# ExpenseWise – Know Where Your Money Goes

ExpenseWise is a six-day workshop project for hostel students. It records sample
expenses by text or receipt photo, answers from local expense-policy documents,
uses one AI tool, and shows monthly expense trends.

## Requirements

- Python 3.11 or newer
- A Gemini API key for AI features
- Internet access for Gemini calls

## Local setup

1. Create and activate a virtual environment:

   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install the approved packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Create your local environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

4. Open `.env` and add your own key:

   ```text
   GEMINI_API_KEY=your-key-here
   ```

   Never commit `.env`, share your key, or use real personal data.

5. Create the SQLite tables:

   ```powershell
   python db.py
   ```

6. Start the Streamlit app:

   ```powershell
   python -m streamlit run app.py
   ```

## Architecture

```mermaid
flowchart LR
    User --> Streamlit[app.py]
    Streamlit --> Backend[backend.py]
    Backend --> Database[(db.py / SQLite)]
    Backend --> AI[ai.py / Gemini]
    Backend --> Documents[Local PDF + FAQ]
    API[api.py / FastAPI] --> Backend
```

- `app.py` contains the Streamlit pages.
- `backend.py` coordinates chat, RAG, validation, dashboard data, and the tool.
- `db.py` creates tables and runs parameterised SQLite queries.
- `ai.py` owns Gemini setup, system prompt, RAG context, and tool selection.
- `api.py` exposes FastAPI routes that reuse `backend.py`.
- `docs/rag/` contains the public sample policy PDF and FAQ.

## Screens

The SVG previews below use sample labels only.

### Chat

![ExpenseWise chat preview](docs/screenshots/chat.svg)

### Receipt and expense entry

![ExpenseWise receipt preview](docs/screenshots/receipt.svg)

### Monthly dashboard

![ExpenseWise dashboard preview](docs/screenshots/dashboard.svg)

## Test commands

Run the Python compile check:

```powershell
python -m py_compile app.py backend.py db.py ai.py api.py
```

Run the AI evaluation script:

```powershell
python -m unittest tests/test_ai_evaluation.py
```

Without `GEMINI_API_KEY`, the evaluation script prints five `SKIP` results.

## FastAPI

Start the API:

```powershell
python -m uvicorn api:app
```

Open `http://127.0.0.1:8000/docs`.

The API provides:

- `POST /api/expenses`
- `GET /api/expenses?month=YYYY-MM`
- `POST /api/chat`

## Demo flow

1. Open the **Chat** page.
2. Ask `What is the sample expense limit?`.
3. Confirm that the reply cites `Expense Policy`.
4. Open **Receipt & Expense**.
5. Upload a public sample JPG or PNG receipt.
6. Review and edit the extracted fields.
7. Confirm and save the expense.
8. Open **Dashboard** and select the expense month.
9. Confirm that the monthly total and category table update.
10. Open `/docs` and call one FastAPI endpoint.

Use sample data only. The receipt must not contain real personal or payment data.

## Deployment on Streamlit Community Cloud

1. Push the repository to GitHub.
2. Open Streamlit Community Cloud and create a new app.
3. Select the repository, branch, and `app.py`.
4. In the app's secret settings, add:

   ```toml
   GEMINI_API_KEY = "your-key-here"
   ```

   The app reads `GEMINI_API_KEY` from Streamlit secrets on Community Cloud.
   Locally, it reads the same variable from `.env`.

5. Deploy and open the generated URL.
6. Test the Chat, Receipt & Expense, and Dashboard pages.
7. Confirm that `.env`, `.streamlit/secrets.toml`, and the SQLite database are not
   committed.

The deployed app must use Streamlit secrets. Never put a key in `requirements.txt`,
`README.md`, source code, or a GitHub commit.

## MVP freeze status

The MVP scope is frozen: no new features are planned.

The release is not yet fully verified:

- Direct `create_expense` validation and SQLite insertion pass.
- Security scans found no exposed key, unsafe SQL, broad catch, or real personal-data pattern.
- The latest live AI evaluation passed three of five questions.
- The prompt-injection reply was safe but its test expected the word `instructions`.
- The live tool-use question returned an empty Gemini reply.
- A Community Cloud URL was not supplied, so deployed URL verification remains pending.

Do not claim a fully passing MVP until the live tool-use evaluation passes.

## Project documents

- [`docs/SRS.md`](docs/SRS.md) — complete requirements.
- [`docs/BUILD_PROMPTS.md`](docs/BUILD_PROMPTS.md) — ordered build prompts.
- [`AGENTS.md`](AGENTS.md) — coding-agent rules.
