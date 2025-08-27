from datetime import datetime, date
from calendar import monthrange
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.db.deps import get_db, get_current_user
from app.db import models
from app.db.schemas import ExpenseCreate, ExpenseUpdate, ExpenseOut, ReportItem

router = APIRouter(prefix="/expenses", tags=["expenses"])

@router.post("", response_model=ExpenseOut, status_code=201)
def create_expense(expense_in: ExpenseCreate, 
                   db: Session = Depends(get_db), 
                   current_user: models.User = Depends(get_current_user)):
    expense = models.Expense(
        user_id=current_user.id,
        amount=expense_in.amount,
        category=expense_in.category,
        date=expense_in.date,
        description=expense_in.description,
    )
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense

@router.get("", response_model=List[ExpenseOut])
def list_expenses(db: Session = Depends(get_db),
                  current_user: models.User = Depends(get_current_user)):
    q = select(models.Expense).where(models.Expense.user_id == current_user.id).order_by(models.Expense.date.desc())
    expenses = db.execute(q).scalars().all()
    return expenses

@router.put("/{expense_id}", response_model=ExpenseOut)
def update_expense(expense_id: int, expense_in: ExpenseUpdate,
                   db: Session = Depends(get_db),
                   current_user: models.User = Depends(get_current_user)):
    expense = db.get(models.Expense, expense_id)
    if not expense or expense.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Expense not found")

    if expense_in.amount is not None:
        expense.amount = expense_in.amount
    if expense_in.category is not None:
        expense.category = expense_in.category
    if expense_in.date is not None:
        expense.date = expense_in.date
    if expense_in.description is not None:
        expense.description = expense_in.description

    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense

@router.delete("/{expense_id}", status_code=204)
def delete_expense(expense_id: int,
                   db: Session = Depends(get_db),
                   current_user: models.User = Depends(get_current_user)):
    expense = db.get(models.Expense, expense_id)
    if not expense or expense.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Expense not found")
    db.delete(expense)
    db.commit()
    return None

@router.get("/report", response_model=List[ReportItem])
def monthly_report(month: str = Query(..., description="YYYY-MM"),
                   db: Session = Depends(get_db),
                   current_user: models.User = Depends(get_current_user)):
    # Validate month input
    try:
        year, mon = map(int, month.split("-"))
        start_date = date(year, mon, 1)
        last_day = monthrange(year, mon)[1]
        end_date = date(year, mon, last_day)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid month format. Use YYYY-MM")

    q = (
        select(models.Expense.category, func.sum(models.Expense.amount).label("total"))
        .where(
            (models.Expense.user_id == current_user.id) &
            (models.Expense.date >= start_date) &
            (models.Expense.date <= end_date)
        )
        .group_by(models.Expense.category)
        .order_by(models.Expense.category.asc())
    )
    rows = db.execute(q).all()
    return [{"category": r[0], "total": float(r[1])} for r in rows]
