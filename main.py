import asyncio
from os import getenv
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher

from src.start import router as start_router
from src.auth.handlers import router as auth_router
from src.voice_message.handlers import router as voice_message_router
from src.database.database import engine, Base

load_dotenv()

TOKEN_BOT_TG = getenv("TOKEN_BOT_TG")
dp = Dispatcher()

dp.include_routers(start_router, auth_router, voice_message_router)

@dp.startup()
async def on_startup():
    print("Bot started")

async def db_create():
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all) #Виправити проблему з бд
    except Exception as e:
        print(f"Problem with database: {e}")

async def main():
    await db_create()
    bot = Bot(token=TOKEN_BOT_TG)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot finished")