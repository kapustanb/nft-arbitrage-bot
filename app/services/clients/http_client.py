import asyncio
import aiohttp


class HTTPClient:

    async def get(
        self,
        url,
        params=None,
        retries=3,
        timeout=5
    ):
        for attempt in range(1, retries + 1):

            try:
                client_timeout = aiohttp.ClientTimeout(
                    total=timeout
                )

                async with aiohttp.ClientSession(
                    timeout=client_timeout
                ) as session:

                    async with session.get(
                        url,
                        params=params
                    ) as response:

                        print("STATUS:", response.status)
                        print("URL:", response.url)

                        if response.status == 200:
                            return await response.json()

                        if response.status in (500, 502, 503, 504):
                            print(
                                f"⚠️ Временная ошибка {response.status}"
                            )

                            if attempt < retries:
                                print(
                                    f"🔄 Повторная попытка "
                                    f"{attempt + 1}/{retries}"
                                )
                                await asyncio.sleep(1)
                                continue

                            print("❌ Все попытки исчерпаны")
                            return None

                        if response.status == 400:
                            print("❌ Неверный запрос")
                            return None

                        if response.status == 404:
                            print("❌ NFT не найден")
                            return None

                        print(
                            f"❌ Неизвестная HTTP ошибка: "
                            f"{response.status}"
                        )
                        return None

            except asyncio.TimeoutError:

                print(
                    f"⏱️ Таймаут запроса "
                    f"(попытка {attempt}/{retries})"
                )

                if attempt < retries:
                    print(
                        f"🔄 Повторная попытка "
                        f"{attempt + 1}/{retries}"
                    )
                    await asyncio.sleep(1)
                    continue

                print("❌ Все попытки исчерпаны")
                return None

            except aiohttp.ClientError as error:

                print(
                    f"❌ Ошибка соединения: {error}"
                )

                if attempt < retries:
                    print(
                        f"🔄 Повторная попытка "
                        f"{attempt + 1}/{retries}"
                    )
                    await asyncio.sleep(1)
                    continue

                print("❌ Все попытки исчерпаны")
                return None

        return None