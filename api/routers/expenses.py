from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from api.deps import get_db
from api.schemas import ExpenseCreate, ExpenseOut
from db.models import User
from db.repositories.expense import (
    create_expense,
    get_expense_by_id,
    list_expenses,
)

router = APIRouter(prefix="/expenses", tags=["expenses"])


@router.get("", response_model=list[ExpenseOut])
def get_expenses(
    session: Session = Depends(get_db),
    limit: int = 50,
    offset: int = 0,
):
    expenses = list_expenses(session, limit=limit, offset=offset)
    return expenses


@router.get("/{expense_id}", response_model=ExpenseOut)
def get_expense(
    expense_id: int,
    session: Session = Depends(get_db),
):
    expense = get_expense_by_id(session, expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


@router.post("", response_model=ExpenseOut, status_code=201)
def post_expenses(
    payload: ExpenseCreate,
    session: Session = Depends(get_db),
):
    stmt = select(User).where(User.telegram_id == payload.telegram_id)
    user = session.execute(stmt).scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    expense = create_expense(
        session,
        user_id=user.id,
        category_id=payload.category_id,
        currency_code=payload.currency_code,
        amount=payload.amount,
        note=payload.note,
    )
    return expense
