import telebot
import os

# Токен бота из переменных окружения
BOT_TOKEN = os.getenv('BOT_TOKEN')

bot = telebot.TeleBot(BOT_TOKEN)
def send(message,text):
    bot.send_message(message.chat.id,f"@{message.from_user.username} {text}", reply_to_message_id=message.id)


@bot.message_handler(func=lambda message: True)
def get_text_messages(message):
    if 'что умеет бот'in message.text.lower():
        send(message," ты можешь спросить бота:\nгде предохранители? \nкакое масло залить в акпп?\nгде скачать книгу?")
    elif 'где пред' in message.text.lower() :
        send(message,"преды смотреть тут https://avtoblokrele.ru/toyota/predohraniteli-i-rele-toyota-estima.html")
    elif 'акпп' in message.text.lower() and 'масло' in message.text.lower():
        send(message,"Toyota ATF T-IV")
    elif 'книга' in message.text.lower():
        send(message,"https://t.me/estima_ru/53")

        

if __name__ == '__main__':
    print('Бот запущен!')
    bot.infinity_polling()

