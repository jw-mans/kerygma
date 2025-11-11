from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from ..config.settings import settings

bot = Bot(token=settings.get_telegram_bot_token())
dp = Dispatcher(storage=MemoryStorage())

