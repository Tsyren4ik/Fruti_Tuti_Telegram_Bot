from datetime import datetime

from aiogram import Router, F, Bot
from aiogram.types import Message, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext

from bot.config.config import TEXTS, MANAGER_CHAT_ID, PRICE_PER_BOX
from bot.states.order_states import OrderState
from bot.services.delivery_service import calculate_delivery_type, get_delivery_text
from bot.integrations.google_sheets import sheets_client

router = Router()


@router.message(OrderState.waiting_for_confirmation, F.text == '✅ Подтвердить заказ')
async def confirm_order_handler(message: Message, state: FSMContext, bot: Bot):
    """Обработчик подтверждения заказа"""
    # Защита от повторной отправки
    data = await state.get_data()
    if data.get('order_sent'):
        await message.answer('⏳ Заказ уже отправлен. Пожалуйста, дождитесь подтверждения.')
        return

    quantity = data['quantity']
    delivery_type = calculate_delivery_type(quantity)
    delivery_text = get_delivery_text(delivery_type)
    total_cost = quantity * PRICE_PER_BOX
    username = data.get('username', '')
    username_line = f'\nTelegram: @{username} ✈️' if username else ''

    # Формируем сообщение для менеджера
    manager_message = f"""<b>Новый заказ</b> 📦

<b>Имя:</b> {data['name']} 👤

<b>Телефон:</b> {data['phone']} 📞{username_line}

<b>Адрес:</b> {data['address']} 📍

<b>Товар:</b> Клубника (ящик 5 кг) 🍓

<b>Количество:</b> {quantity}

<b>Стоимость заказа:</b> {total_cost} ₽ 💰

<b>Доставка:</b> {delivery_text}"""

    # Отправляем менеджеру
    if MANAGER_CHAT_ID:
        try:
            await bot.send_message(MANAGER_CHAT_ID, manager_message, parse_mode='HTML')
        except Exception as e:
            pass  # Логирование ошибки отправки

    # Записываем в Google Sheets
    order_data = {
        'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
        'name': data['name'],
        'phone': data['phone'],
        'username': data.get('username', ''),
        'address': data['address'],
        'quantity': quantity,
        'delivery': delivery_text
    }
    sheets_client.add_order(order_data)

    # Помечаем заказ как отправленный
    await state.update_data(order_sent=True)

    # Сообщаем пользователю
    await message.answer(TEXTS['order_success'], reply_markup=ReplyKeyboardRemove())
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text='Оформить заказ', callback_data='start_order')]]
    )
    await message.answer('Нажмите кнопку, чтобы оформить новый заказ:', reply_markup=keyboard)
    await state.clear()


@router.message(OrderState.waiting_for_confirmation, F.text == '✏️ Изменить данные')
async def edit_data_handler(message: Message, state: FSMContext):
    """Обработчик кнопки "Изменить данные" — возврат к вводу количества"""
    await state.clear()
    from bot.handlers.quantity_handler import get_quantity_keyboard
    from bot.config.config import TEXTS, PRICE_PER_BOX
    await message.answer('Начнём заново.\n\n' + TEXTS['product_info'].format(PRICE_PER_BOX), parse_mode='HTML')
    await message.answer(TEXTS['quantity_request'], reply_markup=get_quantity_keyboard(), parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_quantity)


@router.message(OrderState.waiting_for_confirmation, F.text == '❌ Отменить заказ')
async def cancel_order_handler(message: Message, state: FSMContext):
    """Обработчик отмены заказа"""
    await message.answer(TEXTS['order_cancelled'], reply_markup=ReplyKeyboardRemove())
    await state.clear()
