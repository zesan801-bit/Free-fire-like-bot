
import telebot

TOKEN = "9200165989:AAFApx-X4DsINWnPwDfZofI-JR-yNPXbwsg"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "👋 Welcome!\nYour Telegram Bot is Running Successfully."
    )

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(
        message,
        "🤖 Bot Help\n\n/start - Start Bot\n/help - Help"
    )

bot.infinity_polling()
