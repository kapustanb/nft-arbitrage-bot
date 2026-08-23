import asyncio

import aportalsmp as portals

from app.config import PORTALS_AUTH


async def main():

    print(
        "🔎 PORTALS ATTRIBUTE DISCOVERY"
    )

    try:
        gifts = await portals.search(
            gift_name="Mood Pack",
            sort="price_asc",
            limit=10,
            authData=PORTALS_AUTH
        )

    except Exception as error:
        print(
            f"❌ Portals error: {error}"
        )
        return

    print(
        f"\nНайдено: {len(gifts)}"
    )

    for index, gift in enumerate(
        gifts,
        start=1
    ):
        print(
            "\n"
            "────────────────────────"
        )

        print(
            f"#{index}"
        )

        print(
            f"Model: {gift.model}"
        )

        print(
            f"Backdrop: {gift.backdrop}"
        )

        print(
            f"Price: {gift.price} TON"
        )


if __name__ == "__main__":
    asyncio.run(main())