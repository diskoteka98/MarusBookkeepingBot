from db.models import Currency

from sqlalchemy import select


def list_currencies(session) -> list[Currency]:
    stmt = select(Currency).order_by(Currency.code)
    return list(session.execute(stmt).scalars().all())


def create_currency(session, code: str, symbol: str, name: str) -> Currency:
    currency = Currency(code=code, symbol=symbol, name=name)
    session.add(currency)
    session.commit()
    session.refresh(currency)
    return currency
