from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router()

@router.message(CommandStart())
async def Start(message: Message):
    user = message.from_user
    await message.answer(f"Привіт, {user.username}! Я AntiChaos bot.")