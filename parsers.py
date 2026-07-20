from models import IncomingMessage


def prepare_messages(data: dict) -> list[IncomingMessage]:
    formatted_data = []

    for update in data["result"]:
        update_id = update.get("update_id")
        username = update["message"]["from"].get("username")
        user_id = update["message"]["from"].get("id")
        text = update["message"].get("text")
        chat_id = update["message"]["chat"].get("id")

        formatted_data.append(
            IncomingMessage(
                update_id=update_id,
                username=username,
                user_id=user_id,
                text=text,
                chat_id=chat_id,
            )
        )

    return formatted_data
