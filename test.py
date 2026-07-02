import requests

TOKEN = "8596820272:AAHXOPrn0L1FErWF3SnQGOpaLQRl_X521qg"  # твой токен
url = f"https://api.telegram.org/bot{TOKEN}/getMe"

r = requests.get(url, timeout=20)
print(r.status_code)
print(r.text)