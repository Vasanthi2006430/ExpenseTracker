from datetime import date
from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

from backend import (
    chat_with_expensewise,
    create_expense,
    get_dashboard_data,
)
from db import DatabaseError
from ai import is_ai_error


app = FastAPI(title="ExpenseWise API")


class ExpenseRequest(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=1, max_length=30)
    description: str = Field(min_length=1, max_length=120)
    expense_date: date
    source: Literal["text", "receipt", "tool"]


class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1)
    message: str = Field(min_length=1)


@app.post("/api/expenses", status_code=201)
def post_expense(request: ExpenseRequest) -> dict:
    """Create one expense through the backend."""
    try:
        result = create_expense(
            request.amount,
            request.category,
            request.description,
            request.expense_date.isoformat(),
            request.source,
        )
    except DatabaseError as error:
        raise HTTPException(status_code=500, detail=str(error)) from error
    if not result["success"]:
        raise HTTPException(status_code=422, detail=result["error"])
    return result


@app.get("/api/expenses")
def get_expenses(
    month: str = Query(pattern=r"^\d{4}-\d{2}$"),
) -> dict:
    """Return one month's expense summary through the backend."""
    try:
        summary = get_dashboard_data(month)
    except (ValueError, DatabaseError) as error:
        status_code = 422 if isinstance(error, ValueError) else 500
        raise HTTPException(status_code=status_code, detail=str(error)) from error

    return {"success": True, "expenses": summary}


@app.post("/api/chat")
def post_chat(request: ChatRequest) -> dict:
    """Run one chat workflow through the backend."""
    try:
        reply = chat_with_expensewise(request.session_id, request.message)
    except (ValueError, DatabaseError) as error:
        status_code = 422 if isinstance(error, ValueError) else 500
        raise HTTPException(status_code=status_code, detail=str(error)) from error

    if is_ai_error(reply):
        raise HTTPException(status_code=503, detail=reply)

    return {"success": True, "reply": reply, "tool_used": None}
