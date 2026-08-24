import asyncio
import json

from curl_cffi import requests


TONNEL_URL = (
    "https://gifts2.tonnel.network/api/pageGifts"
)

GIFT_NAME = "Snoop Dogg"
BACKDROP = "Black"


def get_listings():

    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "origin": (
            "https://marketplace.tonnel.network"
        ),
        "referer": (
            "https://marketplace.tonnel.network/"
        ),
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
        "backdrop": {
            "$regex": f"^{BACKDROP} \\("
        },
        "asset": "TON"
    }

    sort_data = {
        "price": 1,
        "gift_id": -1
    }

    payload = {
        "page": 1,
        "limit": 10,
        "sort": json.dumps(
            sort_data
        ),
        "filter": json.dumps(
            filter_data
        ),
        "price_range": None,
        "user_auth": ""
    }

    try:
        response = requests.post(
            TONNEL_URL,
            headers=headers,
            json=payload,
            impersonate="chrome",
            timeout=15
        )

    except Exception as error:
        print(
            f"❌ Tonnel error: {error}"
        )
        return None

    print(
        "STATUS:",
        response.status_code
    )

    if response.status_code != 200:
        print(
            "❌ RESPONSE:",
            response.text[:300]
        )
        return None

    try:
        data = response.json()

    except ValueError:
        print(
            "❌ Tonnel вернул не JSON"
        )
        return None

    if not isinstance(
        data,
        list
    ):
        print(
            "❌ Неожиданный формат ответа"
        )
        return None

    return data


async def main():

    print(
        "🔎 TONNEL FLOOR DEPTH"
    )

    print(
        f"Gift: {GIFT_NAME}"
    )

    print(
        f"Backdrop: {BACKDROP}"
    )

    gifts = await asyncio.to_thread(
        get_listings
    )

    if not gifts:
        print(
            "❌ Листингов нет"
        )
        return

    print(
        f"\nНайдено: {len(gifts)}"
    )

    prices = []

    print(
        "\n💰 TOP CHEAPEST:"
    )

    for index, gift in enumerate(
        gifts,
        start=1
    ):
        price = gift.get(
            "price"
        )

        if not isinstance(
            price,
            (int, float)
        ):
            print(
                f"#{index}: "
                "❌ нет корректной цены"
            )
            continue

        prices.append(
            price
        )

        print(
            f"#{index}: "
            f"{price} TON"
        )

    if not prices:
        print(
            "\n❌ Нет корректных цен"
        )
        return

    floor_price = min(
        prices
    )

    average_price = (
        sum(prices)
        / len(prices)
    )

    floor_gap = (
        average_price
        - floor_price
    )

    floor_gap_percent = (
        floor_gap
        / floor_price
        * 100
    )

    print(
        "\n📊 SUMMARY"
    )

    print(
        f"Floor: "
        f"{floor_price:.4f} TON"
    )

    print(
        f"Average top {len(prices)}: "
        f"{average_price:.4f} TON"
    )

    print(
        f"Floor → average gap: "
        f"{floor_gap:.4f} TON "
        f"({floor_gap_percent:.2f}%)"
    )


if __name__ == "__main__":
    asyncio.run(main())