import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from bot.config.logging_config import logger
from bot.config.config import BOT_TOKEN
from bot.handlers import (
    start_router,
    quantity_router,
    contact_router,
    confirmation_router,
    cancel_router,
    admin_handler,      # /newpost - создание постов в канале
)


async def main():
    """Точка входа приложения"""
    logger.info('Запуск бота...')

    bot = Bot(token=BOT_TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Регистрация роутеров
    # Порядок важен: admin_handler должен быть раньше start_router
    dp.include_router(admin_handler)
    dp.include_router(start_router)
    dp.include_router(cancel_router)
    dp.include_router(quantity_router)
    dp.include_router(contact_router)
    dp.include_router(confirmation_router)

    # Запуск polling
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info('Бот остановлен')
