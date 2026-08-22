import asyncio

from app.services.clients.tonnel_real import (
    TonnelRealClient
)
from app.services.clients.mrkt_real import (
    MRKTRealClient
)
from app.services.clients.portals_real import (
    PortalsRealClient
)


NFTS = [
    "mood_pack",
    "durov_cap",
    "plush_pepe",
    "snoop_dogg",
]


MARKETPLACE_FEES = {
    "Tonnel": 0.005,
    "MRKT": 0.02,
    "Portals": 0.02,
}


MIN_REAL_PROFIT_PERCENT = 2


def calculate_net_profit(
    buy_marketplace,
    buy_price,
    sell_marketplace,
    sell_price
):
    buy_fee_percent = MARKETPLACE_FEES[
        buy_marketplace
    ]

    sell_fee_percent = MARKETPLACE_FEES[
        sell_marketplace
    ]

    buy_fee = (
        buy_price * buy_fee_percent
    )

    sell_fee = (
        sell_price * sell_fee_percent
    )

    total_buy_cost = (
        buy_price + buy_fee
    )

    net_sell_revenue = (
        sell_price - sell_fee
    )

    net_profit = (
        net_sell_revenue - total_buy_cost
    )

    if total_buy_cost > 0:
        net_profit_percent = (
            net_profit / total_buy_cost
        ) * 100
    else:
        net_profit_percent = 0

    return {
        "buy_fee": buy_fee,
        "sell_fee": sell_fee,
        "total_buy_cost": total_buy_cost,
        "net_sell_revenue": net_sell_revenue,
        "net_profit": net_profit,
        "net_profit_percent": net_profit_percent,
    }


async def compare_collection(
    model,
    tonnel_client,
    mrkt_client,
    portals_client
):
    print(
        "\n================================"
    )

    print(
        f"🔎 REAL MARKET COMPARE: {model}"
    )

    (
        tonnel_data,
        mrkt_data,
        portals_data,
    ) = await asyncio.gather(
        tonnel_client.get_collection_data(model),
        mrkt_client.get_collection_data(model),
        portals_client.get_collection_data(model),
    )

    marketplaces = {}

    if tonnel_data is not None:
        marketplaces["Tonnel"] = (
            tonnel_data["floor_price"]
        )

    if mrkt_data is not None:
        marketplaces["MRKT"] = (
            mrkt_data["floor_price"]
        )

    if portals_data is not None:
        marketplaces["Portals"] = (
            portals_data["floor_price"]
        )

    if len(marketplaces) < 2:
        print(
            "❌ Недостаточно REAL рынков "
            "для сравнения"
        )
        return None

    buy_marketplace = min(
        marketplaces,
        key=marketplaces.get
    )

    sell_marketplace = max(
        marketplaces,
        key=marketplaces.get
    )

    buy_price = marketplaces[
        buy_marketplace
    ]

    sell_price = marketplaces[
        sell_marketplace
    ]

    spread = (
        sell_price - buy_price
    )

    spread_percent = (
        spread / buy_price
    ) * 100

    profit_data = calculate_net_profit(
        buy_marketplace=buy_marketplace,
        buy_price=buy_price,
        sell_marketplace=sell_marketplace,
        sell_price=sell_price
    )

    return {
        "model": model,

        "marketplaces": marketplaces,

        "buy_marketplace": buy_marketplace,
        "buy_price": buy_price,

        "sell_marketplace": sell_marketplace,
        "sell_price": sell_price,

        "spread": spread,
        "spread_percent": spread_percent,

        **profit_data
    }


def print_result(result):

    print("📊 REAL floors:")

    for marketplace, price in (
        result["marketplaces"].items()
    ):
        print(
            f"• {marketplace}: "
            f"{price} TON"
        )

    print()

    print(
        f"🟢 Купить: "
        f"{result['buy_marketplace']} — "
        f"{result['buy_price']} TON"
    )

    print(
        f"💸 Комиссия покупки: "
        f"{result['buy_fee']:.4f} TON"
    )

    print(
        f"💰 Полная стоимость покупки: "
        f"{result['total_buy_cost']:.4f} TON"
    )

    print()

    print(
        f"🔴 Продать: "
        f"{result['sell_marketplace']} — "
        f"{result['sell_price']} TON"
    )

    print(
        f"💸 Комиссия продажи: "
        f"{result['sell_fee']:.4f} TON"
    )

    print(
        f"💰 После продажи: "
        f"{result['net_sell_revenue']:.4f} TON"
    )

    print()

    print(
        f"📏 Raw spread: "
        f"{result['spread']:.4f} TON "
        f"({result['spread_percent']:.2f}%)"
    )

    print(
        f"💵 Результат после комиссий: "
        f"{result['net_profit']:.4f} TON"
    )

    print(
        f"📈 Чистая доходность: "
        f"{result['net_profit_percent']:.2f}%"
    )


async def get_real_market_opportunities():

    tonnel_client = TonnelRealClient()
    mrkt_client = MRKTRealClient()
    portals_client = PortalsRealClient()

    results = []

    for model in NFTS:

        result = await compare_collection(
            model,
            tonnel_client,
            mrkt_client,
            portals_client
        )

        if result is None:
            continue

        if result["net_profit"] <= 0:
            print(
                f"⏭️ {model}: "
                f"результат после комиссий "
                f"не положительный"
            )
            continue

        if (
            result["net_profit_percent"]
            < MIN_REAL_PROFIT_PERCENT
        ):
            print(
                f"⏭️ {model}: "
                f"{result['net_profit_percent']:.2f}% "
                f"< минимальных "
                f"{MIN_REAL_PROFIT_PERCENT}%"
            )
            continue

        results.append(result)

    results.sort(
        key=lambda item:
        item["net_profit_percent"],
        reverse=True
    )

    return results


async def main():

    results = await get_real_market_opportunities()

    if not results:
        print(
            "\n❌ Положительных REAL "
            "результатов выше минимального "
            "порога нет"
        )
        return

    for result in results:
        print_result(result)

    best = results[0]

    print(
        "\n================================"
    )

    print(
        "🏆 ЛУЧШИЙ REAL РЕЗУЛЬТАТ"
    )

    print(
        f"🎁 {best['model']}"
    )

    print()

    print(
        f"🟢 Купить: "
        f"{best['buy_marketplace']} — "
        f"{best['buy_price']} TON"
    )

    print(
        f"🔴 Продать: "
        f"{best['sell_marketplace']} — "
        f"{best['sell_price']} TON"
    )

    print()

    print(
        f"💵 После комиссий: "
        f"{best['net_profit']:.4f} TON"
    )

    print(
        f"📈 Чистая доходность: "
        f"{best['net_profit_percent']:.2f}%"
    )


if __name__ == "__main__":
    asyncio.run(main())