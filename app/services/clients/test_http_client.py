import asyncio

from app.services.clients.http_client import HTTPClient


async def main():

    client = HTTPClient()

    data = await client.get(
        "https://httpbin.org/get",
        params={
            "model": "mood_pack",
            "background": "black"
        }
    )

    print("DATA:", data)


if __name__ == "__main__":
    asyncio.run(main())