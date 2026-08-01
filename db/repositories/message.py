from sqlalchemy import select

from db.session import SessionLocal
from db.models import Message
from models import IncomingMessage
from db.repositories.user import get_user_id_by_telegram_id


def message_exists(update_id: int) -> bool:
    session = SessionLocal()
    try:
        stmt = select(Message).where(Message.update_id == update_id)
        exists = session.execute(stmt).scalar_one_or_none()
        return exists is not None
    finally:
        session.close()


def save_messages(messages: list[IncomingMessage], session=None) -> None:
    own_session = session is None
    if own_session:
        session = SessionLocal()
    try:
        for item in messages:
            stmt = select(Message).where(Message.update_id == item.update_id)
            existing = session.execute(stmt).scalar_one_or_none()
            if existing is not None:
                continue

            internal_user_id = get_user_id_by_telegram_id(item.user_id)
            if internal_user_id is None:
                continue

            message = Message(
                update_id=item.update_id,
                user_id=internal_user_id,
                text=item.text,
            )
            session.add(message)

        if own_session:
            session.commit()
    finally:
        if own_session:
            session.close()
