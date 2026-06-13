# Импортирование необходимых библиотек 
import asyncio
from telebot.async_telebot import AsyncTeleBot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from apscheduler.schedulers.asyncio import AsyncIOScheduler

# Токен
TOKEN = "8291921834:AAFESDx0TaxIvmwW13D8P2ALWwB0q7IcXHQ"
bot = AsyncTeleBot(TOKEN)

# Переменная для хранения данных
users = set()

# Обработчик "начало / старт" + создание клавиатуры
@bot.message_handler(commands=['start'])
async def start(message):

    users.add(message.chat.id)

    keyboard = InlineKeyboardMarkup()
    keyboard.add(InlineKeyboardButton("Турция", callback_data = "turkey"))
    keyboard.add(InlineKeyboardButton("Италия", callback_data = "italy"))
    keyboard.add(InlineKeyboardButton("Грузия", callback_data = "georgia"))
    keyboard.add(InlineKeyboardButton("О компании", callback_data = "about"))

    await bot.send_message(message.chat.id, "Добро пожаловать в турагентство!", reply_markup = keyboard)

# Когда пользователь выберает раздел - уточняется информация
@bot.callback_query_handler(func=lambda call: True)
async def callback(call):

    await bot.answer_callback_query(call.id)

    # Если пользователь выберет "Турция"
    if call.data == "turkey":
        await bot.send_message(call.message.chat.id, "Турция \n \n 7 дней \n Отель 5 звезд \n \n Цена: 70 000 ₽")
    
    # Если пользователь выберет "Италия"
    elif call.data == "italy":
        await bot.send_message(call.message.chat.id, "Италия \n \n 5 дней \n Эксурсионный тур \n \n Цена: 95 000 ₽")

    # Если пользователь выберет "Грузия"
    elif call.data == "georgia":
        await bot.send_message(call.message.chat.id, "Грузия \n \n 6 дней \n Горы и экскурсии \n \n Цена: 55 000 ₽")

    # Если пользователь выберет "О компании"
    elif call.data == "about":
        await bot.send_message(call.message.chat.id, "Мы помогаем подобрать лучшие туры для отдыха. 10 лет на рынке. Много отзывов.")

# Особое преложение
async def special_offer():
    for user in users:
        try:
            await bot.send_message(user, "Горящий тур в Турцию со скидкой 15%!")
        except:
            pass


async def main():

    scheduler = AsyncIOScheduler()

    scheduler.add_job(
        special_offer,
        "interval",
        minutes=1
    )

    scheduler.start()

    print("Бот запущен")

    await bot.infinity_polling()


if __name__ == "__main__":
    asyncio.run(main())

bot.polling()