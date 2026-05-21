from aiogram import Router
from aiogram.types import Message

from database.db import get_profile, get_favorites

router = Router()


@router.message()
async def profile_handler(message: Message):

    if message.text == "👤 Профиль":

        profile = await get_profile(message.from_user.id)

        text = f"""
👤 Ваш профиль

🆔 ID: {message.from_user.id}

💬 Сгенерировано цитат: {profile['generated']}
⭐ Избранных: {profile['favorites']}
"""

        await message.answer(text)

    elif message.text == "⭐ Избранное":

        favorites = await get_favorites(message.from_user.id)

        if not favorites:
            await message.answer("У вас нет избранных цитат")
            return

        text = "⭐ Избранные цитаты:\n\n"

        for i, quote in enumerate(favorites, start=1):
            text += f"{i}. {quote[0]}\n\n"

        await message.answer(text)