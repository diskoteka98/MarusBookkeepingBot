from db.session import engine, Base

from db.models import User, Message, BotState, Expense, Category, Currency


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
