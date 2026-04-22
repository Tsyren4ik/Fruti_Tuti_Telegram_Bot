def calculate_delivery_type(quantity: int) -> str:
    """
    Расчёт типа доставки в зависимости от количества ящиков.
    
    1–2 ящика → платная доставка
    3+ ящика → бесплатная доставка
    """
    if quantity >= 3:
        return 'free'
    return 'paid'


def get_delivery_text(delivery_type: str) -> str:
    """Возвращает текст типа доставки для отображения"""
    from bot.config.config import TEXTS

    if delivery_type == 'free':
        return f"<u>Бесплатная</u> ❗"
    return f"<u>Платная</u> ❗"


def validate_quantity(value: str) -> tuple[bool, int | None]:
    """
    Валидация количества ящиков.
    
    Возвращает кортеж (успех, значение или None)
    """
    try:
        quantity = int(value)
        if quantity >= 1:
            return True, quantity
        return False, None
    except ValueError:
        return False, None


def validate_phone(phone: str) -> tuple[bool, str]:
    """
    Валидация и форматирование российского номера телефона.

    Возвращает кортеж (успех, отформатированный номер или пустая строка)
    """
    # Удаляем все нецифровые символы
    digits = ''.join(c for c in phone if c.isdigit())

    # Обрабатываем +7 как 8
    if len(digits) == 11 and digits.startswith('7'):
        digits = '8' + digits[1:]

    # Проверяем формат российского номера
    if len(digits) != 11 or not digits.startswith('8'):
        return False, ''

    # Форматируем: 8 (916) 123-45-67
    formatted = f'8 ({digits[1:4]}) {digits[4:7]}-{digits[7:9]}-{digits[9:11]}'
    return True, formatted


def validate_address(address: str) -> bool:
    """Валидация адреса (не пустой)"""
    return bool(address.strip())
