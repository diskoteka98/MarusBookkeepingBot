from datetime import datetime, timezone

from sqlalchemy import select

from db.session import SessionLocal
from db.models import Expense
from models import IncomingMessage
from db.repositories.message import save_messages
from sqlalchemy.orm import joinedload


def get_user_usd_expenses(user_id: int) -> list[dict]:
    session = SessionLocal()
    try:
        stmt = (
            select(Expense)
            .options(joinedload(Expense.user))
            .where(Expense.user_id == user_id, Expense.currency_code == "USD")
            .order_by(Expense.id)
        )
        expenses = session.execute(stmt).scalars().unique().all()

        result = []
        for expense in expenses:
            result.append(
                {
                    "note": expense.note,
                    "amount": expense.amount,
                    "currency_code": expense.currency_code,
                    "created_at": expense.created_at,
                    "username": expense.user.username,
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
    session=None,
) -> None:

    own_session = session is None
    if own_session:
        session = SessionLocal()
    try:
        stmt = select(Expense).where(Expense.message_update_id == message_update_id)
        existing = session.execute(stmt).scalar_one_or_none()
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

        if own_session:
            session.commit()
    finally:
        if own_session:
            session.close()


def save_message_and_expense(
    message: IncomingMessage,
    user_id: int,
    category_id: int,
    currency_code: str,
    amount: float,
    note: str,
) -> None:
    session = SessionLocal()
    try:
        save_messages([message], session=session)
        save_expense(
            user_id=user_id,
            category_id=category_id,
            currency_code=currency_code,
            amount=amount,
            message_update_id=message.update_id,
            note=note,
            session=session,
        )
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
