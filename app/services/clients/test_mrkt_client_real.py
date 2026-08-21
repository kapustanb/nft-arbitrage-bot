import asyncio

from app.services.clients.mrkt_real import (
    MRKTRealClient
)


NFTS = [
    "mood_pack",
    "durov_cap",
    "plush_pepe",
    "snoop_dogg",
]


async def main():
    client = MRKTRealClient()

    for model in NFTS:

        print(
            "\n================================"
        )

        print(
            f"🔎 MRKT REAL: {model}"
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