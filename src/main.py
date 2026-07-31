from typing import Dict, List, Optional
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Smart Expense Tracker API")


class Expense(BaseModel):
    id: str
    title: str = Field(min_length=1)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    date: str = Field(min_length=1)


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    date: str = Field(min_length=1)


class ExpenseSummary(BaseModel):
    category: str
    total: float


expenses: Dict[str, Expense] = {}


@app.get("/")
def read_root() -> dict:
    return {"message": "Smart Expense Tracker API"}


@app.post("/expenses", response_model=Expense, status_code=201)
def create_expense(expense: ExpenseCreate) -> Expense:
    expense_id = str(uuid4())
    new_expense = Expense(
        id=expense_id,
        title=expense.title,
        amount=expense.amount,
        category=expense.category,
        date=expense.date,
    )
    expenses[expense_id] = new_expense
    return new_expense


@app.get("/expenses", response_model=List[Expense])
def list_expenses() -> List[Expense]:
    return list(expenses.values())


@app.get("/expenses/category/{category}", response_model=List[Expense])
def get_expenses_by_category(category: str) -> List[Expense]:
    return [expense for expense in expenses.values() if expense.category.lower() == category.lower()]


@app.get("/expenses/total")
def get_total_expenses() -> dict:
    total = sum(expense.amount for expense in expenses.values())
    return {"total": round(total, 2)}


@app.get("/expenses/total/{category}", response_model=ExpenseSummary)
def get_total_by_category(category: str) -> ExpenseSummary:
    total = sum(
        expense.amount
        for expense in expenses.values()
        if expense.category.lower() == category.lower()
    )
    return ExpenseSummary(category=category, total=round(total, 2))


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: str) -> dict:
    if expense_id not in expenses:
        raise HTTPException(status_code=404, detail="Expense not found")
    del expenses[expense_id]
    return {"message": "Expense deleted successfully"}
