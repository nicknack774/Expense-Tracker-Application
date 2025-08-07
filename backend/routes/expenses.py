
from fastapi import APIRouter
from pydantic import BaseModel
import sqlite3

router = APIRouter()

class Expense(BaseModel):
    description: str
    amount: float
    category: str

@router.post("/add_expense")
def add_expense(expense: Expense):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS expenses (description TEXT, amount REAL, category TEXT)")
    cursor.execute("INSERT INTO expenses (description, amount, category) VALUES (?, ?, ?)", 
                   (expense.description, expense.amount, expense.category))
    conn.commit()
    conn.close()
    return {"message": "Expense added successfully"}
