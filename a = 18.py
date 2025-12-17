# Простой шаблон Telegram-бота с кнопками (Python + aiogram)
# Ты сможешь легко менять кнопки и их логику под себя

# Установка зависимостей:
# pip install aiogram

import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

API_TOKEN = "8401100663:AAFCVUkN33R2H76aX7jVMpqNAFUeBV8vVT4"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# ---------- КНОПКИ ----------

def main_keyboard():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Я выебу тебя в ММА", callback_data="btn_1")],
        [InlineKeyboardButton(text="Аня кто?", callback_data="btn_2")],
        [InlineKeyboardButton(text="Пощечину хочешь?", callback_data="help")]
    ])
    return keyboard

# ---------- КОМАНДЫ ----------

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! Это шаблон бота с кнопками 👇",
        reply_markup=main_keyboard()
    )

# ---------- ОБРАБОТКА КНОПОК ----------

@dp.callback_query(lambda c: c.data == "btn_1")
async def button_1(callback: types.CallbackQuery):
    await callback.message.answer("Нихуя")
    await callback.answer()


@dp.callback_query(lambda c: c.data == "btn_2")
async def button_2(callback: types.CallbackQuery):
    await callback.message.answer("Лепешка")
    await callback.answer()


@dp.callback_query(lambda c: c.data == "help")
async def help_button(callback: types.CallbackQuery):
    await callback.message.answer("Я знаю")
    await callback.answer()

# ---------- ЗАПУСК БОТА ----------

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
