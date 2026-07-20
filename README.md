# MarusBookkeepingBot

Учебный Telegram-бот на Python для учёта расходов. Бот получает сообщения через Telegram Bot API,
сохраняет их в SQLite и постепенно строит предметную модель bookkeeping.

## Технологии

- Python
- requests
- python-dotenv
- SQLite (raw SQL, без ORM)

## Подготовка

1. Создать и активировать виртуальное окружение.
2. Установить зависимости:

```bash
pip install -r requirements.txt
```

3. Создать файл `.env` в корне проекта по примеру `.env.example`:

```env
TELEGRAM_BOT_TOKEN=your_real_bot_token
```

Файл `.env` нужен только локально. Его нельзя коммитить в git, потому что там лежат
секреты проекта.

## Запуск

```bash
python main.py
```

Бот работает в режиме polling: каждые 2 секунды проверяет новые сообщения в Telegram.
В чате бот пока не отвечает — он только сохраняет данные в базу.

## Как Работает Проект

```text
main.py
  -> bot_service.process_updates_once()
      -> get_last_update_id()          # закладка из bot_state
      -> telegram_client.get_updates() # HTTP-запрос к Telegram
      -> parsers.prepare_messages()    # сырой JSON -> dict
      -> save_user()                   # пользователь в users
      -> save_messages()               # сообщение в messages
      -> save_last_update_id()         # обновить bot_state
```

## Структура Слоёв

- `main.py` — точка входа, бесконечный цикл polling.
- `config.py` — настройки из переменных окружения.
- `telegram_client.py` — HTTP-клиент для Telegram API.
- `parsers.py` — преобразование сырого JSON в данные проекта.
- `bot_service.py` — бизнес-логика одного шага работы бота.
- `database.py` — слой хранения данных в SQLite (raw SQL).

## База Данных

Все данные хранятся в одном файле `data_base.db`.

### Таблицы

| Таблица | Назначение |
|---|---|
| `users` | Пользователи бота |
| `messages` | Сырые сообщения из Telegram |
| `bot_state` | Закладка `last_update_id` для polling |
| `categories` | Справочник категорий расходов |
| `currencies` | Справочник валют |
| `expenses` | Факты расходов |

### Связи

```text
users.id           <── messages.user_id
users.id           <── expenses.user_id
categories.id      <── expenses.category_id
currencies.code    <── expenses.currency_code
messages.update_id <── expenses.message_update_id
```

### Два id у пользователя

- `users.telegram_id` — внешний id из Telegram (длинный).
- `users.id` — внутренний id в нашей БД (короткий).
- `messages.user_id` и `expenses.user_id` ссылаются на внутренний `users.id`.

## Просмотр Базы в Cursor

Установи расширение **SQLite Viewer** и открой файл `data_base.db` в боковой панели.
Так можно смотреть таблицы и строки после работы бота.

## Ручные Команды для Проверки

Создание таблиц происходит при запуске `python main.py` через `initialize_storage()`.
Для отдельных операций можно вызывать функции напрямую:

```bash
# добавить категорию
python -c "from database import save_category; save_category('еда')"

# добавить валюту
python -c "from database import save_currency; save_currency('USD', '$', 'US Dollar')"

# сохранить расход вручную (id должны существовать в связанных таблицах)
python -c "from database import save_expense; save_expense(1, 1, 'USD', 5.0, 937513926, 'кофе')"

# сообщения с именами пользователей
python -c "from database import get_messages_with_users; print(get_messages_with_users())"

# расходы со всеми связанными данными
python -c "from database import get_expenses_with_details; print(get_expenses_with_details())"
```

## Важные Локальные Файлы

- `.env` — реальные секреты, не коммитится.
- `.env.example` — пример нужных переменных окружения.
- `data_base.db` — локальная SQLite-база, не коммитится.

## Что Дальше

- `dataclass` для входящих сообщений и расходов.
- SQLAlchemy ORM поверх текущей схемы.
- Парсинг текста вроде `кофе 5$` в сумму, валюту и категорию.
- HTTP API (FastAPI) для чтения и создания расходов.
