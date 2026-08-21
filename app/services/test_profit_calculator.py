from app.services.profit_calculator import calculate_profit


result = calculate_profit(
    buy_price=195,
    sell_price=210,
    buy_fee_percent=1,
    sell_fee_percent=2
)

print("РЕЗУЛЬТАТ РАСЧЁТА:")
print(result)

print()
print("Прибыль:", result["profit"], "TON")
print("Доходность:", result["profit_percent"], "%")