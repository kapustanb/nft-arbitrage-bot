import asyncio

from app.services.clients.tonnel_real import (
    TonnelRealClient
)
from app.services.clients.portals_real import (
    PortalsRealClient
)


async def main():

    tonnel = TonnelRealClient()
    portals = PortalsRealClient()

    model = "snoop_dogg"
    group = "black"

    print(
        "🔎 MARKET DEPTH TEST"
    )

    print(
        "🎁 Snoop Dogg"
    )

    print(
        "⭐ Black"
    )

    tonnel_depth, portals_depth = (
        await asyncio.gather(
            tonnel.get_market_depth(
                model,
                group,
                depth_limit=5
            ),
            portals.get_market_depth(
                model,
                group,
                depth_limit=5
            ),
        )
    )

    print(
        "\n=============================="
    )

    print(
        "🔵 TONNEL"
    )

    print(
        tonnel_depth
    )

    print(
        "\n=============================="
    )

    print(
        "🟣 PORTALS"
    )

    print(
        portals_depth
    )

    print(
        "\n=============================="
    )

    if tonnel_depth:

        print(
            "TONNEL TOP:"
        )

        for index, price in enumerate(
            tonnel_depth["top_prices"],
            start=1
        ):
            print(
                f"#{index}: "
                f"{price} TON"
            )

        print(
            f"Gap #1 → #2: "
            f"{tonnel_depth['gap_to_second_percent']:.2f}%"
        )

    if portals_depth:

        print(
            "\nPORTALS TOP:"
        )

        for index, price in enumerate(
            portals_depth["top_prices"],
            start=1
        ):
            print(
                f"#{index}: "
                f"{price} TON"
            )

        print(
            f"Gap #1 → #2: "
            f"{portals_depth['gap_to_second_percent']:.2f}%"
        )


if __name__ == "__main__":
    asyncio.run(main())