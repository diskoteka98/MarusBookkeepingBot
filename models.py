from dataclasses import dataclass


@dataclass
class IncomingMessage:
    update_id: int
    user_id: int
    chat_id: int
    text: str | None
    username: str | None = None


@dataclass
class ParsedExpense:
    note: str
    amount: float
    currency_code: str
