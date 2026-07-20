import re

from models import ParsedExpense


def parse_expense_text(text: str) -> ParsedExpense | None:
    if not text:
        return None

    text = text.strip()
    pattern = r"^(.+?)\s+(\d+(?:[.,]\d+)?)\s*(\$|usd|eur|€|uah|грн)$"
    match = re.match(pattern, text, re.IGNORECASE)

    if not match:
        return None

    note = match.group(1).strip()
    amount = float(match.group(2).replace(",", "."))
    currency_raw = match.group(3).lower()

    currency_map = {
        "$": "USD",
        "usd": "USD",
        "€": "EUR",
        "eur": "EUR",
        "грн": "UAH",
        "uah": "UAH",
    }

    return ParsedExpense(
        note=note,
        amount=amount,
        currency_code=currency_map[currency_raw],
    )
