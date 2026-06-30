import os
import telebot

TOKEN = os.environ.get("TOKEN")

TOKEN = 8723667539:AAGBC5xZzC4H8w9XT8Pt246GHHyZJHtMrgA


@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot is running ✅")

bot.infinity_polling()
