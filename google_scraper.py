import googlemaps
import pandas as pd
import json
import requests


API_KEY = 'AIzaSyAmhNZI2CXXQJ56qsWe3N50SfYCF_t4PEU'
PLACE_ID = 'ChIJN1t_tDeuEmsRUsoyG83frY4'  

TELEGRAM_TOKEN = '8185107538:AAHSLG65-YwuMGrDbHOufnBygLZM7gg6kcw'
CHAT_ID = '838540245'


def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    try:
        requests.post(url, data={"chat_id": CHAT_ID, "text": message})
    except Exception as e:
        print(f"[!] Ошибка при отправке уведомления: {e}")


try:
    gmaps = googlemaps.Client(key=API_KEY)
    details = gmaps.place(place_id=PLACE_ID)

    reviews = details.get("result", {}).get("reviews", [])

    filtered_reviews = [
        {
            "author": r["author_name"],
            "rating": r["rating"],
            "time": r["relative_time_description"],
            "text": r["text"].replace('\n', ' ').replace('\r', ' ')
        }
        for r in reviews if len(r.get("text", "")) > 30
    ]

    
    with open("google_reviews.json", "w", encoding="utf-8") as f:
        json.dump(filtered_reviews, f, ensure_ascii=False, indent=2)

    
    df = pd.DataFrame(filtered_reviews)
    df.to_csv("google_reviews.csv", index=False, encoding="utf-8-sig")

    print("[+] Отзывы успешно сохранены.")
except Exception as e:
    error_msg = f"[ERROR] Ошибка в парсинге Google Maps: {e}"
    print(error_msg)
    send_telegram_message(error_msg)
    raise