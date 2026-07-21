from db.session import SessionLocal
from db.models import Expense

from datetime import datetime, timezone


def get_user_usd_expenses(user_id: int) -> list[dict]:
    session = SessionLocal()
    try:
        expenses = (
            session.query(Expense)
            .filter_by(user_id=user_id, currency_code="USD")
            .order_by(Expense.id)
            .all()
        )
        result = []
        for expense in expenses:
            result.append(
                {
                    "note": expense.note,
                    "amount": expense.amount,
                    "currency_code": expense.currency_code,
                    "created_at": expense.created_at,
                }
            )
        return result
    finally:
        session.close()


def save_expense(
    user_id: int,
    category_id: int,
    currency_code: str,
    amount: float,
    message_update_id: int,
    note: str,
) -> None:
    session = SessionLocal()
    try:
        existing = (
            session.query(Expense)
            .filter_by(message_update_id=message_update_id)
            .first()
        )
        if existing is not None:
            return
        expense = Expense(
            user_id=user_id,
            category_id=category_id,
            currency_code=currency_code,
            amount=amount,
            message_update_id=message_update_id,
            note=note,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        session.add(expense)
        session.commit()
    finally:
        session.close()
