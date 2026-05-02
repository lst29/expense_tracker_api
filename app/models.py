from pydantic import BaseModel, Field
from datetime import date

class ExpenseCreate(BaseModel):
    amount: float
    description: str
    created_at: date = Field(default_factory=date.today)

class Expense(ExpenseCreate):
    id: int