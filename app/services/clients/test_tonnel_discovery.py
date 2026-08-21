import json

from curl_cffi import requests


URL = "https://gifts2.tonnel.network/api/pageGifts"


GIFTS = [
    "Durov's Cap",
    "Plush Pepe",
]


def get_listings(gift_name):
    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "origin": "https://marketplace.tonnel.network",
        "referer": "https://marketplace.tonnel.network/",
        "user-agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/137.0.0.0 Safari/537.36"
        ),
    }

    filter_data = {
        "price": {
            "$exists": True
        },
        "refunded": {
            "$ne": True
        },
        "buyer": {
            "$exists": False
        },
        "export_at": {
            "$exists": True
        },
        "gift_name": gift_name,
        "asset": "TON"
    }

    sort_data = {
        "price": 1,
        "gift_id": -1
    }

    payload = {
        "page": 1,
        "limit": 30,
        "sort": json.dumps(sort_data),
        "filter": json.dumps(filter_data),
        "price_range": None,
        "user_auth": ""
    }

    response = requests.post(
        URL,
        headers=headers,
        json=payload,
        impersonate="chrome",
        timeout=15
    )

    print(
        f"\nSTATUS {gift_name}:",
        response.status_code
    )

    if response.status_code != 200:
        print(
            "RESPONSE:",
            response.text[:300]
        )
        return []

    try:
        data = response.json()

    except ValueError:
        print("❌ Ответ не JSON")
        return []

    if not isinstance(data, list):
        print("❌ Неожиданный формат")
        return []

    return data


def main():
    for gift_name in GIFTS:

        print(
            "\n================================"
        )

        print(
            f"🎁 {gift_name}"
        )

        listings = get_listings(
            gift_name
        )

        if not listings:
            print(
                "❌ Вообще нет активных листингов"
            )
            continue

        backdrops = {}

        for gift in listings:
            backdrop = gift.get("backdrop")
            price = gift.get("price")

            if backdrop is None:
                continue

            if backdrop not in backdrops:
                backdrops[backdrop] = price

        print(
            f"Найдено листингов: {len(listings)}"
        )

        print("\nДоступные backdrop:")

        for backdrop, price in backdrops.items():
            print(
                f"• {backdrop} — от {price} TON"
            )


if __name__ == "__main__":
    main()