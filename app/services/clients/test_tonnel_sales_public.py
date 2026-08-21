from curl_cffi import requests


URL = (
    "https://giftasset.gifts"
    "/api/v1/gifts/get_providers_sales_history"
)


def main():

    params = {
        "provider_name": "tonnel",
        "limit": 20,
        "offset": 0,
    }

    try:
        response = requests.get(
            URL,
            params=params,
            timeout=15
        )

    except Exception as error:
        print("❌ Ошибка запроса:")
        print(error)
        return

    print(
        "STATUS:",
        response.status_code
    )

    print(
        "CONTENT-TYPE:",
        response.headers.get(
            "content-type"
        )
    )

    if response.status_code != 200:

        print("\n❌ RESPONSE:")
        print(response.text[:500])
        return

    try:
        data = response.json()

    except ValueError:

        print(
            "❌ Сервер вернул не JSON"
        )

        print(
            response.text[:500]
        )

        return

    print(
        "\nTYPE:",
        type(data)
    )

    if not isinstance(data, list):

        print(
            "\n❌ Неожиданный формат:"
        )

        print(data)
        return

    print(
        "RECORDS:",
        len(data)
    )

    print(
        "\n📊 ПОСЛЕДНИЕ ПРОДАЖИ TONNEL:"
    )

    for sale in data[:10]:

        print(
            "\n----------------------------"
        )

        print(sale)


if __name__ == "__main__":
    main()