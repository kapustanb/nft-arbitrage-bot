import asyncio

import aportalsmp as portals

from app.config import PORTALS_AUTH


async def main():

    if not PORTALS_AUTH:
        print("❌ PORTALS_AUTH не найден в .env")
        return

    print("✅ PORTALS AUTH LOADED")

    try:
        gifts = await portals.search(
            gift_name="Mood Pack",
            sort="price_asc",
            limit=5,
            authData=PORTALS_AUTH
        )

    except Exception as error:
        print("❌ Ошибка Portals:")
        print(error)
        return

    print(
        f"🎁 Найдено листингов: {len(gifts)}"
    )

    if not gifts:
        print("❌ Mood Pack не найден")
        return

    print("\n🔎 САМЫЙ ДЕШЁВЫЙ MOOD PACK:")

    gift = gifts[0]

    print("Name:", gift.name)
    print("Model:", gift.model)
    print("Backdrop:", gift.backdrop)
    print("Price:", gift.price)


if __name__ == "__main__":
    asyncio.run(main())