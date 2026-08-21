from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

help_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅️ Назад",
                callback_data="back_to_menu"
            )
        ]
    ]
)