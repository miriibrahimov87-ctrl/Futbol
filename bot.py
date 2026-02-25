import logging
from telegram import Update, WebAppInfo, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

# Botunun tokenini bura daxil et
TOKEN = "7960066704:AAGEn6axmo_sD_xmzA5ZzgDrMcEpMajUPTo"

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Sənin GitHub Pages linkin
    website_url = "https://miriibrahimov87-ctrl.github.io/Futbol/"
    
    keyboard = [
        [InlineKeyboardButton("Futbol Dünyasını Aç ⚽️", web_app=WebAppInfo(url=website_url))]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "Xoş gəldiniz! Canlı nəticələr üçün aşağıdakı düyməyə basın:",
        reply_markup=reply_markup
    )

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.run_polling()
