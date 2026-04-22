"""Модуль для публикации постов в канале с inline-кнопкой 'Заказать'"""

from aiogram import Bot
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import time
import logging

logger = logging.getLogger(__name__)


async def publish_post_with_order_button(
    bot: Bot,
    channel_id: str,
    text: str,
    post_id: str = None
) -> tuple[bool, str]:
    """
    Публикует пост в канале с кнопкой 'Заказать'

    Args:
        bot: Экземпляр бота
        channel_id: ID канала (например, @your_channel или -1001234567890)
        text: Текст поста
        post_id: Уникальный ID поста (для отслеживания источника)

    Returns:
        tuple[bool, str]: (успех, ID поста или сообщение об ошибке)
    """

    # Генерируем ID поста если не указан
    if not post_id:
        post_id = f"post_{int(time.time())}"

    # Получаем username бота
    bot_me = await bot.me()

    # Создаём inline-кнопку со ссылкой на бота
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🛒 Заказать",
                url=f"https://t.me/{bot_me.username}?start=order_{post_id}"
            )
        ]
    ])
    
    try:
        # Публикуем пост
        await bot.send_message(
            chat_id=channel_id,
            text=text,
            reply_markup=keyboard,
            parse_mode="HTML"
        )
        
        logger.info(f"✅ Пост опубликован в канале: {post_id}")
        return True, post_id
        
    except Exception as e:
        logger.error(f"❌ Ошибка публикации поста: {e}")
        return False, str(e)


async def publish_photo_post_with_order_button(
    bot: Bot,
    channel_id: str,
    photo_path: str,
    caption: str,
    post_id: str = None
) -> tuple[bool, str]:
    """
    Публикует пост с фото и кнопкой 'Заказать'
    
    Args:
        bot: Экземпляр бота
        channel_id: ID канала
        photo_path: Путь к файлу фото
        caption: Подпись к фото
        post_id: Уникальный ID поста
        
    Returns:
        tuple[bool, str]: (успех, ID поста или сообщение об ошибке)
    """
    
    if not post_id:
        post_id = f"post_{int(time.time())}"

    # Получаем username бота
    bot_me = await bot.me()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🛒 Заказать",
                url=f"https://t.me/{bot_me.username}?start=order_{post_id}"
            )
        ]
    ])
    
    try:
        with open(photo_path, "rb") as photo:
            await bot.send_photo(
                chat_id=channel_id,
                photo=photo,
                caption=caption,
                reply_markup=keyboard,
                parse_mode="HTML"
            )
        
        logger.info(f"✅ Пост с фото опубликован: {post_id}")
        return True, post_id
        
    except Exception as e:
        logger.error(f"❌ Ошибка публикации поста с фото: {e}")
        return False, str(e)
