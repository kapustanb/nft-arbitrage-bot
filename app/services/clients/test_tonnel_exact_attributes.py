import json

from curl_cffi import requests


URL = "https://gifts2.tonnel.network/api/pageGifts"


GIFT_NAME = "Mood Pack"
MODEL = "Turtle Shell"
BACKDROP = "Copper"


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
        "model": {
            "$regex": (
                f"^{MODEL} \\("
            )
        },
        "backdrop": {
            "$regex": (
                f"^{BACKDROP} \\("
            )
        },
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
        print("❌ Ошибка Tonnel:")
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
            "❌ Неожиданный формат:"
        )
        print(data)
        return

    print(
        "\n🔎 EXACT ATTRIBUTE SEARCH"
    )

    print(
        f"Gift: {GIFT_NAME}"
    )

    print(
        f"Model: {MODEL}"
    )

    print(
        f"Backdrop: {BACKDROP}"
    )

    print(
        f"\nНайдено листингов: {len(data)}"
    )

    if not data:
        print(
            "\n❌ Такой комбинации сейчас "
            "нет на Tonnel"
        )
        return

    cheapest = data[0]

    print(
        "\n💰 САМЫЙ ДЕШЁВЫЙ TONNEL:"
    )

    print(
        "Model:",
        cheapest.get("model")
    )

    print(
        "Backdrop:",
        cheapest.get("backdrop")
    )

    print(
        "Symbol:",
        cheapest.get("symbol")
    )

    print(
        "Price:",
        cheapest.get("price"),
        "TON"
    )

    print(
        "\n📊 PORTALS ДЛЯ СРАВНЕНИЯ:"
    )

    print(
        "Model: Turtle Shell"
    )

    print(
        "Backdrop: Copper"
    )

    print(
        "Price: 3.76 TON"
    )


if __name__ == "__main__":
    main()