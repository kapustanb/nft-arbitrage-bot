from aiogram import Router, F
from aiogram.types import CallbackQuery

from app.services.backdrop_group_compare import (
    get_all_backdrop_opportunities,
)


router = Router()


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
        results[:6],
        start=1
    ):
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

            f"🟢 Купить: "
            f"{result['buy_marketplace']} — "
            f"{result['buy_price']:g} TON\n"

            f"🔴 Продать: "
            f"{result['sell_marketplace']} — "
            f"{result['sell_price']:g} TON\n\n"

            f"📏 Raw spread: "
            f"+{result['spread']:.4f} TON "
            f"(+{result['spread_percent']:.2f}%)\n"

            f"💵 После комиссий: "
            f"+{result['net_profit']:.4f} TON\n"

            f"📈 Чистая доходность: "
            f"+{result['net_profit_percent']:.2f}%\n\n"

            "⚠️ Перед покупкой проверь "
            "конкретный подарок вручную.\n"

            "\n────────────────\n\n"
        )

    await callback.message.edit_text(
        text
    )