from aiogram.fsm.state import State, StatesGroup


class OrderState(StatesGroup):
    """FSM состояния для сценария заказа"""
    waiting_for_quantity = State()
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_city = State()
    waiting_for_street = State()
    waiting_for_building = State()
    waiting_for_entrance = State()
    waiting_for_floor = State()
    waiting_for_apartment = State()
    waiting_for_intercom = State()
    waiting_for_gate = State()
    waiting_for_confirmation = State()
