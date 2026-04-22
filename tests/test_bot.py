"""
Тесты для Telegram-бота Tuti Fruti
Проверка бизнес-логики и валидации
"""

import pytest
from bot.services.delivery_service import (
    calculate_delivery_type,
    get_delivery_text,
    validate_quantity,
    validate_phone,
    validate_address,
)


class TestDeliveryService:
    """Тесты бизнес-логики"""

    def test_calculate_delivery_type_paid_1_box(self):
        """1 ящик → платная доставка"""
        assert calculate_delivery_type(1) == 'paid'

    def test_calculate_delivery_type_paid_2_boxes(self):
        """2 ящика → платная доставка"""
        assert calculate_delivery_type(2) == 'paid'

    def test_calculate_delivery_type_free_3_boxes(self):
        """3 ящика → бесплатная доставка"""
        assert calculate_delivery_type(3) == 'free'

    def test_calculate_delivery_type_free_5_boxes(self):
        """5 ящиков → бесплатная доставка"""
        assert calculate_delivery_type(5) == 'free'

    def test_calculate_delivery_type_free_10_boxes(self):
        """10 ящиков → бесплатная доставка"""
        assert calculate_delivery_type(10) == 'free'

    def test_get_delivery_text_free(self):
        """Текст бесплатной доставки"""
        result = get_delivery_text('free')
        assert 'Бесплатная' in result

    def test_get_delivery_text_paid(self):
        """Текст платной доставки"""
        result = get_delivery_text('paid')
        assert 'Платная' in result

    def test_validate_quantity_valid(self):
        """Валидное количество"""
        is_valid, quantity = validate_quantity('5')
        assert is_valid is True
        assert quantity == 5

    def test_validate_quantity_min(self):
        """Минимальное количество (1)"""
        is_valid, quantity = validate_quantity('1')
        assert is_valid is True
        assert quantity == 1

    def test_validate_quantity_invalid_zero(self):
        """Невалидное количество (0)"""
        is_valid, quantity = validate_quantity('0')
        assert is_valid is False
        assert quantity is None

    def test_validate_quantity_invalid_negative(self):
        """Невалидное количество (-1)"""
        is_valid, quantity = validate_quantity('-1')
        assert is_valid is False
        assert quantity is None

    def test_validate_quantity_invalid_text(self):
        """Невалидное количество (текст)"""
        is_valid, quantity = validate_quantity('abc')
        assert is_valid is False
        assert quantity is None

    def test_validate_quantity_invalid_float(self):
        """Невалидное количество (дробное)"""
        is_valid, quantity = validate_quantity('2.5')
        assert is_valid is False
        assert quantity is None

    def test_validate_phone_valid(self):
        """Валидный телефон"""
        is_valid, formatted = validate_phone('+7 999 123-45-67')
        assert is_valid is True
        assert '8 (999) 123-45-67' == formatted

    def test_validate_phone_empty(self):
        """Пустой телефон"""
        is_valid, formatted = validate_phone('')
        assert is_valid is False
        assert formatted == ''

    def test_validate_address_valid(self):
        """Валидный адрес"""
        assert validate_address('ул. Ленина, д. 1, кв. 1') is True

    def test_validate_address_empty(self):
        """Пустой адрес"""
        assert validate_address('') is False
        assert validate_address('   ') is False


if __name__ == '__main__':
    pytest.main(['-v', __file__])
