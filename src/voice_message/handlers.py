from aiogram import Bot, Router, F
from aiogram.filters import Command
from aiogram.types import Message, Voice
from sqlalchemy import select
import io

from ..database.database import async_session

from .voice_in_text import speech_to_text

router = Router()


@router.message(F.voice)
async def voice_handlers(message: Message, bot: Bot):

    size_voice = message.voice.file_size / (1024 ** 2)

    if size_voice <= 10:

        voice_io = io.BytesIO()
        await bot.download(message.voice, destination=voice_io)

        text = await speech_to_text(voice_io.getvalue())

        voice_io.close()

        return await message.answer(f"Ви сказали:\n\n{text}")
    
    else:
        return await message.answer(f"Вибачте, але Ви перевисили лімін розміру голосового. Якщо Ви хочете змільшити ліміт, ви можете купити преміум підписку")