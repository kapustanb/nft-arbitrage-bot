from aiogram import Router, F
from aiogram.types import CallbackQuery

from app.services.real_market_compare import (
    get_real_market_opportunities
)


router = Router()


@router.callback_query(
    F.data == "real_market"
)
async def real_market_callback(
    callback: CallbackQuery
):
    await callback.answer()

    await callback.message.edit_text(
        "🔎 Проверяю реальные рынки...\n\n"
        "Tonnel ↔ MRKT"
    )

    results = (
        await get_real_market_opportunities()
    )

    if not results:
        await callback.message.edit_text(
            "❌ Сейчас положительных "
            "REAL spread не найдено."
        )
        return

    text = (
        "🌐 REAL MARKET SCREENING\n\n"
    )

    for result in results[:3]:

        text += (
            f"🎁 {result['model']}\n\n"

            f"🟢 Купить: "
            f"{result['buy_marketplace']} — "
            f"{result['buy_price']} TON\n"

            f"🔴 Продать: "
            f"{result['sell_marketplace']} — "
            f"{result['sell_price']} TON\n\n"

            f"💵 После комиссий: "
            f"{result['net_profit']:+.4f} TON\n"

            f"📈 Разница: "
            f"{result['net_profit_percent']:+.2f}%\n"

            "⚠️ Collection-level сигнал\n"
            "Нужна проверка атрибутов "
            "перед покупкой.\n"

            "\n────────────────\n\n"
        )

    await callback.message.edit_text(
        text
    )