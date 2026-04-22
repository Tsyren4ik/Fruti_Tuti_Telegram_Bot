from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext

from bot.config.config import TEXTS
from bot.states.order_states import OrderState

router = Router()


@router.message(Command('start'))
async def cmd_start(message: Message, state: FSMContext):
    """Обработчик команды /start"""
    # Сбрасываем состояние при новом старте
    await state.clear()
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text='Оформить заказ', callback_data='start_order')]]
    )
    await message.answer(TEXTS['welcome'], reply_markup=keyboard, parse_mode='HTML')
