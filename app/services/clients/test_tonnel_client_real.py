import asyncio

from app.services.clients.tonnel_real import (
    TonnelRealClient
)


NFTS = [
    ("mood_pack", "black"),
    ("durov_cap", "pistachio"),
    ("plush_pepe", "emerald"),
    ("snoop_dogg", "black"),
]


async def main():
    client = TonnelRealClient()

    for model, background in NFTS:

        print(
            "\n================================"
        )

        print(
            f"🔎 TEST: {model} / {background}"
        )

        result = await client.get_nft_data(
            model,
            background
        )

        print(
            "RESULT:",
            result
        )


if __name__ == "__main__":
    asyncio.run(main())