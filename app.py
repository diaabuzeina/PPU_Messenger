# app.py
import requests
from flask import Flask, request

app = Flask(__name__)

# ===== إعداد التوكنات =====
PAGE_ACCESS_TOKEN = "EAAcjzqwz7t0BRQvIaxRiJGenrQswC11r4OK4P2EKaLD1PN3RoZCdjVz0bkQCT4BYn2Lz2FA9JaTtVtbsDiuEnmbJe9j312JwcZB11qHbZBUQ8GD0pc72QJRUqMFXVZCAKmb7TQ1UYyk0sIBxaZAUTJZBZBd4TwXiUGa5Xee5xqfsPqGyM6iKH1RdFIsmuKD3P9xBt6nZA4nA6AZDZD"
VERIFY_TOKEN = "12345"   # نفس القيمة اللي وضعتها في إعدادات Webhook

# ===== ردود ثابتة =====
RESPONSES = {
    "السلام": "وعليكم السلام ورحمة الله وبركاته 🌸",
    "مرحبا": "أهلاً وسهلاً بك 🤍",
    "أهلا": "مرحبا بك، نورتنا ✨",
    "الإلتحاق": "يبدأ بعد الإنتهاء من امتحان الثانوية العامة",
    "التسجيل": "يبدأ في شهر سبتمبر 🤍",
    "شكرا": "الشكر لله 🌹"
}

DEFAULT_RESPONSE = "مرحباً! استلمت رسالتك 🌸"


# ===== دالة إرسال الرسائل =====
def send_message(recipient_id, text):
    url = "https://graph.facebook.com/v16.0/me/messages"
    params = {"access_token": PAGE_ACCESS_TOKEN}
    data = {
        "recipient": {"id": recipient_id},
        "message": {"text": text}
    }
    response = requests.post(url, params=params, json=data)
    if response.status_code != 200:
        print("❌ Error sending message:", response.text)
    else:
        print("✅ Message sent successfully!")


# ===== Webhook للتحقق =====
@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        # تحقق من التوكين
        token_sent = request.args.get("hub.verify_token")
        return request.args.get("hub.challenge") if token_sent == VERIFY_TOKEN else "Invalid verification token"

    if request.method == "POST":
        data = request.get_json()
        if data.get("object") == "page":
            for entry in data.get("entry", []):
                for event in entry.get("messaging", []):
                    sender_id = event["sender"]["id"]
                    if "message" in event and "text" in event["message"]:
                        message_text = event["message"]["text"]
                        # اختر الرد المناسب
                        # جدا
                        response_text = RESPONSES.get(message_text, DEFAULT_RESPONSE)
                        send_message(sender_id, response_text)
        return "OK", 200


# ===== تشغيل السيرفر =====
if __name__ == "__main__":
    app.run(port=5000, debug=True)
