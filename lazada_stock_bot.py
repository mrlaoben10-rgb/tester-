import requests
import time
from bs4 import BeautifulSoup
import telegram

# CONFIGURATION
TELEGRAM_BOT_TOKEN = "8217027884:AAFCmvjkYc3snXP-9gNYQxK9Z5Bk9fBh32s"
PRODUCT_URL = "https://www.lazada.sg/products/pdp-i3569148972-s23573279698.html"
CHECK_INTERVAL = 15 # seconds

bot = telegram.Bot(token=TELEGRAM_BOT_TOKEN)
chat_id = None  # Will auto-detect

def detect_chat_id():
    global chat_id
    updates = bot.get_updates()
    for u in updates:
        if u.message:
            chat_id = u.message.chat.id
            print(f"Detected chat_id: {chat_id}")
            break

def send_message(text):
    global chat_id
    if chat_id is None:
        detect_chat_id()
    if chat_id is not None:
        bot.send_message(chat_id=chat_id, text=text)
    else:
        print("Chat ID not detected. Send a message to your bot first.")

def check_stock():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(PRODUCT_URL, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text().lower()
    return "add to cart" in text or "buy now" in text

def main():
    print("Bot is running… send a message to your bot to receive alerts.")
    send_message("🤖 Bot started! Monitoring Lazada stock every 10s.")
    in_stock_prev = False
    while True:
        try:
            in_stock = check_stock()
            if in_stock and not in_stock_prev:
                send_message(f"🚨 STOCK ALERT!\nItem is now available!\n{PRODUCT_URL}")
                in_stock_prev = True
            elif not in_stock:
                in_stock_prev = False
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
