from TelegramGifts import TelegramGifts


def main():
    gifts = TelegramGifts(
        cache_mode="http",
        asset_mode="lazy"
    )

    print("✅ TelegramGifts loaded")

    result = gifts.get_attribute_price(
        "mood_pack",
        "backdrops",
        "Black"
    )

    print("\nTYPE:")
    print(type(result))

    print("\nBLACK BACKDROP DATA:")
    print(result)


if __name__ == "__main__":
    main()