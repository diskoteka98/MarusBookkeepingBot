from db.session import SessionLocal
from sqlalchemy import select

from db.models import User

from datetime import datetime, timezone


def get_user_id_by_telegram_id(telegram_id: int) -> int | None:
    session = SessionLocal()
    try:
        stmt = select(User).where(User.telegram_id == telegram_id)
        user = session.execute(stmt).scalar_one_or_none()
        if user is None:
            return None
        return user.id
    finally:
        session.close()


def save_user(telegram_id: int, username: str | None) -> None:
    session = SessionLocal()
    try:
        stmt = select(User).where(User.telegram_id == telegram_id)
        existing = session.execute(stmt).scalar_one_or_none()
        if existing is not None:
            return
        user = User(
            telegram_id=telegram_id,
            username=username,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        session.add(user)
        session.commit()
    finally:
        session.close()
