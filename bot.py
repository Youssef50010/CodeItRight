import os
import telebot

TOKEN = os.environ["BOT_TOKEN"]
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "أهلا بيك في برمجها صح 💻\n\nابعتلي لينك جيت هاب وانا هنشرهولك\nاكتب /help عشان تشوف الاوامر")

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message, "الاوامر:\n/start - البداية\n/help - المساعدة")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, "وصلتني رسالتك: " + message.text)

print("البوت اشتغل...")
bot.infinity_polling()