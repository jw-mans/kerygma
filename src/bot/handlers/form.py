from aiogram import types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from ..bot import dp
from ...core.llm.pipeline import Pipeline

QUESTIONS = [
    "Как вас зовут?",
    "Чем вы занимаетесь?",
    "Есть ли у вас слоган или короткое описание деятельности?",
    "Какую цель вы хотите достичь с помощью сайта-визитки?",
    "Какие контактные данные хотите указать?",
    "Есть ли предпочтение по способу связи?",
    "Какие цвета предпочитаете для дизайна?",
    "Какие шрифты или стиль текста нравятся?",
    "Есть ли примеры сайтов, которые вам нравятся?",
    "Есть ли конкретные тексты для размещения?",
    "Есть ли ограничения или что не хотите видеть на сайте?",
    "Еще какие-нибудь пожелания?",
]

class Form(StatesGroup):
    ASKING = State()

pipeline = Pipeline()

@dp.message(Command("create"))
async def start_form(message: types.Message, state: FSMContext):
    await state.set_state(Form.ASKING)
    await state.update_data(current_question=0, responses=[])
    await message.answer(f"Вопрос 1: {QUESTIONS[0]}")

@dp.message(Form.ASKING)
async def process_answer(message: types.Message, state: FSMContext):
    data = await state.get_data()
    current_index = data.get("current_question", 0)
    responses = data.get("responses", [])

    responses.append({
        "role": "user",
        "question": QUESTIONS[current_index],
        "answer": message.text,
    })

    current_index += 1

    if current_index < len(QUESTIONS):
        await state.update_data(current_question=current_index, responses=responses)
        await message.answer(f"Вопрос {current_index + 1}: {QUESTIONS[current_index]}")
    else:
        await message.answer("Спасибо! Генерирую сайт... 🧠")

        try:
            html_code = await pipeline.ask(responses)
            await message.answer("✅ Вот сгенерированный сайт:")
            await message.answer(f"```\n{html_code[:4000]}\n```", parse_mode="Markdown")

            with open("site.html", "w", encoding="utf-8") as f:
                f.write(html_code)

            await message.answer_document(types.FSInputFile("site.html"))
        except Exception as e:
            await message.answer(f"❌ Ошибка при генерации")
            print(f"{e.__traceback__()}")

        await state.clear()
