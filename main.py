import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from app.config import BOT_TOKEN

from app.handlers.start import (
    router as start_router
)
from app.handlers.help import (
    router as help_router
)
from app.handlers.ping import (
    router as ping_router
)
from app.handlers.about import (
    router as about_router
)
from app.handlers.navigation import (
    router as navigation_router
)
from app.handlers.analyze import (
    router as analyze_router
)
from app.handlers.real_market import (
    router as real_market_router
)
from app.handlers.backdrop_scanner import (
    router as backdrop_scanner_router
)


bot = Bot(
    token=BOT_TOKEN
)

dp = Dispatcher(
    storage=MemoryStorage()
)


dp.include_router(
    about_router
)

dp.include_router(
    start_router
)

dp.include_router(
    help_router
)

dp.include_router(
    ping_router
)

dp.include_router(
    navigation_router
)

dp.include_router(
    analyze_router
)

dp.include_router(
    real_market_router
)

dp.include_router(
    backdrop_scanner_router
)


async def main():
    await dp.start_polling(
        bot
    )


if __name__ == "__main__":
    asyncio.run(main())