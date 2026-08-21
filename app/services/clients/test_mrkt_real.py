from curl_cffi import requests

from app.config import MRKT_TOKEN


MRKT_URL = "https://api.tgmrkt.io/api/v1/gifts/saling"


def main():

    if not MRKT_TOKEN:
        print("❌ MRKT_TOKEN не найден")
        return

    print("✅ TOKEN LOADED")
    print("TOKEN LENGTH:", len(MRKT_TOKEN))

    headers = {
        "Authorization": MRKT_TOKEN,
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json",
        "Origin": "https://cdn.tgmrkt.io",
        "Referer": "https://cdn.tgmrkt.io/",
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/151.0.0.0 Safari/537.36"
        ),
    }

    payload = {
        "collectionNames": [
            "Plush Pepe"
        ],
        "modelNames": [],
        "backdropNames": [
            "Emerald"
        ],
        "symbolNames": [],
        "ordering": "Price",
        "lowToHigh": True,
        "maxPrice": None,
        "minPrice": None,
        "mintable": None,
        "number": None,
        "count": 20,
        "cursor": "",
        "query": None,
        "promotedFirst": False,
    }

    try:
        response = requests.post(
            MRKT_URL,
            headers=headers,
            json=payload,
            impersonate="chrome",
            timeout=15
        )

    except Exception as error:
        print("❌ REQUEST ERROR:")
        print(error)
        return

    print("\nSTATUS:", response.status_code)

    print(
        "CONTENT-TYPE:",
        response.headers.get("content-type")
    )

    if response.status_code != 200:
        print("\n❌ MRKT ERROR")

        print(
            "BODY LENGTH:",
            len(response.text)
        )

        print(
            "BODY:",
            repr(response.text[:500])
        )

        return

    try:
        data = response.json()

    except ValueError:
        print("❌ MRKT вернул не JSON")
        print(repr(response.text[:500]))
        return

    print("\n✅ MRKT AUTH WORKS")
    print("DATA:")
    print(data)


if __name__ == "__main__":
    main()