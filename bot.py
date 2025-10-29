import telebot
from tkbot import token
from telebot import types

bot = telebot.TeleBot(token)



# Начало работы
@bot.message_handler(commands=['start'])
def welcome(message):
    markup = types.InlineKeyboardMarkup()

    btn1 = types.InlineKeyboardButton(text='Начать ', callback_data='next_del')
    markup.add(btn1)
    bot.send_message(message.from_user.id,'Добро пожаловать в бота по аватаркам. ' \
    '' \
    'Для начала работы нажмите кнопку ниже ',reply_markup = markup)



#удаление сообщений после нажатия кнопки, следующее действие Найти  
@bot.callback_query_handler(func = lambda call: call.data == 'next_del')
def next_del(call):
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id )
        bot.delete_message(call.message.chat.id, call.message.message_id - 1)
        
    except ValueError:
        print('Ошибка')
    next_info.next_button(call)


# Кнопка на клавиатуре и выбор следующего действия
class next_info:
    def next_button(call):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn_one = types.KeyboardButton(text = 'Найти')
        markup.add(btn_one)
        bot.send_message(call.message.chat.id, 'Для продолжения выберите следущее действие:', reply_markup=markup)



# Действие: "найти" и так же удаление сообщений
@bot.message_handler(func = lambda message: message.text == 'Найти')
def dlt_btn(message):
    
    
    markup =  types.InlineKeyboardMarkup()
    btn_choose1 = types.InlineKeyboardButton(text = 'Аватарки', callback_data = 'next_choose1' )
    markup.add(btn_choose1)
    bot.send_message(message.chat.id, text = 'Найти: ',reply_markup= markup)
    try:
        bot.delete_message(message.chat.id, message.message_id)
        bot.delete_message(message.chat.id, message.message_id - 1)

    except ValueError as e:
        print(f'Ошибка: {e}')
    

#Выбор жанра 
@bot.callback_query_handler(func = lambda x: x.data == 'next_choose1')
def next_choose1(x):
    try:
        bot.delete_message(x.message.chat.id, x.message.message_id )
    except ValueError as e:
        print(f'Ошибка в {e}')

    markup = types.InlineKeyboardMarkup()
    button_nxt = types.InlineKeyboardButton(text = 'Аниме', callback_data = 'anime_arts') #<- здесь следующая функция ) #random avatar on import request
    markup.add(button_nxt)
    bot.send_message(x.message.chat.id, text = 'Выберите жанр',reply_markup=markup)


@bot.callback_query_handler(func = lambda y: y.data == 'anime_arts')
def anime_arts(y):
    try:
        bot.delete_message(y.message.chat.id, y.message.message_id )
    except ValueError as e:
        print(f'Ошибка в {e}')
    
    bot.send_photo(y.message.chat.id, photo = open('phot_1.jpg', 'rb'))
    bot.send_photo(y.message.chat.id, photo = open('phot_2.jpg', 'rb'))



bot.polling(none_stop=True, interval=0) 




