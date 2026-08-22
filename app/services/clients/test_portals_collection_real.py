import asyncio

from app.services.clients.portals_real import (
    PortalsRealClient
)


NFTS = [
    "mood_pack",
    "durov_cap",
    "plush_pepe",
    "snoop_dogg",
]


async def main():

    client = PortalsRealClient()

    for model in NFTS:

        print(
            "\n================================"
        )

        print(
            f"🔎 PORTALS COLLECTION: {model}"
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