from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = "8216669736:AAH0E7yt7HAijWCBidkz77x4SVzof45V81w"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["🔎 Enter Number"], ["ℹ️ Help"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "👋 Bot start ho gaya hai\nButton dabao 👇",
        reply_markup=reply_markup
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🔎 Enter Number":
        await update.message.reply_text("📱 Apna number bhejo")
    elif text == "ℹ️ Help":
        await update.message.reply_text("Ye demo Telegram bot hai")
    else:
        await update.message.reply_text(f"Tumne likha: {text}")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()