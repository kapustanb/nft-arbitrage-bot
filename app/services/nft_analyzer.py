import asyncio

from app.services.nft_api import get_nft_data
from app.services.profit_calculator import calculate_profit


MIN_PROFIT = 5
MIN_PROFIT_PERCENT = 2


NFTS = [
    ("mood_pack", "black"),
    ("durov_cap", "gunmetal"),
    ("plush_pepe", "gunmetal"),
    ("snoop_dogg", "black"),
]


def find_arbitrage_opportunities(
    model,
    background,
    nft_data
):
    marketplaces = {}

    if nft_data["portals"]:
        marketplaces["Portals"] = (
            nft_data["portals"]["floor_price"]
        )

    if nft_data["tonnel"]:
        marketplaces["Tonnel"] = (
            nft_data["tonnel"]["floor_price"]
        )

    if nft_data["mrkt"]:
        marketplaces["MRKT"] = (
            nft_data["mrkt"]["floor_price"]
        )

    if len(marketplaces) < 2:
        print(
            f"⚠️ Недостаточно маркетплейсов для анализа "
            f"{model} / {background}"
        )
        return []

    opportunities = []

    for buy_marketplace, buy_price in marketplaces.items():

        for sell_marketplace, sell_price in marketplaces.items():

            if buy_marketplace == sell_marketplace:
                continue

            if sell_price <= buy_price:
                continue

            profit_data = calculate_profit(
                buy_price=buy_price,
                sell_price=sell_price,
                buy_fee_percent=1,
                sell_fee_percent=2
            )

            profit = profit_data["profit"]
            profit_percent = profit_data["profit_percent"]

            if profit < MIN_PROFIT:
                continue

            if profit_percent < MIN_PROFIT_PERCENT:
                continue

            opportunities.append({
                "model": model,
                "background": background,
                "buy_marketplace": buy_marketplace,
                "buy_price": buy_price,
                "sell_marketplace": sell_marketplace,
                "sell_price": sell_price,
                "profit": profit,
                "profit_percent": profit_percent
            })

    return opportunities


async def analyze_nft(
    model,
    background
):
    nft_data = await get_nft_data(
        model,
        background
    )

    if not nft_data:
        print(
            "❌ Не удалось получить данные NFT"
        )
        return []

    return find_arbitrage_opportunities(
        model,
        background,
        nft_data
    )


async def find_all_arbitrage():
    tasks = [
        analyze_nft(
            model,
            background
        )
        for model, background in NFTS
    ]

    results = await asyncio.gather(
        *tasks,
        return_exceptions=True
    )

    all_opportunities = []

    for index, result in enumerate(results):

        if isinstance(result, Exception):
            model, background = NFTS[index]

            print(
                f"❌ Ошибка анализа "
                f"{model} / {background}: "
                f"{result}"
            )

            continue

        all_opportunities.extend(
            result
        )

    return sorted(
        all_opportunities,
        key=lambda opportunity:
        opportunity["profit_percent"],
        reverse=True
    )


async def get_best_arbitrage():
    all_opportunities = await find_all_arbitrage()

    if not all_opportunities:
        return None

    return all_opportunities[0]


async def main():
    all_opportunities = await find_all_arbitrage()

    print(
        "\nНАЙДЕННЫЕ ВОЗМОЖНОСТИ:",
        all_opportunities
    )

    if not all_opportunities:
        print(
            "❌ Подходящих арбитражных "
            "возможностей нет"
        )
        return

    best = all_opportunities[0]

    print(
        "\n💰 ЛУЧШАЯ АРБИТРАЖНАЯ ВОЗМОЖНОСТЬ"
    )

    print(
        f"\n🎁 {best['model']}"
    )

    print(
        f"🎨 {best['background']}"
    )

    print(
        "\n🟢 Купить"
    )

    print(
        f"{best['buy_marketplace']} — "
        f"{best['buy_price']} TON"
    )

    print(
        "\n🔴 Продать"
    )

    print(
        f"{best['sell_marketplace']} — "
        f"{best['sell_price']} TON"
    )

    print(
        f"\n💵 Прибыль: "
        f"{best['profit']:.2f} TON"
    )

    print(
        f"📈 Доходность: "
        f"{best['profit_percent']:.2f}%"
    )


if __name__ == "__main__":
    asyncio.run(main())