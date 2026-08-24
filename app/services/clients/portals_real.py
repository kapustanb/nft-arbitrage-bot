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


PREMIUM_BACKDROPS = {
    "black": "Black",
    "onyx_black": "Onyx Black",
    "gunmetal": "Gunmetal",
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

    def _build_depth_data(
        self,
        prices,
        listings_checked
    ):
        if not prices:
            return None

        prices = sorted(prices)

        floor_price = prices[0]

        second_price = (
            prices[1]
            if len(prices) >= 2
            else None
        )

        third_price = (
            prices[2]
            if len(prices) >= 3
            else None
        )

        if second_price is not None:

            gap_to_second = (
                second_price
                - floor_price
            )

            gap_to_second_percent = (
                gap_to_second
                / floor_price
                * 100
            )

        else:

            gap_to_second = None
            gap_to_second_percent = None

        return {
            "floor_price": floor_price,
            "second_price": second_price,
            "third_price": third_price,
            "top_prices": prices,
            "gap_to_second": gap_to_second,
            "gap_to_second_percent": (
                gap_to_second_percent
            ),
            "listings_checked": listings_checked,
            "source": "portals"
        }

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

    async def get_backdrop_group_data(
        self,
        model,
        group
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

        if group in PREMIUM_BACKDROPS:

            backdrop_name = (
                PREMIUM_BACKDROPS[group]
            )

            gifts = await self._search(
                gift_name=gift_name,
                backdrop=backdrop_name,
                sort="price_asc",
                limit=20
            )

            if not gifts:
                return None

            prices = [
                gift.price
                for gift in gifts
                if isinstance(
                    gift.price,
                    (int, float)
                )
            ]

            if not prices:
                return None

            return {
                "group": group,
                "backdrop": backdrop_name,
                "floor_price": min(prices),
                "listings_checked": len(gifts),
                "source": "portals"
            }

        if group == "regular":

            gifts = await self._search(
                gift_name=gift_name,
                sort="price_asc",
                limit=20
            )

            if not gifts:
                return None

            premium_names = set(
                PREMIUM_BACKDROPS.values()
            )

            regular_prices = []

            for gift in gifts:

                price = gift.price
                backdrop = gift.backdrop

                if not isinstance(
                    price,
                    (int, float)
                ):
                    continue

                if backdrop in premium_names:
                    continue

                regular_prices.append(
                    price
                )

            if not regular_prices:
                return None

            return {
                "group": "regular",
                "backdrop": "Regular",
                "floor_price": min(
                    regular_prices
                ),
                "listings_checked": len(
                    regular_prices
                ),
                "source": "portals"
            }

        print(
            f"❌ Неизвестная группа backdrop: "
            f"{group}"
        )

        return None

    async def get_market_depth(
        self,
        model,
        group,
        depth_limit=5
    ):
        gift_name = GIFT_NAMES.get(model)

        if gift_name is None:
            return None

        if not PORTALS_AUTH:
            return None

        if group in PREMIUM_BACKDROPS:

            backdrop_name = (
                PREMIUM_BACKDROPS[group]
            )

            gifts = await self._search(
                gift_name=gift_name,
                backdrop=backdrop_name,
                sort="price_asc",
                limit=max(
                    depth_limit,
                    10
                )
            )

            if not gifts:
                return None

            prices = [
                gift.price
                for gift in gifts
                if isinstance(
                    gift.price,
                    (int, float)
                )
            ]

            prices = prices[
                :depth_limit
            ]

            return self._build_depth_data(
                prices,
                len(gifts)
            )

        if group == "regular":

            gifts = await self._search(
                gift_name=gift_name,
                sort="price_asc",
                limit=20
            )

            if not gifts:
                return None

            premium_names = set(
                PREMIUM_BACKDROPS.values()
            )

            regular_prices = []

            for gift in gifts:

                price = gift.price
                backdrop = gift.backdrop

                if not isinstance(
                    price,
                    (int, float)
                ):
                    continue

                if backdrop in premium_names:
                    continue

                regular_prices.append(
                    price
                )

            regular_prices = (
                regular_prices[
                    :depth_limit
                ]
            )

            return self._build_depth_data(
                regular_prices,
                len(gifts)
            )

        return None