# Telegram Bot for Spanish Fiesta
from telegram.ext import Updater, CommandHandler

def start(update, context):
    update.message.reply_text('¡Bienvenidos a Spanish Fiesta!')

if __name__ == "__main__":
    updater = Updater('YOUR_TELEGRAM_BOT_TOKEN')
    updater.dispatcher.add_handler(CommandHandler('start', start))
    updater.start_polling()
    updater.idle()