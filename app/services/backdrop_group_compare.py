import asyncio

from app.services.clients.tonnel_real import (
    TonnelRealClient
)
from app.services.clients.portals_real import (
    PortalsRealClient
)


MARKETPLACE_FEES = {
    "Tonnel": 0.005,
    "Portals": 0.02,
}


MIN_PROFIT_PERCENT = 2
MIN_LISTINGS_CHECKED = 2
DEPTH_LIMIT = 5


NFTS = [
    "mood_pack",
    "durov_cap",
    "plush_pepe",
    "snoop_dogg",
]


NFT_DISPLAY_NAMES = {
    "mood_pack": "Mood Pack",
    "durov_cap": "Durov's Cap",
    "plush_pepe": "Plush Pepe",
    "snoop_dogg": "Snoop Dogg",
}


BACKDROP_GROUPS = [
    "regular",
    "black",
    "onyx_black",
    "gunmetal",
]


GROUP_DISPLAY_NAMES = {
    "regular": "Regular",
    "black": "Black",
    "onyx_black": "Onyx Black",
    "gunmetal": "Gunmetal",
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


async def compare_group(
    model,
    group,
    tonnel_client,
    portals_client
):
    print(
        "\n================================"
    )

    print(
        f"🔎 {NFT_DISPLAY_NAMES[model]} "
        f"/ {GROUP_DISPLAY_NAMES[group]}"
    )

    (
        tonnel_data,
        portals_data,
    ) = await asyncio.gather(
        tonnel_client.get_backdrop_group_data(
            model,
            group
        ),
        portals_client.get_backdrop_group_data(
            model,
            group
        ),
    )

    if tonnel_data is None:
        print(
            "❌ Нет данных Tonnel"
        )
        return None

    if portals_data is None:
        print(
            "❌ Нет данных Portals"
        )
        return None

    tonnel_price = tonnel_data[
        "floor_price"
    ]

    portals_price = portals_data[
        "floor_price"
    ]

    tonnel_listings = tonnel_data.get(
        "listings_checked",
        0
    )

    portals_listings = portals_data.get(
        "listings_checked",
        0
    )

    marketplaces = {
        "Tonnel": tonnel_price,
        "Portals": portals_price,
    }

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

    if buy_price > 0:
        spread_percent = (
            spread / buy_price
        ) * 100
    else:
        spread_percent = 0

    profit_data = calculate_net_profit(
        buy_marketplace=buy_marketplace,
        buy_price=buy_price,
        sell_marketplace=sell_marketplace,
        sell_price=sell_price
    )

    # Теперь отдельно получаем глубину рынка.
    (
        tonnel_depth,
        portals_depth,
    ) = await asyncio.gather(
        tonnel_client.get_market_depth(
            model,
            group,
            depth_limit=DEPTH_LIMIT
        ),
        portals_client.get_market_depth(
            model,
            group,
            depth_limit=DEPTH_LIMIT
        ),
    )

    market_depths = {
        "Tonnel": tonnel_depth,
        "Portals": portals_depth,
    }

    buy_depth = market_depths.get(
        buy_marketplace
    )

    sell_depth = market_depths.get(
        sell_marketplace
    )

    return {
        "model": model,
        "gift_name": (
            NFT_DISPLAY_NAMES[model]
        ),

        "group": group,
        "group_name": (
            GROUP_DISPLAY_NAMES[group]
        ),

        "tonnel_price": tonnel_price,
        "portals_price": portals_price,

        "tonnel_listings": tonnel_listings,
        "portals_listings": portals_listings,

        "buy_marketplace": (
            buy_marketplace
        ),
        "buy_price": buy_price,

        "sell_marketplace": (
            sell_marketplace
        ),
        "sell_price": sell_price,

        "spread": spread,
        "spread_percent": (
            spread_percent
        ),

        "tonnel_depth": tonnel_depth,
        "portals_depth": portals_depth,
        "buy_depth": buy_depth,
        "sell_depth": sell_depth,

        **profit_data
    }


async def analyze_collection(
    model,
    tonnel_client,
    portals_client
):
    opportunities = []

    print(
        "\n\n################################"
    )

    print(
        f"🎁 SCANNING: "
        f"{NFT_DISPLAY_NAMES[model]}"
    )

    print(
        "################################"
    )

    for group in BACKDROP_GROUPS:

        result = await compare_group(
            model,
            group,
            tonnel_client,
            portals_client
        )

        if result is None:
            continue

        if (
            result["tonnel_listings"]
            < MIN_LISTINGS_CHECKED
        ):
            print(
                f"⏭️ "
                f"{GROUP_DISPLAY_NAMES[group]}: "
                f"Tonnel listings "
                f"{result['tonnel_listings']} "
                f"< {MIN_LISTINGS_CHECKED}"
            )
            continue

        if (
            result["portals_listings"]
            < MIN_LISTINGS_CHECKED
        ):
            print(
                f"⏭️ "
                f"{GROUP_DISPLAY_NAMES[group]}: "
                f"Portals listings "
                f"{result['portals_listings']} "
                f"< {MIN_LISTINGS_CHECKED}"
            )
            continue

        if result["net_profit"] <= 0:
            print(
                f"⏭️ "
                f"{GROUP_DISPLAY_NAMES[group]}: "
                "после комиссий прибыли нет"
            )
            continue

        if (
            result["net_profit_percent"]
            < MIN_PROFIT_PERCENT
        ):
            print(
                f"⏭️ "
                f"{GROUP_DISPLAY_NAMES[group]}: "
                f"{result['net_profit_percent']:.2f}% "
                f"< {MIN_PROFIT_PERCENT}%"
            )
            continue

        opportunities.append(
            result
        )

    return opportunities


async def get_all_backdrop_opportunities():

    tonnel_client = TonnelRealClient()
    portals_client = PortalsRealClient()

    all_opportunities = []

    for model in NFTS:

        opportunities = (
            await analyze_collection(
                model,
                tonnel_client,
                portals_client
            )
        )

        all_opportunities.extend(
            opportunities
        )

    all_opportunities.sort(
        key=lambda item:
        item["net_profit_percent"],
        reverse=True
    )

    return all_opportunities


def print_depth(
    title,
    marketplace,
    depth
):
    print()

    print(
        f"{title} — {marketplace}"
    )

    if not depth:
        print(
            "❌ Depth недоступен"
        )
        return

    top_prices = depth.get(
        "top_prices",
        []
    )

    if top_prices:
        formatted_prices = " / ".join(
            f"{price:g}"
            for price in top_prices
        )

        print(
            f"Top: {formatted_prices} TON"
        )

    second_price = depth.get(
        "second_price"
    )

    if second_price is not None:
        print(
            f"2-й листинг: "
            f"{second_price:g} TON"
        )

    gap_percent = depth.get(
        "gap_to_second_percent"
    )

    if gap_percent is not None:
        print(
            f"Gap #1 → #2: "
            f"{gap_percent:.2f}%"
        )


def print_result(
    result,
    position=None
):
    print(
        "\n--------------------------------"
    )

    if position is not None:
        print(
            f"🏆 #{position}"
        )

    print(
        f"🎁 {result['gift_name']}"
    )

    print(
        f"⭐ {result['group_name']}"
    )

    print()

    print(
        "📊 FLOORS:"
    )

    print(
        f"• Tonnel: "
        f"{result['tonnel_price']} TON"
    )

    print(
        f"• Portals: "
        f"{result['portals_price']} TON"
    )

    print()

    print(
        "📦 LISTINGS CHECKED:"
    )

    print(
        f"• Tonnel: "
        f"{result['tonnel_listings']}"
    )

    print(
        f"• Portals: "
        f"{result['portals_listings']}"
    )

    print()

    print(
        f"🟢 Купить: "
        f"{result['buy_marketplace']} — "
        f"{result['buy_price']} TON"
    )

    print(
        f"🔴 Sell market: "
        f"{result['sell_marketplace']} — "
        f"floor {result['sell_price']} TON"
    )

    print_depth(
        "🟢 BUY DEPTH",
        result["buy_marketplace"],
        result["buy_depth"]
    )

    print_depth(
        "🔴 SELL DEPTH",
        result["sell_marketplace"],
        result["sell_depth"]
    )

    print()

    print(
        f"📏 Raw spread: "
        f"+{result['spread']:.4f} TON "
        f"(+{result['spread_percent']:.2f}%)"
    )

    print(
        f"💵 Потенциал после комиссий: "
        f"+{result['net_profit']:.4f} TON"
    )

    print(
        f"📈 Потенциальная доходность: "
        f"+{result['net_profit_percent']:.2f}%"
    )

    print(
        "⚠️ Sell floor — это цена листинга, "
        "а не гарантированная цена продажи."
    )


async def main():

    print(
        "🌐 REAL BACKDROP GROUP SCANNER"
    )

    print(
        f"Минимальная доходность: "
        f"{MIN_PROFIT_PERCENT}%"
    )

    print(
        f"Минимум листингов на рынке: "
        f"{MIN_LISTINGS_CHECKED}"
    )

    print(
        f"Depth levels: "
        f"{DEPTH_LIMIT}"
    )

    results = (
        await get_all_backdrop_opportunities()
    )

    print(
        "\n\n================================"
    )

    print(
        "🏆 ЛУЧШИЕ BACKDROP СИГНАЛЫ"
    )

    print(
        "================================"
    )

    if not results:
        print(
            "\n❌ Подходящих возможностей "
            "сейчас нет"
        )
        return

    for position, result in enumerate(
        results,
        start=1
    ):
        print_result(
            result,
            position
        )


if __name__ == "__main__":
    asyncio.run(main())