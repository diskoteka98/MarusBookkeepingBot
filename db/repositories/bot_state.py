from sqlalchemy import delete, select

from db.session import SessionLocal
from db.models import BotState


def get_last_update_id() -> int:
    session = SessionLocal()
    try:
        stmt = select(BotState).order_by(BotState.id.desc())
        bot_state = session.execute(stmt).scalars().first()
        if bot_state is None or bot_state.last_update_id is None:
            return 0
        return bot_state.last_update_id
    finally:
        session.close()


def save_last_update_id(last_id: int) -> None:
    session = SessionLocal()
    try:
        session.execute(delete(BotState))
        session.add(BotState(last_update_id=last_id))
        session.commit()
    finally:
        session.close()
