from datetime import datetime, timezone
import sqlite3 as sq


def create_table():
    with sq.connect("data_base.db") as con:
        con.execute("PRAGMA foreign_keys = ON")
        cur = con.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                update_id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                text TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
            """
        )


def create_table_state():
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
        CREATE TABLE IF NOT EXISTS bot_state (
        id INTEGER PRIMARY KEY,
        last_update_id INTEGER
        )
        """
        )


def create_table_users():
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER NOT NULL UNIQUE,
                username TEXT,
                created_at TEXT NOT NULL
            )
            """
        )


def get_user_id_by_telegram_id(telegram_id):
    with sq.connect("data_base.db") as con:
        con.execute("PRAGMA foreign_keys = ON")
        cur = con.cursor()
        cur.execute(
            """
            SELECT id FROM users
            WHERE telegram_id = ?
            """,
            (telegram_id,),
        )
        result = cur.fetchone()
        if result is None:
            return None
        return result[0]


def save_user(telegram_id, username):
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            INSERT OR IGNORE INTO users (telegram_id, username, created_at)
            VALUES (?, ?, ?)
            """,
            (
                telegram_id,
                username,
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        con.commit()


def get_last_update_id():
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
        SELECT last_update_id FROM bot_state
        ORDER BY id DESC
        LIMIT 1
        """
        )
        result = cur.fetchone()

        if result is None:
            return 0

        return result[0] or 0


def save_last_update_id(last_id):
    with sq.connect("data_base.db") as con:
        cur = con.cursor()

        cur.execute(
            """
        DELETE FROM bot_state
        """
        )

        cur.execute(
            """
        INSERT INTO bot_state (last_update_id)
        VALUES (?)
        """,
            (last_id,),
        )

        con.commit()


def save_messages(data):
    with sq.connect("data_base.db") as con:
        con.execute("PRAGMA foreign_keys = ON")
        cur = con.cursor()

        for item in data:
            if message_exists(item["update_id"]):
                continue

            internal_user_id = get_user_id_by_telegram_id(item["user_id"])
            if internal_user_id is None:
                continue

            cur.execute(
                """
                INSERT OR IGNORE INTO messages (update_id, user_id, text)
                VALUES (?, ?, ?)
                """,
                (item["update_id"], internal_user_id, item["text"]),
            )

        con.commit()


def message_exists(update_id):
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute("SELECT 1 FROM messages WHERE update_id = ?", (update_id,))
        result = cur.fetchone()

        return result is not None


def save_messages(data):
    with sq.connect("data_base.db") as con:
        con.execute("PRAGMA foreign_keys = ON")
        cur = con.cursor()

        for item in data:
            if message_exists(item.update_id):
                continue

            internal_user_id = get_user_id_by_telegram_id(item.user_id)
            if internal_user_id is None:
                continue

            cur.execute(
                """
                INSERT OR IGNORE INTO messages (update_id, user_id, text)
                VALUES (?, ?, ?)
                """,
                (item.update_id, internal_user_id, item.text),
            )

        con.commit()


def get_messages_with_users():
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            SELECT
                messages.update_id,
                messages.text,
                users.id,
                users.telegram_id,
                users.username
            FROM messages
            JOIN users ON users.id = messages.user_id
            """
        )
        rows = cur.fetchall()

        result = []
        for row in rows:
            result.append(
                {
                    "update_id": row[0],
                    "text": row[1],
                    "user_id": row[2],
                    "telegram_id": row[3],
                    "username": row[4],
                }
            )
        return result


def create_table_categories():
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            )
            """
        )


def save_category(name):
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            INSERT OR IGNORE INTO categories (name)
            VALUES (?)
            """,
            (name,),
        )
        con.commit()


def create_table_currencies():
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS currencies (
                code TEXT PRIMARY KEY,
                symbol TEXT,
                name TEXT NOT NULL UNIQUE
            )
            """
        )


def save_currency(code, symbol, name):
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            INSERT OR IGNORE INTO currencies (code, symbol, name)
            VALUES (?, ?, ?)
            """,
            (code, symbol, name),
        )
        con.commit()


def create_table_expenses():
    with sq.connect("data_base.db") as con:
        con.execute("PRAGMA foreign_keys = ON")
        cur = con.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                category_id INTEGER NOT NULL,
                currency_code TEXT NOT NULL,
                amount REAL NOT NULL,
                message_update_id INTEGER UNIQUE,
                note TEXT,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (category_id) REFERENCES categories(id),
                FOREIGN KEY (currency_code) REFERENCES currencies(code),
                FOREIGN KEY (message_update_id) REFERENCES messages(update_id)
            )
            """
        )


def save_expense(
    user_id,
    category_id,
    currency_code,
    amount,
    message_update_id,
    note,
):
    with sq.connect("data_base.db") as con:
        con.execute("PRAGMA foreign_keys = ON")
        cur = con.cursor()
        cur.execute(
            """
            INSERT OR IGNORE INTO expenses (
                user_id,
                category_id,
                currency_code,
                amount,
                message_update_id,
                note,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                category_id,
                currency_code,
                amount,
                message_update_id,
                note,
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        con.commit()


def get_expenses_with_details():
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            SELECT
                expenses.id,
                expenses.amount,
                expenses.currency_code,
                expenses.note,
                expenses.created_at,
                users.id,
                users.username,
                users.telegram_id,
                categories.id,
                categories.name,
                currencies.symbol,
                currencies.name,
                messages.update_id,
                messages.text
            FROM expenses
            JOIN users ON users.id = expenses.user_id
            JOIN categories ON categories.id = expenses.category_id
            JOIN currencies ON currencies.code = expenses.currency_code
            JOIN messages ON messages.update_id = expenses.message_update_id
            """
        )
        rows = cur.fetchall()

        result = []
        for row in rows:
            result.append(
                {
                    "expense_id": row[0],
                    "amount": row[1],
                    "currency_code": row[2],
                    "note": row[3],
                    "created_at": row[4],
                    "user_id": row[5],
                    "username": row[6],
                    "telegram_id": row[7],
                    "category_id": row[8],
                    "category_name": row[9],
                    "currency_symbol": row[10],
                    "currency_name": row[11],
                    "message_update_id": row[12],
                    "message_text": row[13],
                }
            )
        return result


def get_user_usd_expenses(user_id: int) -> list[dict]:
    with sq.connect("data_base.db") as con:
        cur = con.cursor()
        cur.execute(
            """
            SELECT note, amount, currency_code, created_at
            FROM expenses
            WHERE user_id = ?
              AND currency_code = 'USD'
            ORDER BY id
            """,
            (user_id,),
        )
        rows = cur.fetchall()

        result = []
        for row in rows:
            result.append(
                {
                    "note": row[0],
                    "amount": row[1],
                    "currency_code": row[2],
                    "created_at": row[3],
                }
            )
        return result
