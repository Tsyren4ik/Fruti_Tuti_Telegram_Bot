import os
from dotenv import load_dotenv

# Загрузка переменных окружения
load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
GOOGLE_CREDENTIALS = os.getenv('GOOGLE_CREDENTIALS')
GOOGLE_SPREADSHEET_ID = os.getenv('GOOGLE_SPREADSHEET_ID')
MANAGER_CHAT_ID = os.getenv('MANAGER_CHAT_ID')
PRICE_PER_BOX = int(os.getenv('PRICE_PER_BOX', 1500))

# Тексты сообщений
TEXTS = {
    'welcome': 'Добрый день! 👋🏻😊\n\nЯ <b>Frutti Tutti</b> бот. Помогу вам оформить заказ нашей свежей клубники 🍓.\n\nНажмите 👉🏻 <b>Оформить заказ</b>',
    'product_info': '🍓 Свежая клубника\n\n📦 <b>Вес:</b> 5 кг (1 ящик)\n💰 <b>Цена:</b> {} ₽ за ящик',
    'quantity_request': '<b>Сколько ящиков клубники вы желаете заказать?</b>\n\n🔹 <b>1–2 ящика:</b> Доставка осуществляется за отдельную плату 💸\n\n🔹 <b>3 и более ящиков:</b> Доставка предоставляется бесплатно 🎁',
    'name_request': '👤 <b>Введите ваше имя:</b>',
    'phone_request': '📞 <b>Введите ваш телефон:</b>\n\nФормат: 8 (916) 123-45-67',
    'address_request_city': '🏙️ <b>Город, посёлок:</b>',
    'address_request_street': '🛣️ <b>Улица:</b>',
    'address_request_building': '🏠 <b>Дом:</b>',
    'address_request_entrance': '🚪 <b>Подъезд:</b>\n<i>(если нет — напишите "нет")</i>',
    'address_request_floor': '🔼 <b>Этаж:</b>\n<i>(если нет — напишите "нет")</i>',
    'address_request_apartment': '🏢 <b>Квартира:</b>',
    'address_request_intercom': '🔑 <b>Домофон:</b>\n<i>(если нет — напишите "нет")</i>',
    'address_request_gate': '🚧 <b>Шлагбаум:</b>\n<i>(если нет — напишите "нет")</i>',
    'confirmation_free': '<i>📋 Проверьте данные заказа:</i>\n\n🍓 <b>Товар:</b> Клубника (ящик 5 кг)\n\n📦 <b>Количество:</b> {} шт.\n\n🚚 <b>Доставка:</b> {}\n\n💰 <b>Стоимость заказа:</b> {} ₽\n\n👤 <b>Имя:</b> {}\n\n📞 <b>Телефон:</b> {}\n\n📍 <b>Адрес доставки:</b> {}\n\n<i>⚠️ Подтверждаете заказ?</i>',
    'confirmation_paid': '<i>📋 Проверьте данные заказа:</i>\n\n🍓 <b>Товар:</b> Клубника (ящик 5 кг)\n\n📦 <b>Количество:</b> {} шт.\n\n🚚 <b>Доставка:</b> платная\nВ пределах МКАД: 650 ₽\nЗа МКАД: 500 ₽ + 30 ₽/км\n\n💰 <b>Стоимость заказа:</b> {} ₽ (без учёта доставки)\n\n👤 <b>Имя:</b> {}\n\n📞 <b>Телефон:</b> {}\n\n📍 <b>Адрес доставки:</b> {}\n\n<i>⚠️ Подтверждаете заказ?</i>',
    'order_success': '✅ Ваш заказ успешно оформлен! Менеджер свяжется с вами в ближайшее время.',
    'order_cancelled': '❌ Заказ отменён.',
    'free_delivery': 'бесплатная',
    'paid_delivery': 'платная',
    'error_invalid_quantity': '❌ Пожалуйста, введите число от 1 и более.',
    'error_invalid_phone_format': '❌ Введите корректный российский номер.\nПример: 8 (916) 123-45-67',
    'error_invalid_address': '❌ Пожалуйста, введите корректный адрес.',
    'error_empty_field': '❌ Поле не может быть пустым.',
}
