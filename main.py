import time

from bot_service import initialize_storage, process_updates_once
from config import POLLING_DELAY_SECONDS


def main():
    initialize_storage()

    while True:
        try:
            process_updates_once()
        except Exception as e:
            print("Error", e)

        time.sleep(POLLING_DELAY_SECONDS)


if __name__ == '__main__':
    main()
