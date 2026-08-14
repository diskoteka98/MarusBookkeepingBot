from fastapi import APIRouter, Header, HTTPException

from config import WEBHOOK_SECRET
from bot_service import handle_messages
from parsers import prepare_messages_from_webhook_update

router = APIRouter(tags=["telegram"])


@router.post("/telegram/webhook")
def telegram_webhook(
    update: dict,
    x_telegram_bot_api_secret_token: str | None = Header(default=None),
):
    if x_telegram_bot_api_secret_token != WEBHOOK_SECRET:
        raise HTTPException(status_code=403, detail="Invalid secret token")
    try:
        messages = prepare_messages_from_webhook_update(update)
        handle_messages(messages)
    except Exception as e:
        print("webhook error:", e)  # или logging
    return {"ok": True}
