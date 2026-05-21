from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards.reply import main_kb
from database.db import add_user

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):

    await add_user(message.from_user.id)

    await message.answer(
        "Добро пожаловать ✨",
        reply_markup=main_kb
    )