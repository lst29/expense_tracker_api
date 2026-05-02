from fastapi import FastAPI
from .models import ExpenseCreate, Expense
from .db import init_db, get_db

app = FastAPI(title="Expense Tracker API", version="0.1.0")
init_db()

@app.post("/expenses", response_model=Expense)
def create_expense(item: ExpenseCreate):
    con = get_db()
    cur = con.cursor()
    cur.execute("INSERT INTO expenses (amount, description, created_at) VALUES (?, ?, ?)",
                (item.amount, item.description, item.created_at))
    con.commit()
    new_id = cur.lastrowid
    con.close()
    return Expense(id=new_id, amount=item.amount, description=item.description, created_at=item.created_at)

@app.get("/expenses", response_model=list[Expense])
def get_expenses():
    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT id, amount, description, created_at FROM expenses")
    rows = cur.fetchall()
    con.close()
    return [dict(row) for row in rows]