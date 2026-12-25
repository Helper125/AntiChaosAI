from aiogram.fsm.state import State, StatesGroup

class Register(StatesGroup):
    username = State()
    password1 = State()
    password2 = State()

class Login(StatesGroup):
    username_or_email = State()
    password = State()