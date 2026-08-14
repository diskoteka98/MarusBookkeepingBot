from sqlalchemy import select

from db.models import Category


def list_category(session) -> list[Category]:
    stmt = select(Category).order_by(Category.id)
    return list(session.execute(stmt).scalars().all())


def create_category(session, *, name: str) -> Category:
    category = Category(name=name)
    session.add(category)
    session.commit()
    session.refresh(category)
    return category
