import asyncio

from app.config import MOCK_API_URL
from app.services.clients.http_client import HTTPClient
from app.services.clients.portals import PortalsClient
from app.services.clients.tonnel import TonnelClient
from app.services.clients.mrkt import MRKTClient


async def get_api_data(model, background):
    print(
        "Получаем данные из API:",
        model,
        background
    )

    http_client = HTTPClient()

    # Общие данные NFT
    general_data = await http_client.get(
        MOCK_API_URL,
        params={
            "model": model,
            "background": background
        }
    )

    if not general_data:
        print(
            "❌ Не удалось получить общие данные NFT"
        )
        return None

    print(
        "GENERAL DATA:",
        general_data
    )

    # Создаём клиентов маркетплейсов
    portals_client = PortalsClient()
    tonnel_client = TonnelClient()
    mrkt_client = MRKTClient()

    # Получаем данные трёх маркетплейсов параллельно
    (
        portals_data,
        tonnel_data,
        mrkt_data,
    ) = await asyncio.gather(
        portals_client.get_nft_data(
            model,
            background
        ),
        tonnel_client.get_nft_data(
            model,
            background
        ),
        mrkt_client.get_nft_data(
            model,
            background
        ),
    )

    if not portals_data:
        print("⚠️ Portals недоступен")

    if not tonnel_data:
        print("⚠️ Tonnel недоступен")

    if not mrkt_data:
        print("⚠️ MRKT недоступен")

    final_data = {
        "portals": portals_data,
        "tonnel": tonnel_data,
        "mrkt": mrkt_data,
        "last_sale": general_data["last_sale"],
        "model_price": general_data["model_price"],
        "background_price": general_data["background_price"],
        "buy_price": general_data["buy_price"]
    }

    print(
        "FINAL NFT DATA:",
        final_data
    )

    return final_data


async def get_nft_data(model, background):
    return await get_api_data(
        model,
        background
    )


if __name__ == "__main__":
    result = asyncio.run(
        get_nft_data(
            "mood_pack",
            "black"
        )
    )

    print(
        "\nРЕЗУЛЬТАТ NFT API:"
    )
    print(result)