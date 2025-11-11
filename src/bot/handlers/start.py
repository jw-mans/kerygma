from aiogram import types
from aiogram.filters import Command
from ..bot import dp

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! 👋 Я помогу тебе создать сайт-визитку.\n"
        "Нажми /create, чтобы начать отвечать на вопросы."
    )
