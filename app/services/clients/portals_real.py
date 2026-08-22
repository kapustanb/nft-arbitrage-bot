import asyncio
import time

import aportalsmp as portals

from app.config import PORTALS_AUTH
from app.services.clients.base import BaseNFTClient


GIFT_NAMES = {
    "mood_pack": "Mood Pack",
    "durov_cap": "Durov's Cap",
    "plush_pepe": "Plush Pepe",
    "snoop_dogg": "Snoop Dogg",
}


class PortalsRealClient(BaseNFTClient):

    def __init__(self):
        self._request_lock = asyncio.Lock()
        self._last_request_time = 0.0
        self._min_request_interval = 3.0

    async def _wait_for_rate_limit(self):
        async with self._request_lock:

            now = time.monotonic()

            elapsed = (
                now - self._last_request_time
            )

            remaining = (
                self._min_request_interval
                - elapsed
            )

            if remaining > 0:
                print(
                    f"⏳ Portals rate limit: "
                    f"жду {remaining:.1f} сек."
                )

                await asyncio.sleep(
                    remaining
                )

            self._last_request_time = (
                time.monotonic()
            )

    async def _search(
        self,
        **kwargs
    ):
        await self._wait_for_rate_limit()

        try:
            return await portals.search(
                authData=PORTALS_AUTH,
                **kwargs
            )

        except Exception as error:

            if "429" in str(error):
                print(
                    "⚠️ Portals вернул 429. "
                    "Жду 5 секунд..."
                )

                await asyncio.sleep(5)

                await self._wait_for_rate_limit()

                try:
                    return await portals.search(
                        authData=PORTALS_AUTH,
                        **kwargs
                    )

                except Exception as retry_error:
                    print(
                        f"❌ Portals retry failed: "
                        f"{retry_error}"
                    )

                    return None

            print(
                f"❌ Ошибка Portals: {error}"
            )

            return None

    async def get_nft_data(
        self,
        model,
        background
    ):
        gift_name = GIFT_NAMES.get(model)

        if gift_name is None:
            print(
                f"❌ Неизвестный подарок "
                f"Portals: {model}"
            )
            return None

        if not PORTALS_AUTH:
            print(
                "❌ PORTALS_AUTH не найден"
            )
            return None

        background_name = (
            background
            .replace("_", " ")
            .title()
        )

        gifts = await self._search(
            gift_name=gift_name,
            backdrop=background_name,
            sort="price_asc",
            limit=1
        )

        if not gifts:
            print(
                f"❌ Нет Portals листингов: "
                f"{gift_name} / "
                f"{background_name}"
            )

            return None

        gift = gifts[0]

        return {
            "floor_price": gift.price,
            "sales_7d": None
        }

    async def get_collection_data(
        self,
        model
    ):
        gift_name = GIFT_NAMES.get(model)

        if gift_name is None:
            print(
                f"❌ Неизвестный подарок "
                f"Portals: {model}"
            )
            return None

        if not PORTALS_AUTH:
            print(
                "❌ PORTALS_AUTH не найден"
            )
            return None

        gifts = await self._search(
            gift_name=gift_name,
            sort="price_asc",
            limit=1
        )

        if not gifts:
            print(
                f"❌ Нет Portals листингов: "
                f"{gift_name}"
            )

            return None

        gift = gifts[0]

        return {
            "floor_price": gift.price,
            "source": "portals"
        }