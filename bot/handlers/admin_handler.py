"""Обработчик команды /newpost для создания постов в канале"""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import os

from bot.channel_poster import publish_post_with_order_button
from bot.config.config import GOOGLE_SPREADSHEET_ID  # Импортируем для проверки загрузки конфига

# Загружаем переменные окружения
from dotenv import load_dotenv
load_dotenv()

router = Router()

# ID канала для публикации постов
CHANNEL_ID = os.getenv("CHANNEL_ID")

# ID клиента (кто может создавать посты) - опционально
CLIENT_ID = os.getenv("CLIENT_ID")


# Состояния для создания поста (уровень 1 - базовый)
class PostCreation(StatesGroup):
    entering_text = State()
    confirming = State()


@router.message(Command("newpost"))
async def cmd_newpost(message: Message, state: FSMContext):
    """Начало создания поста - запрос текста"""
    
    # Проверка прав (опционально - раскомментируйте если нужно)
    # if CLIENT_ID and message.from_user.id != int(CLIENT_ID):
    #     await message.answer("❌ У вас нет прав для создания постов")
    #     return
    
    await message.answer(
        "📝 <b>Создание нового поста в канале</b>\n\n"
        "✏️ Введите текст поста:\n\n"
        "<i>Поддерживается HTML разметка:\n"
        "&lt;b&gt;жирный&lt;/b&gt;\n"
        "&lt;i&gt;курсив&lt;/i&gt;</i>",
        parse_mode="HTML"
    )
    
    await state.set_state(PostCreation.entering_text)


@router.message(PostCreation.entering_text)
async def process_text_input(message: Message, state: FSMContext):
    """Обработка введённого текста и показ предпросмотра"""
    
    text = message.text
    
    # Сохраняем текст в состоянии
    await state.update_data(post_text=text)
    
    # Показываем предпросмотр с кнопками подтверждения
    preview_keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Опубликовать", callback_data="publish_yes"),
            InlineKeyboardButton(text="❌ Отмена", callback_data="publish_no"),
        ]
    ])
    
    await message.answer(
        "📄 <b>Предпросмотр поста:</b>\n\n"
        f"{text}\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "Под постом будет кнопка '🛒 Заказать'\n\n"
        "Опубликовать?",
        reply_markup=preview_keyboard,
        parse_mode="HTML"
    )
    
    await state.set_state(PostCreation.confirming)


@router.callback_query(PostCreation.confirming, F.data == "publish_yes")
async def confirm_publish(callback: CallbackQuery, state: FSMContext):
    """Публикация поста в канале"""
    
    # Получаем текст из состояния
    data = await state.get_data()
    post_text = data.get("post_text", "")
    
    if not post_text:
        await callback.message.edit_text("❌ Текст поста пустой")
        await state.clear()
        return
    
    if not CHANNEL_ID:
        await callback.message.edit_text(
            "❌ <b>Ошибка:</b> CHANNEL_ID не указан в .env\n\n"
            "Добавьте CHANNEL_ID=@your_channel в файл .env"
        )
        await state.clear()
        return
    
    # Публикуем пост
    success, result = await publish_post_with_order_button(
        bot=callback.bot,
        channel_id=CHANNEL_ID,
        text=post_text
    )
    
    if success:
        await callback.message.edit_text(
            f"✅ <b>Пост опубликован!</b>\n\n"
            f"📝 ID поста: <code>{result}</code>\n"
            f"📺 Канал: {CHANNEL_ID}\n\n"
            f"Теперь под постом есть кнопка '🛒 Заказать'.\n"
            f"Клиенты могут нажать на неё чтобы оформить заказ.",
            parse_mode="HTML"
        )
    else:
        await callback.message.edit_text(
            f"❌ <b>Ошибка публикации:</b>\n\n"
            f"<code>{result}</code>\n\n"
            f"<i>Возможные причины:\n"
            f"• Бот не добавлен как администратор канала\n"
            f"• Неверный CHANNEL_ID\n"
            f"• Бот не имеет прав на публикацию</i>",
            parse_mode="HTML"
        )
    
    await state.clear()


@router.callback_query(PostCreation.confirming, F.data == "publish_no")
async def cancel_publish(callback: CallbackQuery, state: FSMContext):
    """Отмена публикации"""
    
    await callback.message.edit_text(
        "❌ Публикация отменена.\n\n"
        "Нажмите /newpost чтобы создать новый пост."
    )
    await state.clear()


@router.message(PostCreation.entering_text, F.text == "/cancel")
@router.message(PostCreation.confirming, F.text == "/cancel")
async def cancel_post_creation(message: Message, state: FSMContext):
    """Отмена создания поста командой /cancel"""
    
    await message.answer("❌ Создание поста отменено.")
    await state.clear()
