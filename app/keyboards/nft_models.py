from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

modelsmenu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Plush Pepe",
                callback_data="model_plush_pepe"
            )
        ],
        [
            InlineKeyboardButton(
                text="Snoop Dogg",
                callback_data="model_snoop_dogg"
            
            )
        ],
        [
            InlineKeyboardButton(
                text="Durov Cap",
                callback_data="model_durov_cap"
            )
        ],
        [
            InlineKeyboardButton(
                text="Mood Pack",
                callback_data="model_mood_pack"
            )
        ]
    ]

)