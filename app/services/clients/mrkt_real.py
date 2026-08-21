import asyncio

from TelegramGifts import TelegramGifts

from app.services.clients.base import BaseNFTClient


class MRKTRealClient(BaseNFTClient):

    def __init__(self):
        self.gifts = TelegramGifts(
            cache_mode="http",
            asset_mode="lazy"
        )

    async def get_nft_data(
        self,
        model,
        background=None
    ):
        return await self.get_collection_data(
            model
        )

    async def get_collection_data(
        self,
        model
    ):
        return await asyncio.to_thread(
            self._get_collection_data_sync,
            model
        )

    def _get_collection_data_sync(
        self,
        model
    ):
        try:
            price = self.gifts.get_upgraded_price(
                model,
                source="tgmrkt"
            )

        except Exception as error:
            print(
                f"❌ Ошибка MRKT dataset: {error}"
            )
            return None

        if price is None:
            print(
                f"❌ Нет MRKT цены для {model}"
            )
            return None

        return {
            "floor_price": price,
            "source": "tgmrkt"
        }