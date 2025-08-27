from datetime import date
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field

# ===== Users =====
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)

class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

# ===== Expenses =====
class ExpenseBase(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=1, max_length=50)
    date: date
    description: Optional[str] = None

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseUpdate(BaseModel):
    amount: Optional[float] = Field(default=None, gt=0)
    category: Optional[str] = Field(default=None, min_length=1, max_length=50)
    date: Optional[date] = None
    description: Optional[str] = None

class ExpenseOut(ExpenseBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

class ReportItem(BaseModel):
    category: str
    total: float
