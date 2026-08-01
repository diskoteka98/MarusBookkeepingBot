"""
Модуль 5: индексы и EXPLAIN QUERY PLAN.
Запуск: python demo_explain_index.py

Что смотреть в выводе:
- ДО:   SCAN expenses          → полный перебор
- ПОСЛЕ: SEARCH ... USING INDEX → поиск по оглавлению
"""

from sqlalchemy import text
from db.session import engine

REPORT_SQL = """
SELECT note, amount, currency_code, created_at
FROM expenses
WHERE user_id = 1 AND currency_code = 'USD'
ORDER BY id
"""

INDEX_NAME = "ix_expenses_user_currency_demo"


def explain(label: str) -> None:
    print(f"\n=== {label} ===")
    with engine.connect() as conn:
        rows = conn.execute(text(f"EXPLAIN QUERY PLAN {REPORT_SQL}")).fetchall()
        for row in rows:
            # SQLite: (id, parent, notused, detail)
            print(row[-1])


def create_demo_index() -> None:
    with engine.begin() as conn:
        conn.execute(
            text(
                f"""
                CREATE INDEX IF NOT EXISTS {INDEX_NAME}
                ON expenses (user_id, currency_code)
                """
            )
        )
    print(f"\nСоздан временный индекс: {INDEX_NAME}")


def drop_demo_index() -> None:
    with engine.begin() as conn:
        conn.execute(text(f"DROP INDEX IF EXISTS {INDEX_NAME}"))
    print(f"\nУдалён временный индекс: {INDEX_NAME} (БД снова как до эксперимента)")


def show_existing_indexes() -> None:
    print("\n=== Индексы таблицы expenses сейчас ===")
    with engine.connect() as conn:
        rows = conn.execute(
            text(
                "SELECT name, sql FROM sqlite_master WHERE type='index' AND tbl_name='expenses'"
            )
        ).fetchall()
        if not rows:
            print("(явных индексов нет; UNIQUE даёт sqlite_autoindex_*)")
        for name, sql in rows:
            print(f"- {name}: {sql}")


if __name__ == "__main__":
    show_existing_indexes()
    explain("ДО индекса (ожидай SCAN)")

    create_demo_index()
    show_existing_indexes()
    explain("ПОСЛЕ индекса (ожидай SEARCH ... INDEX)")

    drop_demo_index()
    explain("После DROP (снова SCAN)")
