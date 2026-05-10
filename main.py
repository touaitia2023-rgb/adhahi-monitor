import requests
import time
from telegram import Bot

TOKEN = "8236881755:AAEzhCvnFLRp_P9OfRVSvGo3xKK_YQWuZmE"
CHAT_ID = "CHAT_ID_HERE"

bot = Bot(token=TOKEN)

url = "https://adhahi.dz"

last = False

while True:
    try:
        r = requests.get(url, timeout=10)

        if r.status_code == 200:
            current = True
        else:
            current = False

    except:
        current = False

    if current and not last:
        bot.send_message(
            chat_id=CHAT_ID,
            text="🚨 موقع adhahi.dz فتح الآن"
        )

    last = current

    time.sleep(20)
