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

    def _get_nft_data_sync(
        self,
        model,
        background
    ):
        gift_name = GIFT_NAMES.get(model)

        if gift_name is None:
            print(
                f"❌ Неизвестный подарок Tonnel: {model}"
            )
            return None

        background_name = (
            background
            .replace("_", " ")
            .title()
        )

        headers = {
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

        filter_data = {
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
            "backdrop": {
                "$regex": (
                    f"^{background_name} \\("
                )
            },
            "asset": "TON"
        }

        sort_data = {
            "price": 1,
            "gift_id": -1
        }

        payload = {
            "page": 1,
            "limit": 30,
            "sort": json.dumps(sort_data),
            "filter": json.dumps(filter_data),
            "price_range": None,
            "user_auth": ""
        }

        try:
            response = requests.post(
                TONNEL_URL,
                headers=headers,
                json=payload,
                impersonate="chrome",
                timeout=15
            )

        except Exception as error:
            print(
                f"❌ Ошибка Tonnel: {error}"
            )
            return None

        print(
            "TONNEL REAL STATUS:",
            response.status_code
        )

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

        if not data:
            print(
                f"❌ Нет листингов: "
                f"{gift_name} / {background_name}"
            )
            return None

        prices = [
            gift["price"]
            for gift in data
            if isinstance(
                gift.get("price"),
                (int, float)
            )
        ]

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
                f"❌ Неизвестный подарок Tonnel: {model}"
            )
            return None

        headers = {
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

        filter_data = {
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

        sort_data = {
            "price": 1,
            "gift_id": -1
        }

        payload = {
            "page": 1,
            "limit": 30,
            "sort": json.dumps(sort_data),
            "filter": json.dumps(filter_data),
            "price_range": None,
            "user_auth": ""
        }

        try:
            response = requests.post(
                TONNEL_URL,
                headers=headers,
                json=payload,
                impersonate="chrome",
                timeout=15
            )

        except Exception as error:
            print(
                f"❌ Ошибка Tonnel: {error}"
            )
            return None

        print(
            "TONNEL COLLECTION STATUS:",
            response.status_code
        )

        if response.status_code != 200:
            print(
                f"❌ Tonnel HTTP "
                f"{response.status_code}"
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

        if not data:
            print(
                f"❌ Нет листингов Tonnel: "
                f"{gift_name}"
            )
            return None

        prices = [
            gift["price"]
            for gift in data
            if isinstance(
                gift.get("price"),
                (int, float)
            )
        ]

        if not prices:
            print(
                "❌ В листингах нет цены"
            )
            return None

        floor_price = min(prices)

        return {
            "floor_price": floor_price,
            "source": "tonnel"
        }