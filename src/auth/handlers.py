from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from sqlalchemy import select, exists

from .state import Register, Login
from ..database.database import async_session
from .models import User
from .hashing import hash_password, dehash_password

router = Router()

async def stop_register(message, state):
    if message.text == "/stop":
        await state.clear()
        await message.delete()
        return await message.answer("Ваша реєстрація зупинена")

@router.message(Command("register"))
async def register(message: Message, state: FSMContext):
    await stop_register(message, state)
    async with async_session() as session:
        check = await session.scalar(select(User).where(User.user_tg_id == message.from_user.id, User.login == True))

        if check:
            return await message.answer("Ви вже зареєстровані. Якщо хочете зареєструвати з іншого аккаута то будь ласка напишіть /logout")

        check_username = await session.scalar(select(User).where(User.username == message.from_user.username)) #зробити перевірку username

        if check_username:
            await state.set_state(Register.username)

            await message.answer("Вибачте, але ім'я зайняте. Напишіть будь ласка інше")
        else:
            await state.update_data(username=message.from_user.username)

            await state.set_state(Register.password1)

            await message.answer("Введіть будь ласка пароль")


@router.message(Register.username)
async def register_username(message: Message, state: FSMContext):
    await stop_register(message, state)

    await state.update_data(username=message.text)

    await state.set_state(Register.password1)

    await message.answer("Введіть будь ласка пароль")


@router.message(Register.password1)
async def register_password(message: Message, state: FSMContext):
    await stop_register(message, state)

    password = message.text

    await message.delete()
    await state.update_data(password=password)

    await state.set_state(Register.password2)

    await message.answer("Введіть пароль ще раз")


@router.message(Register.password2)
async def register_password2(message: Message, state: FSMContext):
    await stop_register(message, state)

    password2 = message.text

    await message.delete()

    data = await state.get_data()
    if password2 != data["password"]:
        await message.answer("Ваш пароль не сходиться")
        return await register(message, state)

    password_hash = await hash_password(data["password"])

    async with async_session() as session:
        user = User(user_tg_id=message.from_user.id, username=data["username"], password=password_hash, login=True)
        session.add(user)
        await session.commit()
        data.clear()
        return await message.answer("Ви успішно зареєстровані! Якщо хочете подивитися свій профіль, то введіть команду /profil")


@router.message(Command("profil") or Command("profil", prefix="!"))
async def profil(message: Message):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.user_tg_id == message.from_user.id, User.login == True))
        if not user:
            await message.answer("Ви не ввійшли в аккаунт. Якщо треба ввійти в аккаунт, напишіть команду /login. Якщо у Вас, ще немає аккаунта, то зареєструйтеся /register")
    await message.answer(f"Привіт, {user.username}.\nВи знами з {user.created_at}\nBanned: {user.banned}")