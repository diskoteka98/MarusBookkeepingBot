from database import (
    create_table,
    create_table_categories,
    create_table_currencies,
    create_table_expenses,
    create_table_state,
    create_table_users,
    get_last_update_id,
    get_user_id_by_telegram_id,
    get_user_usd_expenses,
    save_expense,
    save_last_update_id,
    save_messages,
    save_user,
)
from expense_parser import parse_expense_text
from parsers import prepare_messages
from telegram_client import get_updates, send_message


def initialize_storage():
    create_table()
    create_table_state()
    create_table_users()
    create_table_categories()
    create_table_currencies()
    create_table_expenses()


def process_updates_once():
    offset = get_last_update_id() + 1
    data = get_updates(offset)
    messages = prepare_messages(data)

    if not messages:
        return

    for message in messages:
        save_user(message.user_id, message.username)

    save_messages(messages)

    for message in messages:
        text = (message.text or "").strip().lower()

        if text == "report":
            internal_user_id = get_user_id_by_telegram_id(message.user_id)
            if internal_user_id is None:
                continue

            expenses = get_user_usd_expenses(internal_user_id)
            report_text = build_usd_report(expenses)
            send_message(message.chat_id, report_text)
            continue

        parsed = parse_expense_text(message.text)
        if not parsed:
            continue

        internal_user_id = get_user_id_by_telegram_id(message.user_id)
        if internal_user_id is None:
            continue

        save_expense(
            user_id=internal_user_id,
            category_id=1,
            currency_code=parsed.currency_code,
            amount=parsed.amount,
            message_update_id=message.update_id,
            note=parsed.note,
        )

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
