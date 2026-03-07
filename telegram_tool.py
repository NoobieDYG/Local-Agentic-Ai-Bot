import requests

BOT_TOKEN="Your token"
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

CHAT_ID="your chat id"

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

if __name__ == "__main__":
    send_telgram_message("Hello from Telegram Bot!")
