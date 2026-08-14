from db.repositories.user import get_user_id_by_telegram_id, save_user
from db.repositories.expense import (
    get_user_usd_expenses,
    save_message_and_expense,
)
from db.repositories.bot_state import get_last_update_id, save_last_update_id
from db.repositories.message import save_messages

from db.init_db import init_db

from expense_parser import parse_expense_text
from models import IncomingMessage
from parsers import prepare_messages
from telegram_client import get_updates, send_message


def initialize_storage():
    init_db()


def process_updates_once():
    offset = get_last_update_id() + 1
    data = get_updates(offset)
    messages = prepare_messages(data)

    if not messages:
        return

    handle_messages(messages)

    last_id = max(message.update_id for message in messages)
    save_last_update_id(last_id)


def build_usd_report(expenses: list[dict]) -> str:
    if not expenses:
        return "Пока нет расходов в USD."

    lines = ["Расходы (USD):"]
    for item in expenses:
        lines.append(f"- {item['note']} — {item['amount']} USD")

    total = sum(item["amount"] for item in expenses)
    lines.append("")
    lines.append(f"Итого: {total} USD")
    return "\n".join(lines)


def handle_messages(messages: list[IncomingMessage]) -> None:

    for message in messages:
        save_user(message.user_id, message.username)

    for message in messages:
        text = (message.text or "").strip().lower()

        if text == "report":
            save_messages([message])

            internal_user_id = get_user_id_by_telegram_id(message.user_id)
            if internal_user_id is None:
                continue

            expenses = get_user_usd_expenses(internal_user_id)
            report_text = build_usd_report(expenses)
            send_message(message.chat_id, report_text)
            continue

        parsed = parse_expense_text(message.text)
        if not parsed:
            save_messages([message])
            continue

        internal_user_id = get_user_id_by_telegram_id(message.user_id)
        if internal_user_id is None:
            continue

        save_message_and_expense(
            message=message,
            user_id=internal_user_id,
            category_id=1,
            currency_code=parsed.currency_code,
            amount=parsed.amount,
            note=parsed.note,
        )
