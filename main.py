import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo


logging.basicConfig(level=logging.INFO)


API_TOKEN = "8416885740:AAEO_RKWYLtyBquZi-PdV_ziJVDlJithuZo"


bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    """
    /start komandasi bosilganda xush kelibsiz xabarini va tugmani yuboradi
    """
    user_name = message.from_user.first_name
    welcome_text = f"Assalomu aleykum {user_name}, botga xush kelibsiz!"

    
    web_app_url = "https://samir-combat.vercel.app/"

   
    kb = [
        [
            InlineKeyboardButton(
                text="🐹 Hamster Combat", 
                web_app=WebAppInfo(url=web_app_url)
            )
        ]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=kb)

    
    await message.reply(welcome_text, reply_markup=keyboard)

async def main():
    
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi")
