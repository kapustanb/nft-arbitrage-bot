import asyncio
import json

from curl_cffi import requests

from app.services.clients.base import BaseNFTClient


TONNEL_URL = "https://gifts2.tonnel.network/api/pageGifts"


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


class TonnelRealClient(BaseNFTClient):

    async def get_nft_data(
        self,
        model,
        background
    ):
        return await asyncio.to_thread(
            self._get_nft_data_sync,
            model,
            background
        )

    async def get_collection_data(
        self,
        model
    ):
        return await asyncio.to_thread(
            self._get_collection_data_sync,
            model
        )

    async def get_backdrop_group_data(
        self,
        model,
        group
    ):
        return await asyncio.to_thread(
            self._get_backdrop_group_data_sync,
            model,
            group
        )

    async def get_market_depth(
        self,
        model,
        group,
        depth_limit=5
    ):
        return await asyncio.to_thread(
            self._get_market_depth_sync,
            model,
            group,
            depth_limit
        )

    def _get_headers(self):
        return {
            "accept": "*/*",
            "content-type": "application/json",
            "origin": "https://marketplace.tonnel.network",
            "referer": "https://marketplace.tonnel.network/",
            "user-agent": (
                "Mozilla/5.0 "
                "(Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/137.0.0.0 Safari/537.36"
            ),
        }

    def _get_base_filter(
        self,
        gift_name
    ):
        return {
            "price": {
                "$exists": True
            },
            "refunded": {
                "$ne": True
            },
            "buyer": {
                "$exists": False
            },
            "export_at": {
                "$exists": True
            },
            "gift_name": gift_name,
            "asset": "TON"
        }

    def _request_tonnel(
        self,
        filter_data,
        limit=30
    ):
        sort_data = {
            "price": 1,
            "gift_id": -1
        }

        payload = {
            "page": 1,
            "limit": limit,
            "sort": json.dumps(
                sort_data
            ),
            "filter": json.dumps(
                filter_data
            ),
            "price_range": None,
            "user_auth": ""
        }

        try:
            response = requests.post(
                TONNEL_URL,
                headers=self._get_headers(),
                json=payload,
                impersonate="chrome",
                timeout=15
            )

        except Exception as error:
            print(
                f"❌ Ошибка Tonnel: {error}"
            )
            return None

        if response.status_code != 200:
            print(
                f"❌ Tonnel HTTP "
                f"{response.status_code}"
            )

            print(
                "RESPONSE:",
                response.text[:300]
            )

            return None

        try:
            data = response.json()

        except ValueError:
            print(
                "❌ Tonnel вернул не JSON"
            )
            return None

        if not isinstance(data, list):
            print(
                "❌ Неожиданный ответ Tonnel"
            )
            return None

        return data

    def _extract_prices(
        self,
        data
    ):
        return [
            gift["price"]
            for gift in data
            if isinstance(
                gift.get("price"),
                (int, float)
            )
        ]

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
            "source": "tonnel"
        }

    def _get_nft_data_sync(
        self,
        model,
        background
    ):
        gift_name = GIFT_NAMES.get(model)

        if gift_name is None:
            print(
                f"❌ Неизвестный подарок "
                f"Tonnel: {model}"
            )
            return None

        background_name = (
            background
            .replace("_", " ")
            .title()
        )

        filter_data = self._get_base_filter(
            gift_name
        )

        filter_data["backdrop"] = {
            "$regex": (
                f"^{background_name} \\("
            )
        }

        data = self._request_tonnel(
            filter_data
        )

        if not data:
            print(
                f"❌ Нет листингов: "
                f"{gift_name} / {background_name}"
            )
            return None

        prices = self._extract_prices(
            data
        )

        if not prices:
            print(
                "❌ В листингах нет цены"
            )
            return None

        floor_price = min(prices)

        active_listings = len(data)

        if active_listings <= 2:
            listing_depth = "sparse"

        elif active_listings <= 10:
            listing_depth = "moderate"

        else:
            listing_depth = "dense"

        return {
            "floor_price": floor_price,
            "active_listings": active_listings,
            "listing_depth": listing_depth,
            "sales_7d": None
        }

    def _get_collection_data_sync(
        self,
        model
    ):
        gift_name = GIFT_NAMES.get(model)

        if gift_name is None:
            print(
                f"❌ Неизвестный подарок "
                f"Tonnel: {model}"
            )
            return None

        filter_data = self._get_base_filter(
            gift_name
        )

        data = self._request_tonnel(
            filter_data
        )

        if not data:
            print(
                f"❌ Нет листингов Tonnel: "
                f"{gift_name}"
            )
            return None

        prices = self._extract_prices(
            data
        )

        if not prices:
            return None

        return {
            "floor_price": min(prices),
            "source": "tonnel"
        }

    def _get_backdrop_group_data_sync(
        self,
        model,
        group
    ):
        gift_name = GIFT_NAMES.get(model)

        if gift_name is None:
            print(
                f"❌ Неизвестный подарок "
                f"Tonnel: {model}"
            )
            return None

        filter_data = self._get_base_filter(
            gift_name
        )

        if group in PREMIUM_BACKDROPS:

            backdrop_name = (
                PREMIUM_BACKDROPS[group]
            )

            filter_data["backdrop"] = {
                "$regex": (
                    f"^{backdrop_name} \\("
                )
            }

            data = self._request_tonnel(
                filter_data
            )

            if not data:
                return None

            prices = self._extract_prices(
                data
            )

            if not prices:
                return None

            return {
                "group": group,
                "backdrop": backdrop_name,
                "floor_price": min(prices),
                "listings_checked": len(data),
                "source": "tonnel"
            }

        if group == "regular":

            data = self._request_tonnel(
                filter_data
            )

            if not data:
                return None

            premium_names = set(
                PREMIUM_BACKDROPS.values()
            )

            regular_prices = []

            for gift in data:

                price = gift.get("price")
                backdrop = gift.get(
                    "backdrop"
                )

                if not isinstance(
                    price,
                    (int, float)
                ):
                    continue

                if not backdrop:
                    continue

                backdrop_name = (
                    backdrop.split(" (")[0]
                )

                if (
                    backdrop_name
                    in premium_names
                ):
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
                "source": "tonnel"
            }

        print(
            f"❌ Неизвестная группа backdrop: "
            f"{group}"
        )

        return None

    def _get_market_depth_sync(
        self,
        model,
        group,
        depth_limit
    ):
        gift_name = GIFT_NAMES.get(model)

        if gift_name is None:
            return None

        filter_data = self._get_base_filter(
            gift_name
        )

        if group in PREMIUM_BACKDROPS:

            backdrop_name = (
                PREMIUM_BACKDROPS[group]
            )

            filter_data["backdrop"] = {
                "$regex": (
                    f"^{backdrop_name} \\("
                )
            }

            data = self._request_tonnel(
                filter_data,
                limit=max(
                    depth_limit,
                    10
                )
            )

            if not data:
                return None

            prices = self._extract_prices(
                data
            )

            prices = prices[
                :depth_limit
            ]

            return self._build_depth_data(
                prices,
                len(data)
            )

        if group == "regular":

            data = self._request_tonnel(
                filter_data,
                limit=30
            )

            if not data:
                return None

            premium_names = set(
                PREMIUM_BACKDROPS.values()
            )

            regular_prices = []

            for gift in data:

                price = gift.get(
                    "price"
                )

                backdrop = gift.get(
                    "backdrop"
                )

                if not isinstance(
                    price,
                    (int, float)
                ):
                    continue

                if not backdrop:
                    continue

                backdrop_name = (
                    backdrop.split(" (")[0]
                )

                if (
                    backdrop_name
                    in premium_names
                ):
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
                len(data)
            )

        return None