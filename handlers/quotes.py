import random
import asyncio
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from data.quotes import quotes
from keyboards.inline import quote_keyboard

from database.db import (
    increment_quotes,
    add_favorite
)

router = Router()

users_cooldown = set()

def generate_quote():

    category = random.choice(list(quotes.keys()))

    quote = random.choice(quotes[category])

    return quote, category


@router.message(F.text == "🎲 Сгенерировать")
async def send_quote(message: Message):

    quote, category = generate_quote()

    await increment_quotes(message.from_user.id)

    text = f"""
💬 Цитата

{quote}

📂 Категория: {category}
"""

    await message.answer(
        text,
        reply_markup=quote_keyboard()
    )


@router.callback_query(F.data == "new_quote")
async def new_quote(callback: CallbackQuery):

    user_id = callback.from_user.id

    if user_id in users_cooldown:
        await callback.answer(
            "Не так быстро 😅",
            show_alert=False
        )
        return

    users_cooldown.add(user_id)

    await callback.answer()

    try:

        old_text = callback.message.text

        while True:

            quote, category = generate_quote()

            text = f"""
💬 Цитата

{quote}

📂 Категория: {category}
"""

            if text != old_text:
                break

        await increment_quotes(user_id)

        await callback.message.edit_text(
            text,
            reply_markup=quote_keyboard()
        )

    finally:

        await asyncio.sleep(1)

        users_cooldown.remove(user_id)


@router.callback_query(F.data == "favorite")
async def add_to_favorites(callback: CallbackQuery):

    text = callback.message.text

    success = await add_favorite(
        callback.from_user.id,
        text
    )

    if success:
        await callback.answer(
            "⭐ Добавлено в избранное"
        )
    else:
        await callback.answer(
            "✅ Уже в избранном"
        )

