from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from bot.config.config import TEXTS, PRICE_PER_BOX
from bot.states.order_states import OrderState
from bot.services.delivery_service import validate_quantity

router = Router()


def get_quantity_keyboard() -> ReplyKeyboardMarkup:
    """Клавиатура только с кнопкой отмены"""
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text='❌ Отменить заказ')]],
        resize_keyboard=True
    )


@router.callback_query(F.data == 'start_order')
async def order_button_handler(callback: CallbackQuery, state: FSMContext):
    """Обработчик кнопки "Оформить заказ" """
    await callback.answer()
    await state.clear()
    await callback.message.answer(TEXTS['product_info'].format(PRICE_PER_BOX), parse_mode='HTML')
    await callback.message.answer(TEXTS['quantity_request'], reply_markup=get_quantity_keyboard(), parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_quantity)


@router.message(OrderState.waiting_for_quantity)
async def quantity_handler(message: Message, state: FSMContext):
    """Обработчик ввода количества ящиков"""
    # Игнорируем кнопку отмены — её обрабатывает cancel_handler
    if message.text == '❌ Отменить заказ':
        return
    
    is_valid, quantity = validate_quantity(message.text)
    
    if not is_valid:
        await message.answer(TEXTS['error_invalid_quantity'])
        return
    
    await state.update_data(quantity=quantity)
    await message.answer(TEXTS['name_request'], reply_markup=ReplyKeyboardRemove(), parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_name)
