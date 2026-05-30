"""Telegram publishing tool.

Uses the Telegram Bot API to send a message to a channel/chat.
Required values (bot token and chat id) are read from the .env file.
"""

import os
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

import requests
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")


def publish_to_telegram(text: str) -> dict:
    """Publish the given text to Telegram.

    Returns:
        A dict with the send status (ok and details).
    """
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        return {
            "ok": False,
            "error": "TELEGRAM_BOT_TOKEN یا TELEGRAM_CHAT_ID در فایل .env تنظیم نشده است.",
        }

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": False,
    }

    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        return {"ok": True, "response": response.json()}
    except requests.RequestException as exc:
        return {"ok": False, "error": str(exc)}


if __name__ == "__main__":
    # Quick send test
    result = publish_to_telegram("پیام تستی از ربات LangGraph ✅")
    print(result)
