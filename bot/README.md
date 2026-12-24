# Telegram воронка боти

## Файллар

- `main.py` — бот коди (long polling, Gemini билан жавоб).
- `Dockerfile` — доимий серверда ишлатиш учун.

## Ишга тушириш (локал)

```bash
export TELEGRAM_BOT_TOKEN='@BotFather берган токен'
export GEMINI_API_KEY='ихтиёрий'
python3 bot/main.py
```

## Docker билан (доимий сервер)

```bash
docker build -t voronka-bot ./bot
docker run -d --restart unless-stopped \
  -e TELEGRAM_BOT_TOKEN='...' \
  -e GEMINI_API_KEY='...' \
  --name voronka-bot voronka-bot
```

`--restart unless-stopped` бот қулаганда ёки сервер қайта ишга тушганда автоматик қайта ишга туширади.

## Қоидалар

- Токенни кодга ёки git'га ёзманг.
- Бот токени ошкор бўлса, @BotFather'да `/revoke` қилинг.
- Буйруқлар: `/start`, `/lesson1`, `/lesson2`. Бошқа матн Gemini'га юборилади.
