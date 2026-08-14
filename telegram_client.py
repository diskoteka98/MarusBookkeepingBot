import time

import requests

from config import TELEGRAM_BOT_TOKEN


GET_UPDATES_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getUpdates"
SEND_MESSAGE_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

SET_WEBHOOK_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/setWebhook"
DELETE_WEBHOOK_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/deleteWebhook"
GET_WEBHOOK_INFO_URL = (
    f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getWebhookInfo"
)


def set_webhook(url: str, *, secret_token: str | None = None) -> dict:
    payload = {"url": url}
    if secret_token is not None:
        payload["secret_token"] = secret_token
    response = requests.post(SET_WEBHOOK_URL, json=payload)
    response.raise_for_status()
    return response.json()


def delete_webhook() -> dict:
    response = requests.post(DELETE_WEBHOOK_URL)
    response.raise_for_status()
    return response.json()


def get_webhook_info() -> dict:
    response = requests.get(GET_WEBHOOK_INFO_URL)
    response.raise_for_status()
    return response.json()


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
