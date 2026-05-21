from aiogram.utils.keyboard import InlineKeyboardBuilder


def quote_keyboard():

    builder = InlineKeyboardBuilder()

    builder.button(
        text="🔄 Новая",
        callback_data="new_quote"
    )

    builder.button(
        text="⭐ В избранное",
        callback_data="favorite"
    )

    builder.adjust(2)

    return builder.as_markup()