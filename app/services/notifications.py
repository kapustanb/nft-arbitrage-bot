from aiogram import Bot


async def send_arbitrage_notification(
    bot: Bot,
    chat_id: int,
    opportunity: dict
):
    message = (
        "💰 ЛУЧШАЯ АРБИТРАЖНАЯ ВОЗМОЖНОСТЬ\n\n"
        f"🎁 {opportunity['model']}\n"
        f"🎨 {opportunity['background']}\n\n"
        "🟢 Купить\n"
        f"{opportunity['buy_marketplace']} — "
        f"{opportunity['buy_price']} TON\n\n"
        "🔴 Продать\n"
        f"{opportunity['sell_marketplace']} — "
        f"{opportunity['sell_price']} TON\n\n"
        f"💵 Прибыль: {opportunity['profit']:.2f} TON\n"
        f"📈 Доходность: {opportunity['profit_percent']:.2f}%"
    )

    await bot.send_message(
        chat_id=chat_id,
        text=message
    )