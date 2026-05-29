from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8717322394:AAH-IbFr-uYEImPlLkfzb6w3gagJKH7ZUK4"

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("MESSAGE RECEIVED:", update.message.text)
    await update.message.reply_text("دریافت شد ✅")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT, echo))

print("BOT RUNNING...")

app.run_polling()