import json

from curl_cffi import requests


URL = "https://gifts2.tonnel.network/api/pageGifts"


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
        "gift_name": "Mood Pack",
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

    try:
        response = requests.post(
            URL,
            headers=headers,
            json=payload,
            impersonate="chrome",
            timeout=15
        )

    except Exception as error:
        print(
            "❌ Ошибка запроса Tonnel:"
        )
        print(error)
        return

    print(
        "STATUS:",
        response.status_code
    )

    if response.status_code != 200:
        print(
            "❌ RESPONSE:"
        )
        print(
            response.text[:1000]
        )
        return

    try:
        data = response.json()

    except ValueError:
        print(
            "❌ Tonnel вернул не JSON"
        )
        return

    if not isinstance(data, list):
        print(
            "❌ Неожиданный формат ответа"
        )
        print(data)
        return

    print(
        "\n🔎 TONNEL ATTRIBUTE DISCOVERY"
    )

    print(
        f"\nНайдено: {len(data)}"
    )

    for index, gift in enumerate(
        data[:10],
        start=1
    ):
        print(
            "\n────────────────────────"
        )

        print(
            f"#{index}"
        )

        print(
            "Model:",
            gift.get("model")
        )

        print(
            "Backdrop:",
            gift.get("backdrop")
        )

        print(
            "Symbol:",
            gift.get("symbol")
        )

        print(
            "Price:",
            gift.get("price"),
            "TON"
        )


if __name__ == "__main__":
    main()