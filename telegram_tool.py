import requests

BOT_TOKEN=""
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

CHAT_ID=""

def  send_telgram_message(text):
    try:

        requests.post(
            TELEGRAM_API,
            json={
                "chat_id": CHAT_ID,
                "text": text
            }
        )
        print("Message sent to Telegram successfully.")
    except Exception as e:
        print(f"Error sending Telegram message: {e}")


