from db.session import SessionLocal
from db.models import Message
from models import IncomingMessage
from db.repositories.user import get_user_id_by_telegram_id


def message_exists(update_id: int) -> bool:
    session = SessionLocal()
    try:
        exists = session.query(Message).filter_by(update_id=update_id).first()
        return exists is not None
    finally:
        session.close()


def save_messages(messages: list[IncomingMessage]) -> None:
    session = SessionLocal()
    try:
        for item in messages:
            if message_exists(item.update_id):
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
        session.commit()
    finally:
        session.close()
