import telebot
from telebot import types
import requests
from src.files.config import CONFIG

tg = telebot.TeleBot(CONFIG)

@tg.message_handler(commands=['start'])
def start(message):
    tg.reply_to(message, 'Welcome! You are in our app, where you can convert current currency.')
    # Создаем объект клавиатуры
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    
    # Создаем кнопки
    btn1 = types.KeyboardButton('₽ TO $')
    btn2 = types.KeyboardButton('$ TO ₽')
    
    # Добавляем кнопки в разметку
    markup.add(btn1, btn2)

@tg.message_handler(content_types=['text'])
def handle_text(message):
    if message.text == '₽ TO $':
        call_API()
    elif message.text == '$ TO ₽':
        call_API()
    # И так далее для каждой кнопки...

@tg.message_handler(commands=['show'])
def show(msg):
    res = call_API()
    tg.reply_to(msg, res)

def call_API():
    url = 'https://www.cbr-xml-daily.ru/daily_json.js'
    res = requests.get(url)
    data = res.json()
    return data['Valute']['USD']['Value']

tg.polling()

# https://www.cbr-xml-daily.ru/index.html
