import sqlite3
from database import save_user as old_save
from db.repositories.user import save_user as new_save
from db.repositories.user import get_user_id_by_telegram_id

TEST_TELEGRAM_ID = 999868777  # несуществующий ID

# очистка тестового пользователя если был
con = sqlite3.connect("data_base.db")
con.execute("DELETE FROM users WHERE telegram_id = ?", (TEST_TELEGRAM_ID,))
con.commit()
con.close()

# сохраняем через ORM
new_save(TEST_TELEGRAM_ID, "test_user")

# проверяем
user_id = get_user_id_by_telegram_id(TEST_TELEGRAM_ID)
print("ID после save:", user_id)  # число, не None

# повторный save — не должен упасть (OR IGNORE)
new_save(TEST_TELEGRAM_ID, "test_user")
print("Повторный save: OK")
