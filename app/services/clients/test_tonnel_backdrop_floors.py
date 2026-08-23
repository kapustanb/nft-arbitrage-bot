import json

from curl_cffi import requests


URL = "https://gifts2.tonnel.network/api/pageGifts"

GIFT_NAME = "Mood Pack"

PREMIUM_BACKDROPS = [
    "Black",
    "Onyx Black",
    "Gunmetal",
]


def get_headers():
    return {
        "accept": "*/*",
        "content-type": "application/json",
        "origin": "https://marketplace.tonnel.network",
        "referer": "https://marketplace.tonnel.network/",
        "user-agent": (
            "Mozilla/5.0 "
            "(Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 "
            "(KHTML, like Gecko) "
            "Chrome/137.0.0.0 Safari/537.36"
        ),
    }


def request_tonnel(filter_data):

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
        headers=get_headers(),
        json=payload,
        impersonate="chrome",
        timeout=15
    )

    if response.status_code != 200:
        print(
            f"❌ HTTP {response.status_code}"
        )

        print(
            response.text[:500]
        )

        return []

    try:
        data = response.json()

    except ValueError:
        print(
            "❌ Ответ не JSON"
        )
        return []

    if not isinstance(data, list):
        return []

    return data


def get_premium_floor(backdrop):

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
        "gift_name": GIFT_NAME,
        "backdrop": {
            "$regex": (
                f"^{backdrop} \\("
            )
        },
        "asset": "TON"
    }

    data = request_tonnel(
        filter_data
    )

    if not data:
        return None

    prices = [
        gift["price"]
        for gift in data
        if isinstance(
            gift.get("price"),
            (int, float)
        )
    ]

    if not prices:
        return None

    return {
        "floor_price": min(prices),
        "listings": len(data)
    }


def get_regular_floor():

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
        "gift_name": GIFT_NAME,
        "asset": "TON"
    }

    data = request_tonnel(
        filter_data
    )

    regular_prices = []

    for gift in data:

        price = gift.get("price")
        backdrop = gift.get("backdrop")

        if not isinstance(
            price,
            (int, float)
        ):
            continue

        if not backdrop:
            continue

        backdrop_name = backdrop.split(
            " ("
        )[0]

        if backdrop_name in PREMIUM_BACKDROPS:
            continue

        regular_prices.append(
            price
        )

    if not regular_prices:
        return None

    return {
        "floor_price": min(
            regular_prices
        ),
        "listings_checked": len(
            regular_prices
        )
    }


def main():

    print(
        f"🎁 {GIFT_NAME}"
    )

    print(
        "\n📦 REGULAR:"
    )

    regular = get_regular_floor()

    print(
        regular
    )

    print(
        "\n⭐ PREMIUM:"
    )

    for backdrop in PREMIUM_BACKDROPS:

        result = get_premium_floor(
            backdrop
        )

        print(
            f"{backdrop}:",
            result
        )


if __name__ == "__main__":
    main()