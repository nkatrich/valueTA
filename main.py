import telebot
from telebot import types
import requests
from src.files.config import CONFIG

tg = telebot.TeleBot(CONFIG)

@tg.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton('£ TO $')
    btn2 = types.KeyboardButton('$ TO £')
    markup.add(btn1, btn2)

    tg.reply_to(message, 'Welcome! You are in our app, where you can convert current currency.', reply_markup=markup)

@tg.message_handler(content_types=['text'])
def handle_text(message):
    if message.text == '£ TO $':
        res = call_API('Dol')
        tg.send_message(message.chat.id, f'{res}')
    elif message.text == '$ TO £':
        res = call_API('Gbp')
        tg.send_message(message.chat.id, f'{res}')

def call_API(val):
    url = 'https://www.cbr-xml-daily.ru/daily_json.js'
    res = requests.get(url)
    data = res.json()
    preced = []
    if val == 'Gbp': 
        preced.append(f'{data['Valute']['USD']['Value']}$ TO ')
        preced.append(f'{data['Valute']['GBP']['Value']}£')
    else:
        preced.append(f'{data['Valute']['GBP']['Value']}£ TO ')
        preced.append(f'{data['Valute']['USD']['Value']}$')
    return ''.join(preced)

tg.polling()

# https://www.cbr-xml-daily.ru/index.html
