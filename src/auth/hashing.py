from passlib.context import CryptContext

import os
from dotenv import load_dotenv

load_dotenv()

ALGORITHM = os.getenv("ALGORITHM")

pwd_context = CryptContext(schemes=[f"{ALGORITHM}"])

async def hash_password(password):
    hashing = pwd_context.hash(password)
    return hashing


async def dehash_password(password, hash_password):
    verify = pwd_context.verify(password, hash_password)
    return verify