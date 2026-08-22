from aiogram import Router, F
from aiogram.types import CallbackQuery

from app.services.real_market_compare import (
    get_real_market_opportunities,
)


router = Router()


DISPLAY_NAMES = {
    "mood_pack": "Mood Pack",
    "durov_cap": "Durov's Cap",
    "plush_pepe": "Plush Pepe",
    "snoop_dogg": "Snoop Dogg",
}


@router.callback_query(
    F.data == "real_market"
)
async def real_market_callback(
    callback: CallbackQuery
):
    await callback.answer()

    await callback.message.edit_text(
        "🔎 Проверяю реальные рынки...\n\n"
        "Tonnel ↔ MRKT ↔ Portals\n\n"
        "Это может занять несколько секунд."
    )

    try:
        results = await get_real_market_opportunities()

    except Exception as error:
        print(
            "❌ REAL MARKET ERROR:",
            error
        )

        await callback.message.edit_text(
            "❌ Не удалось получить данные "
            "REAL рынка.\n\n"
            "Попробуйте ещё раз позже."
        )
        return

    if not results:
        await callback.message.edit_text(
            "🌐 REAL MARKET SCREENING\n\n"
            "Сейчас прибыльных возможностей "
            "после комиссий не найдено."
        )
        return

    text = (
        "🌐 REAL MARKET SCREENING\n\n"
    )

    for result in results[:3]:

        model = result["model"]

        display_name = DISPLAY_NAMES.get(
            model,
            model
        )

        text += (
            f"🎁 {display_name}\n\n"
            "📊 REAL floors:\n"
        )

        marketplaces = result[
            "marketplaces"
        ]

        for marketplace, price in (
            marketplaces.items()
        ):
            text += (
                f"• {marketplace}: "
                f"{price:g} TON\n"
            )

        text += (
            "\n"
            f"🟢 Купить: "
            f"{result['buy_marketplace']} — "
            f"{result['buy_price']:g} TON\n"

            f"🔴 Продать: "
            f"{result['sell_marketplace']} — "
            f"{result['sell_price']:g} TON\n\n"

            f"📏 Raw spread: "
            f"{result['spread']:+.4f} TON "
            f"({result['spread_percent']:+.2f}%)\n"

            f"💵 После комиссий: "
            f"{result['net_profit']:+.4f} TON\n"

            f"📈 Чистая доходность: "
            f"{result['net_profit_percent']:+.2f}%\n\n"

            "⚠️ Collection-level сигнал\n"
            "Нужна проверка конкретного NFT "
            "перед покупкой.\n"

            "\n────────────────\n\n"
        )

    await callback.message.edit_text(
        text
    )