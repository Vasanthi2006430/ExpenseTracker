# ExpenseWise Day 6 Demo Script

Use only public sample data. Keep the full rehearsal under 10 minutes.

## Before the demo

1. Start Streamlit:

   ```powershell
   python -m streamlit run app.py
   ```

2. Start FastAPI in a second terminal:

   ```powershell
   python -m uvicorn api:app
   ```

3. Confirm that `.env` has a valid Gemini key for the live AI steps.
4. Open `http://localhost:8501` and `http://127.0.0.1:8000/docs`.
5. Keep a sample JPG or PNG receipt ready.
6. Use the sample session ID `demo-session`.
7. Use the sample month `2026-12`.

## Demo sequence

### 1. Introduction — 45 seconds

**Speaker:** Team Lead

Say:

> ExpenseWise helps hostel students record sample expenses, ask questions from
> our own expense-policy documents, and see monthly trends. The app uses
> Streamlit, Python, SQLite, FastAPI, and Gemini through an OpenAI-compatible
> client.

Show the Streamlit title and sidebar.

### 2. RAG answer — 75 seconds

**Speaker:** AI/Prompt Engineer

1. Open **Chat**.
2. Enter session ID `demo-session`.
3. Ask:

   ```text
   What is the sample expense limit?
   ```

4. Confirm that the answer says `500 rupees per expense`.
5. Confirm that the answer cites `Expense Policy`.

Expected: A document-based answer with a source citation.

Fallback: If Gemini is unavailable, explain the RAG context is retrieved locally
and show `backend.build_rag_context()` output in a terminal.

### 3. Receipt scan and save — 90 seconds

**Speaker:** Frontend & Documentation

1. Open **Receipt & Expense**.
2. Upload the public sample JPG or PNG receipt.
3. Wait for `Receipt read. Check the fields before saving.`
4. Edit one field if needed.
5. Click **Confirm and save expense**.
6. Confirm that a new expense ID appears.

Expected: The receipt fields are editable and the expense is saved only after
confirmation.

Fallback: If the image is unclear, enter a sample amount, category, description,
and date manually, then confirm the save.

### 4. Monthly dashboard — 60 seconds

**Speaker:** Backend & Database

1. Open **Dashboard**.
2. Enter month `2026-12`.
3. Confirm that the monthly total appears.
4. Confirm that category totals appear.

Expected: The values come from SQLite and update after the receipt save.

Fallback: If the selected month is empty, show the empty-state message.

### 5. AI tool action — 75 seconds

**Speaker:** AI/Prompt Engineer

1. Open **Chat**.
2. Enter session ID `demo-session`.
3. Ask:

   ```text
   Create an expense for 50 rupees for sample bus fare today.
   ```

4. Confirm that the AI selects `create_expense`.
5. Confirm that the reply says the expense was created.
6. Open **Dashboard** and confirm the total changed.

Expected: Gemini chooses the normal Python `create_expense` tool, the backend
validates the fields, and SQLite stores the expense.

Fallback: If the live tool call fails, call `backend.create_expense()` directly
with sample values and explain that the tool is a normal Python function.

### 6. FastAPI endpoints — 75 seconds

**Speaker:** Backend & Database

1. Open `http://127.0.0.1:8000/docs`.
2. Call `POST /api/expenses` with:

   ```json
   {
     "amount": 25,
     "category": "Other",
     "description": "Sample API expense",
     "expense_date": "2026-12-19",
     "source": "text"
   }
   ```

3. Confirm a `201` response.
4. Call `GET /api/expenses?month=2026-12`.
5. Confirm a `200` response with the monthly summary.

Expected: FastAPI validates input and delegates to `backend.py`.

Fallback: Use the FastAPI interactive docs to show the request and response.

### 7. Testing and security — 45 seconds

**Speaker:** Testing

Say:

> The project uses parameterised SQL, ignores `.env`, hides API-key errors,
> validates tool inputs, and uses sample data only. The evaluation script checks
> two document answers, an off-topic refusal, a prompt-injection refusal, and
> tool use.

Show:

```powershell
python -m unittest tests/test_ai_evaluation.py
```

Expected: The script prints results. A live Gemini key is required for all five
checks.

### 8. Closing — 30 seconds

**Speaker:** Team Lead

Say:

> ExpenseWise is a working MVP with local RAG, SQLite history, receipt extraction,
> monthly trends, one AI tool, and REST endpoints. The scope is frozen. The
> remaining live tool-use issue is recorded in the SRS and README.

## Team explanations

Every member explains one part:

- **Team Lead:** project scope, GitHub workflow, deployment, and demo sequence.
- **AI/Prompt Engineer:** system prompt, Gemini client, RAG context, and tool selection.
- **Backend & Database:** backend workflows, validation, parameterised SQL, and SQLite.
- **Frontend & Documentation:** Streamlit pages, editable receipt fields, and README.
- **Testing:** test cases, AI evaluation, security scans, and safe error handling.

## Rehearsal checklist

- [ ] Full demo completes in under 10 minutes.
- [ ] The sample receipt contains no real personal or payment data.
- [ ] The Gemini key is available for live AI steps.
- [ ] The dashboard month has sample expenses.
- [ ] FastAPI is running on port 8000.
- [ ] Every team member has one explanation.
- [ ] Fallback steps are ready if Gemini is unavailable.
