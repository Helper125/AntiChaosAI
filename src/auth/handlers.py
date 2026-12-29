from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy import select

from ..database.database import async_session
from .models import User_tg

router = Router()

@router.message(Command("reg"))
async def register(message: Message):
    user_id = message.from_user.id
    user_first_name = message.from_user.first_name
    user_username = message.from_user.username
    user_language = message.from_user.language_code

    async with async_session() as session:
        try:
            user = User_tg(tg_id=user_id, first_name=user_first_name, username=user_username, language=user_language)

            session.add(user)
            await session.commit()

            await message.answer("Ви успішно зареєструвалися!")
        except:
            await message.answer("Виникла помилка. Будь ласка зверніться до адміністрації")


@router.message(Command("profil"))
async def profil(message: Message):
    async with async_session() as session:
        user = await session.scalar(select(User_tg).where(User_tg.tg_id == message.from_user.id))

        if not user:
            return await message.answer("Ви не зареєстровані! Будь ласка зареєструйтеся через команду /reg")

        if user.first_name is None:
            first_name = user.username
        else:
            first_name = user.first_name

        if user.banned:
            return await message.answer(f"Привіт, {first_name}! Нажаль ви заблоковані\nВаша мова: {user.language}\nВи знами з: {user.created_at}")
        else:
            return await message.answer(f"Привіт, {first_name}!\nВаша мова: {user.language}\nВи знами з: {user.created_at}")