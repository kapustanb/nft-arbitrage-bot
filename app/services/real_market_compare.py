import asyncio

from app.services.clients.tonnel_real import (
    TonnelRealClient
)
from app.services.clients.mrkt_real import (
    MRKTRealClient
)


NFTS = [
    "mood_pack",
    "durov_cap",
    "plush_pepe",
    "snoop_dogg",
]


# Комиссии маркетплейсов
MARKETPLACE_FEES = {
    "Tonnel": 0.005,  # 0.5%
    "MRKT": 0.02,     # 2%
}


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
    mrkt_client
):
    print(
        "\n================================"
    )

    print(
        f"🔎 REAL MARKET COMPARE: {model}"
    )

    tonnel_data, mrkt_data = await asyncio.gather(
        tonnel_client.get_collection_data(model),
        mrkt_client.get_collection_data(model)
    )

    if tonnel_data is None:
        print(
            "❌ Нет данных Tonnel"
        )
        return None

    if mrkt_data is None:
        print(
            "❌ Нет данных MRKT"
        )
        return None

    tonnel_price = tonnel_data[
        "floor_price"
    ]

    mrkt_price = mrkt_data[
        "floor_price"
    ]

    # Определяем более дешёвый рынок
    if tonnel_price <= mrkt_price:
        buy_marketplace = "Tonnel"
        buy_price = tonnel_price

        sell_marketplace = "MRKT"
        sell_price = mrkt_price

    else:
        buy_marketplace = "MRKT"
        buy_price = mrkt_price

        sell_marketplace = "Tonnel"
        sell_price = tonnel_price

    # Сырая разница цен
    spread = (
        sell_price - buy_price
    )

    spread_percent = (
        spread / buy_price
    ) * 100

    # Расчёт после комиссий
    profit_data = calculate_net_profit(
        buy_marketplace=buy_marketplace,
        buy_price=buy_price,
        sell_marketplace=sell_marketplace,
        sell_price=sell_price
    )

    return {
        "model": model,

        "tonnel_price": tonnel_price,
        "mrkt_price": mrkt_price,

        "buy_marketplace": buy_marketplace,
        "buy_price": buy_price,

        "sell_marketplace": sell_marketplace,
        "sell_price": sell_price,

        "spread": spread,
        "spread_percent": spread_percent,

        **profit_data
    }


def print_result(result):

    print(
        f"📊 Tonnel floor: "
        f"{result['tonnel_price']} TON"
    )

    print(
        f"📊 MRKT floor: "
        f"{result['mrkt_price']} TON"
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
        f"📈 Доходность после комиссий: "
        f"{result['net_profit_percent']:.2f}%"
    )
async def get_real_market_opportunities():

    tonnel_client = TonnelRealClient()
    mrkt_client = MRKTRealClient()

    results = []

    for model in NFTS:

        result = await compare_collection(
            model,
            tonnel_client,
            mrkt_client
        )

        if result is None:
            continue

        if result["net_profit"] <= 0:
            continue

        results.append(result)

    results.sort(
        key=lambda item:
        item["net_profit_percent"],
        reverse=True
    )

    return results

async def main():

    tonnel_client = TonnelRealClient()
    mrkt_client = MRKTRealClient()

    results = []

    for model in NFTS:

        result = await compare_collection(
            model,
            tonnel_client,
            mrkt_client
        )

        if result is None:
            continue

        results.append(result)

        print_result(result)

    # Оставляем только положительные результаты
    profitable_results = [
        result
        for result in results
        if result["net_profit"] > 0
    ]

    print(
        "\n================================"
    )

    if not profitable_results:
        print(
            "❌ Положительных REAL spread "
            "после комиссий нет"
        )
        return

    best = max(
        profitable_results,
        key=lambda item:
        item["net_profit_percent"]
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
        f"📈 Доходность: "
        f"{best['net_profit_percent']:.2f}%"
    )


if __name__ == "__main__":
    asyncio.run(main())