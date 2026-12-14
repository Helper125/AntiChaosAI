from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, BigInteger
from ..database.database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_tg_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    username_tg: Mapped[str] = mapped_column(String(100), unique=True, nullable=True)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=True, default=None)
    password: Mapped[str] = mapped_column(String(30), nullable=False, hash=True)