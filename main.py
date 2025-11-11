import asyncio
from .src.bot.bot import bot, dp
from .src.bot.handlers import start, form

async def main():
    print("Bot is polling . . .")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
