from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Router, F
from aiogram.types import CallbackQuery
from app.services.aboutext import get_about_text
from app.keyboards.aboutkey import about_keyboard
from app.services.greetings import get_welcome_text
from app.keyboards.menu import menu

welcome_text = get_welcome_text()
button = about_keyboard
abouttext = get_about_text()
router = Router()

@router.callback_query(F.data == "about")
async def about_callback(callback: CallbackQuery):
    await callback.message.edit_text(abouttext, reply_markup=button)

    await callback.answer()

@router.message(Command("about"))
async def about_handler(message: Message):
    await message.answer(text)