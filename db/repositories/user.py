from db.session import SessionLocal
from db.models import User

from datetime import datetime, timezone


def get_user_id_by_telegram_id(telegram_id: int) -> int | None:
    session = SessionLocal()
    try:
        user = session.query(User).filter_by(telegram_id=telegram_id).first()
        if user is None:
            return None
        return user.id
    finally:
        session.close()


def save_user(telegram_id: int, username: str | None) -> None:
    session = SessionLocal()
    try:
        existing = session.query(User).filter_by(telegram_id=telegram_id).first()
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
