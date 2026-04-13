from pydantic import BaseModel

class ExpenseCreate(BaseModel):
    amount: float
    description: str

class Expense(ExpenseCreate):
    id: int