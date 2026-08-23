from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="ℹ️ About",
                callback_data="about"
            )
        ],
        [
            InlineKeyboardButton(
                text="🌐 REAL рынок",
                callback_data="real_market"
            )
        ],
        [
            InlineKeyboardButton(
                text="⭐ Premium Backdrops",
                callback_data="backdrop_scanner"
            )
        ],
        [
            InlineKeyboardButton(
                text="❓ Help",
                callback_data="help"
            )
        ],
        [
            InlineKeyboardButton(
                text="📊 Анализ NFT",
                callback_data="analyze_nft"
            )
        ],
        [
            InlineKeyboardButton(
                text="💰 Найти арбитраж",
                callback_data="find_arbitrage"
            )
        ]
    ]
)