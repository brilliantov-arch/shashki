"""
Бот для запуска игры «Шашки» как Telegram Mini App.

Запуск:
    pip install "python-telegram-bot>=21"
    export BOT_TOKEN="токен_от_BotFather"
    export WEBAPP_URL="https://ваш-хостинг/index.html"
    python bot.py

WEBAPP_URL обязан быть HTTPS-ссылкой на размещённый index.html
(GitHub Pages, Vercel, Netlify и т.п. — см. README.md).
"""

import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
    MenuButtonWebApp,
)
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s — %(name)s — %(levelname)s — %(message)s",
    level=logging.INFO,
)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
WEBAPP_URL = os.environ.get("WEBAPP_URL", "").strip()

if not BOT_TOKEN:
    raise SystemExit("Не задан BOT_TOKEN. Получите токен у @BotFather и задайте переменную окружения.")
if not WEBAPP_URL.startswith("https://"):
    raise SystemExit("WEBAPP_URL должен быть HTTPS-ссылкой на размещённый index.html.")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отправляет кнопку, открывающую игру внутри Telegram."""
    keyboard = InlineKeyboardMarkup(
        [[InlineKeyboardButton("♟️ Играть в шашки", web_app=WebAppInfo(url=WEBAPP_URL))]]
    )
    await update.message.reply_text(
        "Русские шашки против ИИ.\n"
        "Обязательное взятие, бой назад, летающая дамка — всё по правилам.\n\n"
        "Нажмите кнопку, чтобы начать партию 👇",
        reply_markup=keyboard,
    )


async def post_init(application: Application) -> None:
    """Ставит постоянную кнопку-меню рядом с полем ввода — открывает игру в один тап."""
    await application.bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="Шашки", web_app=WebAppInfo(url=WEBAPP_URL))
    )


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("play", start))
    logging.info("Бот запущен. WebApp: %s", WEBAPP_URL)
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
