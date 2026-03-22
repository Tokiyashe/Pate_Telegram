import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton

# ВСТАВЬТЕ СЮДА ВАШ ТОКЕН ОТ @BotFather
TOKEN = "8764817582:AAH7iCp5ZcqoHk3akWrl7ykt4mPKksz6DIw"
# ВСТАВЬТЕ СЮДА ССЫЛКУ НА ВАШ САЙТ (например, от Surge или Netlify)
WEB_APP_URL = "https://your-app-name.surge.sh"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_command(message: types.Message):
    # Создаем кнопку, которая открывает Web App
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Открыть график кормления 🐾", 
                web_app=WebAppInfo(url=WEB_APP_URL)
            )
        ]
    ])
    
    await message.answer(
        f"Привет, {message.from_user.first_name}! \n\n"
        "Я помогу тебе следить за рационом твоего питомца. "
        "Нажми на кнопку ниже, чтобы открыть интерактивное меню.",
        reply_markup=markup
    )

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")