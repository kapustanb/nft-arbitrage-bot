import asyncio

from aiogram import Bot

from app.config import BOT_TOKEN, CHAT_ID
from app.services.nft_analyzer import find_all_arbitrage
from app.services.price_history import (
    save_price,
    get_last_price,
    calculate_price_change,
)


def get_opportunity_id(opportunity):
    return (
        opportunity["model"],
        opportunity["background"],
        opportunity["buy_marketplace"],
        opportunity["sell_marketplace"],
    )


def format_opportunity(opportunity):
    return (
        "💰 ЛУЧШАЯ АРБИТРАЖНАЯ ВОЗМОЖНОСТЬ\n\n"
        f"🎁 {opportunity['model']}\n"
        f"🎨 {opportunity['background']}\n\n"
        f"🟢 Купить: "
        f"{opportunity['buy_marketplace']} — "
        f"{opportunity['buy_price']} TON\n\n"
        f"🔴 Продать: "
        f"{opportunity['sell_marketplace']} — "
        f"{opportunity['sell_price']} TON\n\n"
        f"💵 Прибыль: "
        f"{opportunity['profit']:.2f} TON\n"
        f"📈 Доходность: "
        f"{opportunity['profit_percent']:.2f}%"
    )


def format_price_change(old_record, new_record, changes):
    text = (
        "💱 ЦЕНЫ ИЗМЕНИЛИСЬ\n\n"
        f"🎁 {new_record['model']}\n"
        f"🎨 {new_record['background']}\n\n"
    )

    if changes["buy_change"] != 0:
        text += (
            f"🟢 Покупка ({new_record['buy_marketplace']}):\n"
            f"Было: {old_record['buy_price']} TON\n"
            f"Стало: {new_record['buy_price']} TON\n"
            f"Изменение: {changes['buy_change']:+.2f} TON\n\n"
        )

    if changes["sell_change"] != 0:
        text += (
            f"🔴 Продажа ({new_record['sell_marketplace']}):\n"
            f"Было: {old_record['sell_price']} TON\n"
            f"Стало: {new_record['sell_price']} TON\n"
            f"Изменение: {changes['sell_change']:+.2f} TON\n\n"
        )

    text += (
        "📊 НОВОЕ СОСТОЯНИЕ\n\n"
        f"💵 Прибыль: {new_record['profit']:.2f} TON\n"
        f"📈 Доходность: "
        f"{new_record['profit_percent']:.2f}%"
    )

    return text


async def monitor():

    bot = Bot(token=BOT_TOKEN)

    # Показывает, что монитор действительно запущен
    startup_notification_sent = False

    try:
        while True:

            print("\n🔎 Проверяю рынок...")

            opportunities = await find_all_arbitrage()

            if not opportunities:
                print("❌ Возможностей нет")

                # Если монитор только что запустился,
                # но пока ничего не нашёл
                if not startup_notification_sent:
                    await bot.send_message(
                        chat_id=CHAT_ID,
                        text=(
                            "🟢 МОНИТОР ЗАПУЩЕН\n\n"
                            "🔎 Проверяю рынок...\n\n"
                            "❌ Сейчас арбитражных "
                            "возможностей нет."
                        )
                    )

                    startup_notification_sent = True

                await asyncio.sleep(30)
                continue

            best = opportunities[0]

            # Получаем последнее состояние ДО сохранения нового
            old_record = get_last_price(
                best["model"],
                best["background"]
            )

            # Сохраняем текущее состояние
            save_price(best)

            # ==========================================
            # ПЕРВЫЙ УСПЕШНЫЙ ЗАПУСК
            # ==========================================

            if not startup_notification_sent:

                print("🚀 Монитор успешно запущен")

                startup_text = (
                    "🟢 МОНИТОР ЗАПУЩЕН\n\n"
                    + format_opportunity(best)
                )

                await bot.send_message(
                    chat_id=CHAT_ID,
                    text=startup_text
                )

                startup_notification_sent = True

            # ==========================================
            # ПОСЛЕДУЮЩИЕ ПРОВЕРКИ
            # ==========================================

            elif old_record is not None:

                changes = calculate_price_change(
                    old_record,
                    best
                )

                print(
                    "📊 ИЗМЕНЕНИЯ:",
                    changes
                )

                # Отправляем сообщение только если
                # реально изменилась цена покупки или продажи
                if (
                    changes["buy_change"] != 0
                    or changes["sell_change"] != 0
                ):

                    await bot.send_message(
                        chat_id=CHAT_ID,
                        text=format_price_change(
                            old_record,
                            best,
                            changes
                        )
                    )

            else:

                print(
                    "📊 Новая возможность "
                    "для данной модели"
                )

            await asyncio.sleep(30)

    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(monitor())