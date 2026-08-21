import asyncio

from app.services.clients.tonnel_real import (
    TonnelRealClient
)


NFTS = [
    "mood_pack",
    "durov_cap",
    "plush_pepe",
    "snoop_dogg",
]


async def main():
    client = TonnelRealClient()

    for model in NFTS:

        print(
            "\n================================"
        )

        print(
            f"🔎 TONNEL COLLECTION: {model}"
        )

        result = await client.get_collection_data(
            model
        )

        print(
            "RESULT:",
            result
        )


if __name__ == "__main__":
    asyncio.run(main())