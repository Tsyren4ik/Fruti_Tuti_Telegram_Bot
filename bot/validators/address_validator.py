# Список стоп-слов для фильтрации
BAD_WORDS = [
    'хуй', 'хуе', 'хуя', 'хуи',
    'пизд', 'ебать', 'ебан', 'ебал',
    'блять', 'бля', 'сука', 'мудак',
    'залуп', 'шлюх', 'дерьм', 'гнид',
]


def normalize_text(text: str) -> str:
    """
    Нормализация текста:
    - Убирает лишние пробелы
    - Заменяет множественные пробелы на один
    """
    text = text.strip()
    while '  ' in text:
        text = text.replace('  ', ' ')
    return text


def contains_profanity(text: str) -> bool:
    """
    Проверяет наличие стоп-слов в тексте (регистронезависимо).
    """
    text_lower = text.lower()
    return any(word in text_lower for word in BAD_WORDS)


def validate_city(text: str) -> tuple[bool, str, str]:
    """
    Валидация города.
    
    Возвращает: (успех, нормализованное_значение, сообщение_об_ошибке)
    """
    import re

    text = normalize_text(text)

    if not text:
        return False, '', '❌ Поле не может быть пустым. Введите название города.'

    if contains_profanity(text):
        return False, '', '❌ Пожалуйста, используйте корректные выражения.'

    if len(text) < 2 or len(text) > 50:
        return False, '', '❌ Название города должно быть от 2 до 50 символов.\nПример: Москва'

    if not re.match(r'^[а-яА-ЯёЁa-zA-Z\s\-]{2,50}$', text):
        return False, '', '❌ Город должен содержать только буквы, пробелы и дефисы.\nПример: Москва, Санкт-Петербург'

    # Нормализуем: заглавные буквы
    normalized = text.title()
    return True, normalized, ''


def validate_street(text: str) -> tuple[bool, str, str]:
    """
    Валидация улицы.
    
    Возвращает: (успех, нормализованное_значение, сообщение_об_ошибке)
    """
    import re

    text = normalize_text(text)

    if not text:
        return False, '', '❌ Поле не может быть пустым. Введите название улицы.'

    if contains_profanity(text):
        return False, '', '❌ Пожалуйста, используйте корректные выражения.'

    if len(text) < 3 or len(text) > 100:
        return False, '', '❌ Название улицы должно быть от 3 до 100 символов.\nПример: Ленина, Тверская'

    if not re.match(r'^[а-яА-ЯёЁa-zA-Z\s\.\-]{3,100}$', text):
        return False, '', '❌ Улица должна содержать только буквы, пробелы, точки и дефисы.\nПример: ул. Ленина, проспект Мира'

    # Проверка что есть хотя бы одна буква
    if not any(c.isalpha() for c in text):
        return False, '', '❌ Введите корректное название улицы, а не только цифры.\nПример: Ленина'

    # Нормализуем: заглавные буквы
    normalized = text.title()
    return True, normalized, ''


def validate_house(text: str) -> tuple[bool, str, str]:
    """
    Валидация дома.
    
    Возвращает: (успех, нормализованное_значение, сообщение_об_ошибке)
    """
    import re

    text = normalize_text(text)

    if not text:
        return False, '', '❌ Поле не может быть пустым. Введите номер дома.'

    if contains_profanity(text):
        return False, '', '❌ Пожалуйста, используйте корректные выражения.'

    # Разрешаемые форматы:
    # 15, 15а, 15А, 10/1, 25-А, 123
    # 16 корпус 1, 16к1, 16к, 16 корп 1, 16 кор. 1
    if not re.match(
        r'^\d{1,4}'
        r'(?:[а-яА-ЯёЁ]?'
        r'(?:\s*(?:корпус|корп|кор\.|к)\s*\d{1,3})?'
        r'(?:[-/]\d{1,3})?)$',
        text,
        re.IGNORECASE
    ):
        return False, '', '❌ Формат дома: число или число+буква/корпус.\nПримеры: 15, 15а, 10/1, 25-А, 16 корпус 1, 16к1'

    return True, text, ''


def validate_entrance(text: str) -> tuple[bool, str, str]:
    """
    Валидация подъезда (опциональное поле).
    Если невалидно — автоматически ставит "нет".
    
    Возвращает: (успех, нормализованное_значение, сообщение_об_ошибке)
    """
    import re

    text = normalize_text(text).lower()

    if not text or text in ('нет', 'не', '-'):
        return True, 'нет', ''

    if re.match(r'^\d{1,2}$', text):
        num = int(text)
        if 1 <= num <= 99:
            return True, text, ''

    # Автоматически ставим "нет" при невалидном вводе
    return True, 'нет', ''


def validate_floor(text: str) -> tuple[bool, str, str]:
    """
    Валидация этажа (опциональное поле).
    Если невалидно — автоматически ставит "нет".
    
    Возвращает: (успех, нормализованное_значение, сообщение_об_ошибке)
    """
    import re

    text = normalize_text(text).lower()

    if not text or text in ('нет', 'не', '-'):
        return True, 'нет', ''

    if re.match(r'^\d{1,2}$', text):
        num = int(text)
        if 1 <= num <= 99:
            return True, text, ''

    # Автоматически ставим "нет" при невалидном вводе
    return True, 'нет', ''


def validate_apartment(text: str) -> tuple[bool, str, str]:
    """
    Валидация квартиры (обязательное поле).
    
    Возвращает: (успех, нормализованное_значение, сообщение_об_ошибке)
    """
    import re

    text = normalize_text(text).lower()

    if not text:
        return False, '', '❌ Поле не может быть пустым. Введите номер квартиры.'

    if contains_profanity(text):
        return False, '', '❌ Пожалуйста, используйте корректные выражения.'

    if text in ('нет', 'не', '-'):
        return False, '', '❌ Поле квартиры не может быть пустым.\nПример: 42, 15А'

    # Разрешаем число до 4 цифр или число+буква
    if not re.match(r'^\d{1,4}[а-яА-Я]?$', text):
        return False, '', '❌ Номер квартиры: число от 1 до 9999.\nПример: 42, 15А'

    return True, text, ''


def validate_intercom(text: str) -> tuple[bool, str, str]:
    """
    Валидация домофона (опциональное поле).
    Если невалидно — автоматически ставит "нет".
    
    Возвращает: (успех, нормализованное_значение, сообщение_об_ошибке)
    """
    import re

    text = normalize_text(text).lower()

    if not text or text in ('нет', 'не', '-'):
        return True, 'нет', ''

    if re.match(r'^\d{1,10}$', text):
        return True, text, ''

    # Автоматически ставим "нет" при невалидном вводе
    return True, 'нет', ''
