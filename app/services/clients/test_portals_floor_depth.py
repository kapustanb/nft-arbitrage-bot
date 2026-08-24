import asyncio

import aportalsmp as portals

from app.config import PORTALS_AUTH


GIFT_NAME = "Snoop Dogg"
BACKDROP = "Black"


async def main():

    print(
        "🔎 PORTALS FLOOR DEPTH"
    )

    print(
        f"Gift: {GIFT_NAME}"
    )

    print(
        f"Backdrop: {BACKDROP}"
    )

    try:
        gifts = await portals.search(
            gift_name=GIFT_NAME,
            backdrop=BACKDROP,
            sort="price_asc",
            limit=10,
            authData=PORTALS_AUTH
        )

    except Exception as error:
        print(
            f"❌ Portals error: {error}"
        )
        return

    if not gifts:
        print(
            "❌ Листингов нет"
        )
        return

    print(
        f"\nНайдено: {len(gifts)}"
    )

    print(
        "\n💰 TOP CHEAPEST:"
    )

    prices = []

    for index, gift in enumerate(
        gifts,
        start=1
    ):
        price = gift.price

        prices.append(
            price
        )

        print(
            f"#{index}: "
            f"{price} TON"
        )

    floor_price = min(
        prices
    )

    average_price = (
        sum(prices) / len(prices)
    )

    print(
        "\n📊 SUMMARY"
    )

    print(
        f"Floor: "
        f"{floor_price:.4f} TON"
    )

    print(
        f"Average top {len(prices)}: "
        f"{average_price:.4f} TON"
    )

    print(
        f"Floor → average gap: "
        f"{average_price - floor_price:.4f} TON"
    )


if __name__ == "__main__":
    asyncio.run(main())