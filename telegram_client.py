import time

import requests

from config import TELEGRAM_BOT_TOKEN


GET_UPDATES_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getUpdates"
SEND_MESSAGE_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"


def get_updates(offset: int) -> dict:
    max_attempts = 3

    for attempt in range(max_attempts):
        try:
            response = requests.get(GET_UPDATES_URL, params={"offset": offset})
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt + 1} failed:", e)
            if attempt == max_attempts - 1:
                raise

            time.sleep(2)
        except ValueError as e:
            print("JSON error:", e)
            raise


def send_message(chat_id: int, text: str) -> dict:
    response = requests.post(
        SEND_MESSAGE_URL,
        json={
            "chat_id": chat_id,
            "text": text,
        },
    )
    response.raise_for_status()
    return response.json()
