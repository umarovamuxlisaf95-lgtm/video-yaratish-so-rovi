"""Telegram воронка боти (прототип).

Ишга тушириш:
    export TELEGRAM_BOT_TOKEN=...   # @BotFather берган токен
    export GEMINI_API_KEY=...       # ихтиёрий: саволларга AI жавоб учун
    python3 bot/main.py

Токенни кодга ёзманг. Токен фақат муҳит ўзгарувчисидан ўқилади.
"""

import json
import os
import time
import urllib.parse
import urllib.request

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
GEMINI_KEY = os.environ.get("GEMINI_API_KEY", "")
API = f"https://api.telegram.org/bot{TOKEN}"
GEMINI_MODEL = "gemini-3.5-flash-lite"
TELEGRAM_MAX_LEN = 4096

LESSONS = {
    1: "Дарс 1: Ишонч қандай қурилади. Савол беринг, жавобини тингланг.",
    2: "Дарс 2: Мулоқот техникаси. 'Ҳа' деб айтиш эмас, савол бериш.",
}

WELCOME = (
    "Хуш келибсиз! Бу бот бепул дарслар беради.\n\n"
    "/lesson1 — Дарс 1\n"
    "/lesson2 — Дарс 2\n"
    "Ёки саволингизни ёзинг."
)


def call(method, params=None):
    data = urllib.parse.urlencode(params or {}).encode()
    with urllib.request.urlopen(f"{API}/{method}", data=data, timeout=60) as r:
        return json.loads(r.read().decode())


def ask_gemini(text):
    """Gemini API орқали жавоб. Калит бўлмаса, оддий жавоб қайтарилади."""
    if not GEMINI_KEY:
        return "Саволингиз қабул қилинди. AI жавоб ҳали уланмаган."
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{GEMINI_MODEL}:generateContent"
    )
    body = json.dumps({
        "contents": [{"parts": [{"text": (
            "Сен сетевой бизнес бўйича ёрдамчисан. Даромад кафолатини "
            "бермайсан. Қисқа, аниқ, ўзбек тилида жавоб бер.\n\nСавол: " + text
        )}]}]
    }).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_KEY,
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.loads(r.read().decode())
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as exc:
        # Хатони логга ёзамиз (калитсиз), акс ҳолда сабабини билиб бўлмайди.
        print("gemini хато:", exc, flush=True)
        return "Ҳозир жавоб бера олмайман. Кейинроқ уриниб кўринг."


def handle(message):
    chat_id = message["chat"]["id"]
    text = (message.get("text") or "").strip()
    if text.startswith("/start"):
        reply = WELCOME
    elif text.startswith("/lesson1"):
        reply = LESSONS[1]
    elif text.startswith("/lesson2"):
        reply = LESSONS[2]
    elif text:
        reply = ask_gemini(text)
    else:
        return
    if len(reply) > TELEGRAM_MAX_LEN:
        reply = reply[:TELEGRAM_MAX_LEN - 1] + "…"
    call("sendMessage", {"chat_id": chat_id, "text": reply})


def main():
    if not TOKEN:
        raise SystemExit("TELEGRAM_BOT_TOKEN ўрнатилмаган.")
    offset = 0
    while True:
        try:
            resp = call("getUpdates", {"offset": offset, "timeout": 50})
            for upd in resp.get("result", []):
                offset = upd["update_id"] + 1
                if "message" in upd:
                    try:
                        handle(upd["message"])
                    except Exception as exc:  # битта хабар хатоси бошқаларни тўхтатмасин
                        print("хабар хатоси:", exc)
        except Exception as exc:  # тармоқ хатоси бўлса, давом этамиз
            print("хато:", exc)
            time.sleep(5)


if __name__ == "__main__":
    main()
