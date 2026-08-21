from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

backgrounds_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Black",
                callback_data="background_black"
            )
        ],
        [
            InlineKeyboardButton(
                text="Gunmetal",
                callback_data="background_gunmetal"
            )
        ],
        [
            InlineKeyboardButton(
                text="Ivory White",
                callback_data="background_ivory_white"
            )
        ]
    ]
)