from datetime import datetime

import gspread
from google.oauth2.service_account import Credentials
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
SHEET_NAME = os.getenv("SHEET_NAME", "Задача №2")
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]


def get_sheet():
    """Точно так же, как в test_sheets.py, но вызывается только при нужде."""
    creds = Credentials.from_service_account_file("service_account.json", scopes=SCOPES)
    gc = gspread.authorize(creds)
    return gc.open_by_key(GOOGLE_SHEET_ID).worksheet(SHEET_NAME)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Отправь мне свой email, я запишу его в таблицу."
    )


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").strip()

    if "@" in text and "." in text:
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        try:
            sheet = get_sheet()
            sheet.append_row([text, now])
            await update.message.reply_text(
                f"Записал в таблицу:\nEmail: {text}\nДата: {now}"
            )
        except Exception as e:
            await update.message.reply_text(
                "Не удалось записать в таблицу.\n"
                f"Техническая ошибка: {type(e).__name__}: {e}"
            )
    else:
        await update.message.reply_text(
            "Похоже, это не email. Отправь, пожалуйста, корректный адрес."
        )


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    app.run_polling()


if __name__ == "__main__":
    main()