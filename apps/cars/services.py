import requests

from django.conf import settings
from django.utils import timezone


def get_lead_text(lead):
    return f"""Заявка autosat

Имя: {lead.name}
Телефон: {lead.phone}
Дата: {timezone.localtime(lead.created_at).strftime("%d.%m.%Y %H:%M")}
Статус: {lead.get_status_display()}"""


def send_lead_to_telegram(lead):
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": settings.TELEGRAM_CHAT_ID,
            "text": get_lead_text(lead),
            "reply_markup": {
                "inline_keyboard": [
                    [
                        {
                            "text": "Пометить как обработанную",
                            "callback_data": f"lead_done:{lead.id}",
                        }
                    ]
                ]
            },
        },
        timeout=10,
    )

    data = response.json()

    if data.get("ok"):
        lead.telegram_message_id = data["result"]["message_id"]
        lead.save(update_fields=["telegram_message_id"])


def edit_lead_telegram_message(lead):
    if not lead.telegram_message_id:
        return

    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/editMessageText"

    requests.post(
        url,
        json={
            "chat_id": settings.TELEGRAM_CHAT_ID,
            "message_id": lead.telegram_message_id,
            "text": get_lead_text(lead),
        },
        timeout=10,
    )


def answer_callback_query(callback_query_id, text="Заявка помечена как обработанная"):
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/answerCallbackQuery"

    requests.post(
        url,
        json={
            "callback_query_id": callback_query_id,
            "text": text,
            "show_alert": False,
        },
        timeout=10,
    )