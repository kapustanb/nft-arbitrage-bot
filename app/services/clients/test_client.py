import asyncio

from app.services.clients.http_client import HTTPClient


async def main():
    http_client = HTTPClient()

    print("\n--- Тест retry ---")

    result = await http_client.get(
        "http://127.0.0.1:8080/test-error"
    )

    print("RESULT:", result)


if __name__ == "__main__":
    asyncio.run(main())