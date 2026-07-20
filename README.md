# MarusBookkeepingBot

Telegram-бот для учёта личных расходов. Пишешь в чат трату — бот сохраняет её в базу.
Пишешь `report` — получаешь сводку.

## Возможности

- Парсинг расходов из текста: `кофе 5$`, `такси 12 usd`, `обед 8 €`
- Хранение пользователей, сообщений, категорий, валют и расходов в SQLite
- Команда `report` — список всех расходов в USD с итогом
- Polling Telegram Bot API без сторонних фреймворков

## Технологии

- Python 3.12
- requests
- python-dotenv
- SQLite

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

## Запуск

```bash
python main.py
```

## Использование

Отправь боту сообщение в формате `название сумма валюта`:

```text
кофе 5$
такси 300 uah
обед 12 eur
```

Бот сохранит расход в базу. Чтобы получить отчёт:

```text
report
```

Бот ответит списком расходов и итоговой суммой.

## Структура проекта

| Файл | Назначение |
|---|---|
| `main.py` | Точка входа, polling-цикл |
| `config.py` | Настройки из переменных окружения |
| `telegram_client.py` | HTTP-клиент для Telegram API |
| `parsers.py` | Преобразование JSON от Telegram в `IncomingMessage` |
| `expense_parser.py` | Парсинг текста расхода в `ParsedExpense` |
| `bot_service.py` | Бизнес-логика: сохранение, парсинг, отчёт |
| `database.py` | Слой хранения данных в SQLite |
| `models.py` | Dataclass-модели: `IncomingMessage`, `ParsedExpense` |

## База данных

Все данные хранятся в одном файле `data_base.db` (не коммитится).

| Таблица | Назначение |
|---|---|
| `users` | Пользователи бота |
| `messages` | Входящие сообщения из Telegram |
| `bot_state` | Закладка polling offset |
| `categories` | Справочник категорий расходов |
| `currencies` | Справочник валют |
| `expenses` | Записи расходов |
