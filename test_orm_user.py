from database import get_user_id_by_telegram_id as old_get
from db.repositories.user import get_user_id_by_telegram_id as new_get

telegram_id = 7583643362  # твой реальный ID

old_result = old_get(telegram_id)
new_result = new_get(telegram_id)

print("Старая:", old_result)
print("Новая:", new_result)
print("Совпадают:", old_result == new_result)
