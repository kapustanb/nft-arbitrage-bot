import asyncio

import aportalsmp as portals

from app.config import PORTALS_AUTH


GIFT_NAME = "Mood Pack"

PREMIUM_BACKDROPS = [
    "Black",
    "Onyx Black",
    "Gunmetal",
]


async def search_portals(
    backdrop=None,
    limit=20
):
    kwargs = {
        "gift_name": GIFT_NAME,
        "sort": "price_asc",
        "limit": limit,
        "authData": PORTALS_AUTH,
    }

    if backdrop is not None:
        kwargs["backdrop"] = backdrop

    try:
        gifts = await portals.search(
            **kwargs
        )

    except Exception as error:
        print(
            f"❌ Portals error: {error}"
        )
        return []

    return gifts


async def get_premium_floor(
    backdrop
):
    gifts = await search_portals(
        backdrop=backdrop,
        limit=20
    )

    if not gifts:
        return None

    prices = [
        gift.price
        for gift in gifts
        if isinstance(
            gift.price,
            (int, float)
        )
    ]

    if not prices:
        return None

    return {
        "floor_price": min(prices),
        "listings_checked": len(gifts),
    }


async def get_regular_floor():

    gifts = await search_portals(
        limit=20
    )

    if not gifts:
        return None

    regular_prices = []

    for gift in gifts:

        price = gift.price
        backdrop = gift.backdrop

        if not isinstance(
            price,
            (int, float)
        ):
            continue

        if backdrop in PREMIUM_BACKDROPS:
            continue

        regular_prices.append(
            price
        )

    if not regular_prices:
        return None

    return {
        "floor_price": min(
            regular_prices
        ),
        "listings_checked": len(
            regular_prices
        ),
    }


async def main():

    print(
        f"🎁 {GIFT_NAME}"
    )

    print(
        "\n📦 REGULAR:"
    )

    regular = await get_regular_floor()

    print(
        regular
    )

    for backdrop in PREMIUM_BACKDROPS:

        # Portals имеет жёсткий rate limit.
        # Ждём между запросами.
        await asyncio.sleep(3)

        print(
            f"\n⭐ {backdrop}:"
        )

        result = await get_premium_floor(
            backdrop
        )

        print(
            result
        )


if __name__ == "__main__":
    asyncio.run(main())