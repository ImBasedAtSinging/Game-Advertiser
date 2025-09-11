import asyncio
from aiogram import Bot, Dispatcher
from config import API_TOKEN
from database.db import init_db
from start import *
from recommend import *

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Подключаем роутеры
dp.include_router(start.router)
dp.include_router(recommend.router)

async def main():
    await init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
