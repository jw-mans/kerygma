from aiogram import (
    Bot, Dispatcher,
    types, F,
)
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage


import json
import asyncio
import os
from pathlib import Path

from ..config.settings import settings

bot = Bot(token=settings.get_telegram_bot_token())
dp = Dispatcher(storage=MemoryStorage())

QUESTIONS = [
    'Как вас зовут?',
    'Чем вы занимаетесь?',
    'Есть ли у вас слоган или короткое описание деятельности?',
    'Какую основную цель вы хотите достичь с помощью сайта-визитки?',
    'Какие контактные данные вы хотите указать? (телефон, email, соцсети, linkedin и т.д.)',
    'Есть ли предпочтение по способу связи с вами?',
    'Какие цвета предпочитаете для дизайна сайта?',
    'Какие шрифты или стиль текста нравятся?',
    'Есть ли примеры сайтов, которые Вам нравятся?',
    'Есть ли конкретные тексты для размещения?',
    'Есть ли ограничения или что категорически не хотите видеть на сайте?',
    'Еще какие-нибудь пожелания или особенности, которые нужно учесть?',
]

class Form(StatesGroup):
    ASKING = State()

@dp.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext):
    await message.answer(
        "Привет! Я бот, который поможет тебе создать одностраничный сайт-визитку. "
        "Ответь на несколько вопросов, и я сгенерирую для тебя HTML, CSS и JS код."
    )

@dp.message(Form.ASKING)
async def process_answer(message: types.Message, state: FSMContext):
    data = await state.get_data()
    current_index = data.get("current_question", 0)
    responses = data.get("responses", [])

    responses.append({
        "role": "user",
        "question": QUESTIONS[current_index],
        "answer": message.text
    })

    current_index += 1

    if current_index < len(QUESTIONS):
        await state.update_data(current_question=current_index, responses=responses)
        await message.answer(f"Вопрос {current_index + 1}: {QUESTIONS[current_index]}")
    else:
        result_json = json.dumps(responses, ensure_ascii=False, indent=2)
        await message.answer(
            "Спасибо! Все ответы собраны."
        )
        await state.clear()