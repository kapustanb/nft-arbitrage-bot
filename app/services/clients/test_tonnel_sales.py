from tonnelmp import saleHistory


def main():
    try:
        sales = saleHistory(
            authData="",
            page=1,
            limit=50,
            type="SALE",
            gift_name="Mood Pack",
            model="",
            backdrop="Black",
            sort="latest"
        )

    except Exception as error:
        print(
            "❌ Ошибка запроса истории продаж:"
        )
        print(error)
        return

    print(
        "TYPE:",
        type(sales)
    )

    print(
        "SALES COUNT:",
        len(sales)
        if isinstance(sales, list)
        else "UNKNOWN"
    )

    print("\nREAL SALES DATA:")

    if isinstance(sales, list):
        for sale in sales[:10]:
            print(sale)

    else:
        print(sales)


if __name__ == "__main__":
    main()