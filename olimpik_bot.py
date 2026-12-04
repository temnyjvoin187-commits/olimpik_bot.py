import telebot
from telebot import types

import os
bot = telebot.TeleBot(os.environ.get("BOT_TOKEN"))
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading

my_text = "Вас приветствует Олимпик, мои реквизиты:\nАдрес: UQA4Lxr8CMPl7g2Wp-SSd-THPNJ23KAeNbkau3fU_u-fKbeo\nЗа отмену сделки - 10%"

@bot.message_handler(commands=["details"])
def send_details(message):
    bot.send_message(message.chat.id, my_text)

@bot.inline_handler(lambda query: True)
def query_text(inline_query):
# Создаем контент (короткая строка)
    content = types.InputTextMessageContent(message_text=my_text)

# Создаем карточку (короткие строки)
    res = types.InlineQueryResultArticle(
        id='1',
        title='Реквизиты',
        input_message_content=content
)

# Отправляем
    bot.answer_inline_query(inline_query.id, [res])
#--- Фейковый веб-сервер для Render ---
class WebServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
def run_web_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0', port), WebServer)
    server.serve_forever()
#Запускаем веб-сервер в отдельном потоке
threading.Thread(target=run_web_server, daemon=True).start()
#Запускаем самого бота
print("Бот запущен и работает!")
bot.infinity_polling()
