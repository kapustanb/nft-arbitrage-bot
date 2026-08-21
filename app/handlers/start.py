from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from app.services.greetings import get_welcome_text
from app.keyboards.menu import menu
router = Router()

text = get_welcome_text()

@router.message(Command("start"))
async def start_handler(message: Message):
  print("CHAT ID:", message.chat.id)
  await message.answer(
    text,
    reply_markup=menu
)
