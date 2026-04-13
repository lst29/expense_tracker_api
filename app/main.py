from fastapi import FastAPI
from .models import ExpenseCreate, Expense

app = FastAPI(title="Expense Tracker API", version="0.1.0")

fake_db: list[Expense] = []
next_id = 1

@app.post("/expenses", response_model=Expense)
def create_expense(item: ExpenseCreate):
    global next_id
    data = item.model_dump()
    new_expense = Expense(id=next_id, **data)
    
    fake_db.append(new_expense)
    next_id += 1
    return new_expense

@app.get("/expenses", response_model=list[Expense])
def get_expenses():
    return fake_db