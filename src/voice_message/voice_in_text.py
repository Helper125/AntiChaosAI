from groq import AsyncGroq

from os import getenv
from dotenv import load_dotenv

load_dotenv()

API_KEY = getenv("API_KEY_VOICE")

client = AsyncGroq(api_key=API_KEY)

async def speech_to_text(file_voice):
    result = await client.audio.transcriptions.create(file=("voice.ogg", file_voice, "audio/ogg"), model="whisper-large-v3", response_format="text")

    return result