import json
from pathlib import Path
from datetime import datetime

HISTORY_FILE = Path("price_history.json")


def load_history():
    if not HISTORY_FILE.exists():
        return []

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)





def save_price(opportunity):
    history = load_history()

    if history:
        last = history[-1]

        same_opportunity = (
            last["model"] == opportunity["model"]
            and last["background"] == opportunity["background"]
            and last["buy_marketplace"] == opportunity["buy_marketplace"]
            and last["buy_price"] == opportunity["buy_price"]
            and last["sell_marketplace"] == opportunity["sell_marketplace"]
            and last["sell_price"] == opportunity["sell_price"]
        )

        if same_opportunity:
            return

    record = opportunity.copy()

    record["timestamp"] = datetime.now().isoformat(
        timespec="seconds"
    )

    history.append(record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            history,
            file,
            ensure_ascii=False,
            indent=4
        )


def get_history():
    return load_history()


def clear_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file)
def get_model_history(model, background):
    history = load_history()
    result = []
    for record in history:
     if (
         record["model"] == model
            and
         record["background"] == background
        ):
        result.append(record)
    return result
def get_last_price(model, background):
    history = load_history()
    history = get_model_history(model, background)

    if not history:
        return None

    return history[-1]
def calculate_price_change(old_record, new_record):
    return {
        "buy_change": (
            new_record["buy_price"]
            - old_record["buy_price"]
        ),
        "sell_change": (
            new_record["sell_price"]
            - old_record["sell_price"]
        ),
        "profit_change": (
            new_record["profit"]
            - old_record["profit"]
        ),
        "profit_percent_change": (
            new_record["profit_percent"]
            - old_record["profit_percent"]
        ),
    }
