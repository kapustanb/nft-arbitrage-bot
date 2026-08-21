from aiogram import Router, F
from app.keyboards.menu import menu
from aiogram.types import CallbackQuery
from aiogram.types import Message
from app.services.greetings import get_welcome_text

router = Router()
welcome_text = get_welcome_text()

@router.callback_query(F.data == "back_to_menu")
async def about_backtomenu(callback: CallbackQuery):
    await callback.message.edit_text(welcome_text, reply_markup=menu)
    await callback.answer()