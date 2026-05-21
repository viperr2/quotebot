from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🎲 Сгенерировать")
        ],
        [
            KeyboardButton(text="👤 Профиль"),
            KeyboardButton(text="⭐ Избранное")
        ]
    ],

    resize_keyboard=True
)