import telebot

TOKEN = "8552648798:AAGdtXfcRcMoVx7Wp21gs8iHmaqsM9AsB6E"

bot = telebot.TeleBot(TOKEN)

cars = {
    "chevroletonix": {
        "name": "Chevrolet Onix",
        "oil": "5016",
        "air": "2464",
        "cabin": "1374"
    },

    "exedlx": {
        "name": "Exed LX",
        "oil": "143",
        "air": "2197",
        "cabin": "1346"
    },

    "cs75+1.5и2.0": {
        "name": "CS75+ 1.5 и 2.0",
        "oil": "104",
        "air": "2520",
        "cabin": "1235"
    },

    "elantra1.5": {
        "name": "Elantra 1.5",
        "oil": "4109",
        "air": "2463",
        "cabin": "1369"
    },

    "jetourx70+": {
        "name": "Jetour X70+",
        "oil": "143",
        "air": "206",
        "cabin": "1182"
    },

    "jact6": {
        "name": "Jac T6",
        "oil": "4035",
        "air": "Нет данных",
        "cabin": "Нет данных"
    },

    "jacj7": {
        "name": "Jac J7",
        "oil": "104",
        "air": "552",
        "cabin": "1270"
    },

    "jetourx70": {
        "name": "Jetour X70",
        "oil": "143",
        "air": "2197",
        "cabin": "1182"
    },

    "jacs3": {
        "name": "Jac S3",
        "oil": "104",
        "air": "В бутике",
        "cabin": "1270"
    },

    "jacs5": {
        "name": "Jac S5",
        "oil": "143",
        "air": "2197",
        "cabin": "1342"
    },

    "kiaseltos1.5": {
        "name": "Kia Seltos 1.5",
        "oil": "4109",
        "air": "2291",
        "cabin": "1369"
    }
}


def normalize(text):
    return (
        text.lower()
        .replace(" ", "")
        .replace("-", "")
    )


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Отправь название машины.\n\nНапример:\nOnix\nJac J7\nKia Seltos 1.5"
    )


@bot.message_handler(func=lambda message: True)
def search_car(message):
    user_text = normalize(message.text)

    for key, data in cars.items():

        if user_text in key or key in user_text:

            text = (
                f"{data['name']}\n\n"
                f"Масляный фильтр: {data['oil']}\n"
                f"Воздушный фильтр: {data['air']}\n"
                f"Салонный фильтр: {data['cabin']}"
            )

            bot.send_message(message.chat.id, text)
            return

    bot.send_message(message.chat.id, "❌ Машина не найдена")

while True:
    try:
        print("Бот работает...")
        bot.infinity_polling(timeout=10, long_polling_timeout=5)

    except Exception as e:
        print(e)

print("Бот запущен...")
bot.infinity_polling()