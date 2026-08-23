import json

from curl_cffi import requests


URL = "https://gifts2.tonnel.network/api/pageGifts"

GIFT_NAME = "Mood Pack"

PREMIUM_BACKDROPS = {
    "Black",
    "Onyx Black",
    "Gunmetal",
}


def clean_backdrop(backdrop):
    if not backdrop:
        return None

    return backdrop.split(" (")[0]


def main():

    headers = {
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
        "STATUS:",
        response.status_code
    )

    if response.status_code != 200:
        print(
            response.text[:1000]
        )
        return

    data = response.json()

    premium = {
        "Black": [],
        "Onyx Black": [],
        "Gunmetal": [],
    }

    regular = []

    for gift in data:

        price = gift.get("price")

        backdrop = clean_backdrop(
            gift.get("backdrop")
        )

        if not isinstance(
            price,
            (int, float)
        ):
            continue

        if backdrop in PREMIUM_BACKDROPS:
            premium[backdrop].append(
                price
            )

        else:
            regular.append(
                price
            )

    print(
        "\n🎁",
        GIFT_NAME
    )

    print(
        "\n⭐ PREMIUM BACKDROPS:"
    )

    for backdrop, prices in premium.items():

        if prices:
            print(
                f"{backdrop}: "
                f"{min(prices)} TON "
                f"({len(prices)} listings)"
            )

        else:
            print(
                f"{backdrop}: "
                "нет среди полученных листингов"
            )

    print(
        "\n📦 REGULAR BACKDROPS:"
    )

    if regular:
        print(
            f"Floor: {min(regular)} TON"
        )

        print(
            f"Listings: {len(regular)}"
        )

    else:
        print(
            "Нет данных"
        )


if __name__ == "__main__":
    main()