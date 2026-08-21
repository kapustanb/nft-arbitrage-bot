def calculate_profit(
    buy_price,
    sell_price,
    buy_fee_percent=0,
    sell_fee_percent=0
):
    buy_fee = buy_price * buy_fee_percent / 100
    sell_fee = sell_price * sell_fee_percent / 100

    total_cost = buy_price + buy_fee
    total_revenue = sell_price - sell_fee

    profit = total_revenue - total_cost

    profit_percent = (
        profit / total_cost * 100
        if total_cost > 0
        else 0
    )

    return {
        "buy_price": buy_price,
        "sell_price": sell_price,
        "buy_fee": buy_fee,
        "sell_fee": sell_fee,
        "profit": profit,
        "profit_percent": profit_percent
    }