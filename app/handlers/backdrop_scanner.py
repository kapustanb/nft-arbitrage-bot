from aiogram import Router, F
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

from app.services.backdrop_group_compare import (
    get_all_backdrop_opportunities,
)


router = Router()
back_to_menu_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅️ Назад в меню",
                callback_data="back_to_menu"
            )
        ]
    ]
)

def format_depth(
    title,
    marketplace,
    depth
):
    if not depth:
        return (
            f"{title} — {marketplace}\n"
            "Depth недоступен\n"
        )

    top_prices = depth.get(
        "top_prices",
        []
    )

    floor_price = depth.get(
        "floor_price"
    )

    second_price = depth.get(
        "second_price"
    )

    third_price = depth.get(
        "third_price"
    )

    gap_percent = depth.get(
        "gap_to_second_percent"
    )

    text = (
        f"{title} — {marketplace}\n"
    )

    if floor_price is not None:
        text += (
            f"Floor: {floor_price:g} TON\n"
        )

    next_prices = []

    if second_price is not None:
        next_prices.append(
            f"{second_price:g}"
        )

    if third_price is not None:
        next_prices.append(
            f"{third_price:g}"
        )

    if next_prices:
        text += (
            "Next: "
            + " / ".join(next_prices)
            + " TON\n"
        )

    if gap_percent is not None:
        text += (
            f"Gap #1→#2: "
            f"{gap_percent:.2f}%\n"
        )

    if len(top_prices) >= 5:
        text += (
            "Top 5: "
            + " / ".join(
                f"{price:g}"
                for price in top_prices[:5]
            )
            + " TON\n"
        )

    return text


@router.callback_query(
    F.data == "backdrop_scanner"
)
async def backdrop_scanner_callback(
    callback: CallbackQuery
):
    await callback.answer()

    await callback.message.edit_text(
        "⭐ Проверяю Premium Backdrops...\n\n"
        "Tonnel ↔ Portals\n\n"
        "Анализирую floor и market depth.\n"
        "Это может занять около минуты."
    )

    try:
        results = (
            await get_all_backdrop_opportunities()
        )

    except Exception as error:
        print(
            "❌ BACKDROP SCANNER ERROR:",
            error
        )

        await callback.message.edit_text(
            "❌ Не удалось выполнить "
            "Backdrop Scanner.\n\n"
            "Попробуйте позже."
        )
        return

    if not results:
        await callback.message.edit_text(
            "⭐ PREMIUM BACKDROPS\n\n"
            "Сейчас подходящих сигналов нет."
        )
        return

    text = (
        "⭐ PREMIUM BACKDROP SCANNER\n\n"
    )

    for position, result in enumerate(
        results[:5],
        start=1
    ):
        buy_depth_text = format_depth(
            "🟢 BUY DEPTH",
            result["buy_marketplace"],
            result["buy_depth"]
        )

        sell_depth_text = format_depth(
            "🔴 SELL DEPTH",
            result["sell_marketplace"],
            result["sell_depth"]
        )

        text += (
            f"🏆 #{position}\n"
            f"🎁 {result['gift_name']}\n"
            f"⭐ {result['group_name']}\n\n"

            f"📊 Tonnel: "
            f"{result['tonnel_price']:g} TON\n"

            f"📊 Portals: "
            f"{result['portals_price']:g} TON\n\n"

            "📦 Listings checked:\n"

            f"• Tonnel: "
            f"{result['tonnel_listings']}\n"

            f"• Portals: "
            f"{result['portals_listings']}\n\n"

            + buy_depth_text
            + "\n"
            + sell_depth_text
            + "\n"

            f"📏 Raw spread: "
            f"+{result['spread']:.4f} TON "
            f"(+{result['spread_percent']:.2f}%)\n"

            f"💵 Потенциал после комиссий: "
            f"+{result['net_profit']:.4f} TON\n"

            f"📈 Потенциальная доходность: "
            f"+{result['net_profit_percent']:.2f}%\n\n"

            "⚠️ Sell floor — это текущая "
            "цена листинга, а не "
            "гарантированная цена продажи.\n"

            "\n────────────────\n\n"
        )

    await callback.message.edit_text(
     text,
     reply_markup=back_to_menu_keyboard
    )