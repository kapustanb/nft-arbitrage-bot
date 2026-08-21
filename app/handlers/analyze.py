from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext

from app.keyboards.nft_models import modelsmenu
from app.keyboards.nft_backgrounds import backgrounds_menu
from app.states.nft_analysis import NFTAnalysis
from app.services.nft_analyzer import (
    analyze_nft,
    get_best_arbitrage,
)


router = Router()


@router.callback_query(F.data == "analyze_nft")
async def analyze_callback(
    callback: CallbackQuery,
    state: FSMContext
):
    await state.set_state(
        NFTAnalysis.choosing_model
    )

    await callback.message.edit_text(
        "Выберите модель NFT:",
        reply_markup=modelsmenu
    )

    await callback.answer()


@router.callback_query(F.data == "find_arbitrage")
async def find_arbitrage_callback(
    callback: CallbackQuery
):
    await callback.message.edit_text(
        "🔎 Ищу лучшие арбитражные возможности..."
    )

    result = await get_best_arbitrage()

    if not result:
        await callback.message.edit_text(
            "❌ Хороших арбитражных возможностей не найдено."
        )
        await callback.answer()
        return

    text = (
        "💰 ЛУЧШАЯ АРБИТРАЖНАЯ ВОЗМОЖНОСТЬ\n\n"
        f"🎁 {result['model']}\n"
        f"🎨 {result['background']}\n\n"
        f"🟢 Купить: "
        f"{result['buy_marketplace']} — "
        f"{result['buy_price']} TON\n\n"
        f"🔴 Продать: "
        f"{result['sell_marketplace']} — "
        f"{result['sell_price']} TON\n\n"
        f"💵 Чистая прибыль: "
        f"{result['profit']:.2f} TON\n"
        f"📈 Доходность: "
        f"{result['profit_percent']:.2f}%"
    )

    await callback.message.edit_text(text)
    await callback.answer()


@router.callback_query(
    NFTAnalysis.choosing_model,
    F.data.startswith("model_")
)
async def model_callback(
    callback: CallbackQuery,
    state: FSMContext
):
    model = callback.data.removeprefix(
        "model_"
    )

    await state.update_data(
        model=model
    )

    await state.set_state(
        NFTAnalysis.choosing_background
    )

    await callback.message.edit_text(
        f"🎁 Модель: {model}\n\n"
        "Выберите фон:",
        reply_markup=backgrounds_menu
    )

    await callback.answer()


@router.callback_query(
    NFTAnalysis.choosing_background,
    F.data.startswith("background_")
)
async def background_callback(
    callback: CallbackQuery,
    state: FSMContext
):
    background = callback.data.removeprefix(
        "background_"
    )

    data = await state.get_data()

    model = data["model"]

    await callback.message.edit_text(
        "🔎 Анализирую NFT..."
    )

    results = await analyze_nft(
        model,
        background
    )

    if not results:
        await callback.message.edit_text(
            "❌ Для этой модели и фона "
            "подходящих арбитражных "
            "возможностей не найдено."
        )

        await callback.answer()
        await state.clear()
        return

    best = max(
        results,
        key=lambda result:
        result["profit_percent"]
    )

    text = (
        "📊 АНАЛИЗ NFT\n\n"
        f"🎁 {model}\n"
        f"🎨 {background}\n\n"
        f"🟢 Купить: "
        f"{best['buy_marketplace']} — "
        f"{best['buy_price']} TON\n\n"
        f"🔴 Продать: "
        f"{best['sell_marketplace']} — "
        f"{best['sell_price']} TON\n\n"
        f"💵 Чистая прибыль: "
        f"{best['profit']:.2f} TON\n"
        f"📈 Доходность: "
        f"{best['profit_percent']:.2f}%"
    )

    await callback.message.edit_text(text)

    await callback.answer()
    await state.clear()