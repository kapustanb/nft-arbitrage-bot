from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Router, F
from aiogram.types import CallbackQuery
from app.services.helptext import get_help_text
from app.keyboards.helpkey import help_keyboard
from app.keyboards.menu import menu

router = Router()
helptext = get_help_text()
button = help_keyboard

@router.callback_query(F.data == "help")
async def about_callback(callback: CallbackQuery):
    await callback.message.edit_text(helptext, reply_markup=button)

    await callback.answer()

@router.message(Command("help"))
async def help_handler(message:Message):
    await message.answer("Это раздел помощи, обращайтесь сюда если возникнут проблемы")