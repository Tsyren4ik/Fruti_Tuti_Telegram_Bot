import re

from aiogram import Router
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext

from bot.config.config import TEXTS, PRICE_PER_BOX
from bot.states.order_states import OrderState
from bot.services.delivery_service import validate_phone, calculate_delivery_type, get_delivery_text
from bot.validators import (
    validate_city,
    validate_street,
    validate_house,
    validate_entrance,
    validate_floor,
    validate_apartment,
    validate_intercom,
)

router = Router()


def get_cancel_keyboard() -> ReplyKeyboardMarkup:
    """Клавиатура только с кнопкой отмены"""
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text='❌ Отменить заказ')]],
        resize_keyboard=True
    )


@router.message(OrderState.waiting_for_name)
async def name_handler(message: Message, state: FSMContext):
    """Обработчик ввода имени"""
    if not message.text.strip():
        await message.answer(TEXTS['error_empty_field'])
        return

    await state.update_data(name=message.text.strip())
    await message.answer(
        TEXTS['phone_request'],
        reply_markup=ReplyKeyboardRemove(),
        parse_mode='HTML'
    )
    await state.set_state(OrderState.waiting_for_phone)


@router.message(OrderState.waiting_for_phone)
async def phone_handler(message: Message, state: FSMContext):
    """Обработчик ввода телефона с валидацией и автоформатированием"""
    if not message.text:
        return

    phone = message.text.strip()

    # Если нет цифр — не номер
    if not re.search(r'\d', phone):
        await message.answer(TEXTS['error_invalid_phone_format'])
        return

    is_valid, formatted_phone = validate_phone(phone)

    if not is_valid:
        await message.answer(TEXTS['error_invalid_phone_format'])
        return

    username = message.from_user.username or ''
    await state.update_data(phone=formatted_phone, username=username)
    await message.answer(TEXTS['address_request_city'], reply_markup=get_cancel_keyboard(), parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_city)


@router.message(OrderState.waiting_for_city)
async def city_handler(message: Message, state: FSMContext):
    """Обработчик ввода города"""
    is_valid, city, error = validate_city(message.text)

    if not is_valid:
        await message.answer(error)
        return

    await state.update_data(city=city)
    await message.answer(TEXTS['address_request_street'], parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_street)


@router.message(OrderState.waiting_for_street)
async def street_handler(message: Message, state: FSMContext):
    """Обработчик ввода улицы"""
    is_valid, street, error = validate_street(message.text)

    if not is_valid:
        await message.answer(error)
        return

    await state.update_data(street=street)
    await message.answer(TEXTS['address_request_building'], parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_building)


@router.message(OrderState.waiting_for_building)
async def building_handler(message: Message, state: FSMContext):
    """Обработчик ввода дома"""
    is_valid, house, error = validate_house(message.text)

    if not is_valid:
        await message.answer(error)
        return

    await state.update_data(building=house)
    await message.answer(TEXTS['address_request_entrance'], parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_entrance)


@router.message(OrderState.waiting_for_entrance)
async def entrance_handler(message: Message, state: FSMContext):
    """Обработчик ввода подъезда"""
    is_valid, entrance, error = validate_entrance(message.text)

    # Опциональное поле — всегда валидно, но может быть "нет"
    await state.update_data(entrance=entrance)
    await message.answer(TEXTS['address_request_floor'], parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_floor)


@router.message(OrderState.waiting_for_floor)
async def floor_handler(message: Message, state: FSMContext):
    """Обработчик ввода этажа"""
    is_valid, floor, error = validate_floor(message.text)

    # Опциональное поле — всегда валидно, но может быть "нет"
    await state.update_data(floor=floor)
    await message.answer(TEXTS['address_request_apartment'], parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_apartment)


@router.message(OrderState.waiting_for_apartment)
async def apartment_handler(message: Message, state: FSMContext):
    """Обработчик ввода квартиры"""
    is_valid, apartment, error = validate_apartment(message.text)

    if not is_valid:
        await message.answer(error)
        return

    await state.update_data(apartment=apartment)
    await message.answer(TEXTS['address_request_intercom'], parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_intercom)


@router.message(OrderState.waiting_for_intercom)
async def intercom_handler(message: Message, state: FSMContext):
    """Обработчик ввода домофона"""
    is_valid, intercom, error = validate_intercom(message.text)

    # Опциональное поле — всегда валидно, но может быть "нет"
    await state.update_data(intercom=intercom)
    await message.answer(TEXTS['address_request_gate'], parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_gate)


@router.message(OrderState.waiting_for_gate)
async def gate_handler(message: Message, state: FSMContext):
    """Обработчик ввода шлагбаума — сохранение и переход к подтверждению"""
    await state.update_data(gate=message.text.strip())

    data = await state.get_data()

    # Формируем полный адрес
    full_address = (
        f"{data.get('city', '')}, "
        f"{data.get('street', '')}, "
        f"д. {data.get('building', '')}, "
        f"подъезд {data.get('entrance', '')}, "
        f"этаж {data.get('floor', '')}, "
        f"кв. {data.get('apartment', '')}, "
        f"домофон {data.get('intercom', '')}, "
        f"шлагбаум {data.get('gate', '')}"
    )

    await state.update_data(address=full_address)

    # Теперь показываем подтверждение
    quantity = data['quantity']
    delivery_type = calculate_delivery_type(quantity)
    delivery_text = get_delivery_text(delivery_type)
    total_cost = quantity * PRICE_PER_BOX

    confirmation_keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='✅ Подтвердить заказ')],
            [KeyboardButton(text='✏️ Изменить данные')],
            [KeyboardButton(text='❌ Отменить заказ')]
        ],
        resize_keyboard=True
    )

    if delivery_type == 'free':
        confirmation_text = TEXTS['confirmation_free'].format(
            quantity,
            delivery_text,
            total_cost,
            data['name'],
            data['phone'],
            full_address
        )
    else:
        confirmation_text = TEXTS['confirmation_paid'].format(
            quantity,
            total_cost,
            data['name'],
            data['phone'],
            full_address
        )

    await message.answer(confirmation_text, reply_markup=confirmation_keyboard, parse_mode='HTML')
    await state.set_state(OrderState.waiting_for_confirmation)
