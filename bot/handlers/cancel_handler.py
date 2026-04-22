from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext

from bot.config.config import TEXTS
from bot.states.order_states import OrderState

router = Router()


def get_main_keyboard() -> InlineKeyboardMarkup:
    """Главная клавиатура с кнопкой "Оформить заказ" """
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text='Оформить заказ', callback_data='start_order')]]
    )


@router.message(F.text == '❌ Отменить заказ')
async def cancel_anytime_handler(message: Message, state: FSMContext):
    """Отмена заказа на любом этапе"""
    current_state = await state.get_state()
    if current_state:
        # Сначала убираем текущую клавиатуру
        await message.answer(TEXTS['order_cancelled'], reply_markup=ReplyKeyboardRemove(), parse_mode='HTML')
        # Затем показываем главную клавиатуру
        keyboard = get_main_keyboard()
        await message.answer('Нажмите кнопку, чтобы начать новый заказ:', reply_markup=keyboard, parse_mode='HTML')
        await state.clear()
