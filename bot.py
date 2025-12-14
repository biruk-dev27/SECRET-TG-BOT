# bot.py
import os
import logging
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Get config from environment
BOT_TOKEN = os.environ["7785136840:AAHn3Ft4RqxXutG38nelgrHlDEz6eUvLNto"]
PORT = int(os.environ.get("PORT", 8000))  # Render uses PORT env var
WEBHOOK_URL = os.environ["WEBHOOK_URL"]   # e.g., https://your-app.onrender.com

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Replies without accessing or storing ANY sender info"""
    if update.message and update.message.text:
        await update.message.reply_text("your message successfully delivered")

def main():
    # Create bot application
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Add message handler (text only, no commands)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Start bot with webhook
    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path=BOT_TOKEN,
        webhook_url=f"{WEBHOOK_URL}/{BOT_TOKEN}"
    )

if __name__ == "__main__":
    main()