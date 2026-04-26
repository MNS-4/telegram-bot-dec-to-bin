"""
Лабораторная работа №4. Программирование на Python.
Тема: Создание Telegram Bot.

Вариант 33. Конвертор десятичных чисел в бинарный код.
Пример работы:  5  ->  101

Группа: 24-СТВ(Т)
Username бота: stvt_24_var33_bot

Используемая библиотека: pyTelegramBotAPI (telebot).
    Установка:  pip install pyTelegramBotAPI

Особенности реализации:
    * команды /start и /help;
    * приветствие пользователя по имени;
    * ввод с клавиатуры минимизирован — основные действия через кнопки
      (инлайн-клавиатура и Reply-клавиатура);
    * обработка ошибок: бот не падает при некорректном вводе
      (буквы, пустая строка, слишком большое число и т. п.);
    * соответствие PEP-8, код разумно прокомментирован.
"""

import logging
import os
import sys

import telebot
from telebot import types

# ---------------------------------------------------------------------------
# Настройки
# ---------------------------------------------------------------------------

# Токен читается из переменной окружения BOT_TOKEN — так он не попадает
# в исходный код и git. Для локального запуска можно выставить токен
# прямо в терминале:  export BOT_TOKEN="123456789:AAE..."
TOKEN = os.environ.get("BOT_TOKEN", "")
if not TOKEN:
    sys.exit(
        "Не задан токен. Установите переменную окружения BOT_TOKEN "
        "со значением токена от @BotFather."
    )

# Максимальная разрядность входного числа, чтобы ответ бота не превратился
# в «простыню» и чтобы защититься от DoS-попыток ввести число длиной
# в миллион цифр.
MAX_INPUT_LENGTH = 64

# Настраиваем логирование, чтобы видеть в консоли запросы пользователей
# и возможные ошибки.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

# Создаём экземпляр бота.
bot = telebot.TeleBot(TOKEN)


# ---------------------------------------------------------------------------
# Вспомогательные функции
# ---------------------------------------------------------------------------

def decimal_to_binary(value: int) -> str:
    """Перевести целое число в двоичную систему счисления.

    Возвращает строку без префикса «0b». Для отрицательных чисел
    перед двоичной записью модуля ставится знак «-».
    """
    if value == 0:
        return "0"

    sign = "-" if value < 0 else ""
    value = abs(value)

    digits = []
    while value > 0:
        digits.append(str(value % 2))
        value //= 2

    return sign + "".join(reversed(digits))


def build_main_keyboard() -> types.ReplyKeyboardMarkup:
    """Построить основную (нижнюю) клавиатуру с кнопками действий."""
    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        one_time_keyboard=False,
    )
    keyboard.row("🔢 Конвертировать число")
    keyboard.row("ℹ️ Помощь", "📋 Примеры")
    return keyboard


def build_examples_inline_keyboard() -> types.InlineKeyboardMarkup:
    """Инлайн-клавиатура с примерами чисел для быстрой демонстрации."""
    keyboard = types.InlineKeyboardMarkup(row_width=3)
    for number in (2, 5, 10, 16, 255, 1024):
        keyboard.add(
            types.InlineKeyboardButton(
                text=str(number),
                callback_data=f"example:{number}",
            )
        )
    return keyboard


# ---------------------------------------------------------------------------
# Обработчики команд
# ---------------------------------------------------------------------------

@bot.message_handler(commands=["start"])
def cmd_start(message: types.Message) -> None:
    """Обработчик команды /start — приветствие и подсказка."""
    user_name = message.from_user.first_name or "друг"
    text = (
        f"Привет, {user_name}! 👋\n\n"
        "Я — конвертор десятичных чисел в двоичный код.\n"
        "Просто пришли мне целое число, например <b>5</b>, "
        "и я отвечу его двоичной записью (<code>101</code>).\n\n"
        "Нажми кнопку ниже или введи /help, чтобы узнать подробнее."
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="HTML",
        reply_markup=build_main_keyboard(),
    )


@bot.message_handler(commands=["help"])
def cmd_help(message: types.Message) -> None:
    """Обработчик команды /help — описание возможностей бота."""
    text = (
        "<b>Помощь</b>\n\n"
        "Доступные команды:\n"
        "• /start — начать работу\n"
        "• /help — показать эту справку\n\n"
        "<b>Как пользоваться</b>\n"
        "Отправьте мне целое десятичное число "
        "(например, <code>42</code>), и я верну его двоичный код "
        "(<code>101010</code>).\n\n"
        "Можно использовать кнопки внизу экрана, чтобы не вводить "
        "команды вручную."
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="HTML",
        reply_markup=build_main_keyboard(),
    )


# ---------------------------------------------------------------------------
# Обработчики текстовых сообщений
# ---------------------------------------------------------------------------

@bot.message_handler(
    func=lambda m: m.text == "🔢 Конвертировать число",
    content_types=["text"],
)
def handle_convert_button(message: types.Message) -> None:
    """Кнопка «Конвертировать число» — просим ввести число."""
    bot.send_message(
        message.chat.id,
        "Введите целое десятичное число (например, <b>13</b>):",
        parse_mode="HTML",
    )


@bot.message_handler(
    func=lambda m: m.text == "ℹ️ Помощь",
    content_types=["text"],
)
def handle_help_button(message: types.Message) -> None:
    """Дублирует /help — удобно через кнопку."""
    cmd_help(message)


@bot.message_handler(
    func=lambda m: m.text == "📋 Примеры",
    content_types=["text"],
)
def handle_examples_button(message: types.Message) -> None:
    """Кнопка «Примеры» — показываем готовые числа для клика."""
    bot.send_message(
        message.chat.id,
        "Выберите число, чтобы посмотреть его двоичное представление:",
        reply_markup=build_examples_inline_keyboard(),
    )


@bot.message_handler(content_types=["text"])
def handle_text(message: types.Message) -> None:
    """Основной обработчик: пробуем распознать число и конвертировать."""
    user_name = message.from_user.first_name or "друг"
    raw = (message.text or "").strip()

    # Защита от слишком длинного ввода.
    if len(raw) > MAX_INPUT_LENGTH:
        bot.send_message(
            message.chat.id,
            f"{user_name}, слишком длинное число. "
            f"Пожалуйста, введите до {MAX_INPUT_LENGTH} цифр.",
        )
        return

    try:
        number = int(raw)
    except ValueError:
        bot.send_message(
            message.chat.id,
            f"{user_name}, это не похоже на целое десятичное число 🤔\n"
            f"Попробуйте ещё раз, например: <code>5</code>",
            parse_mode="HTML",
        )
        return

    binary = decimal_to_binary(number)
    bot.send_message(
        message.chat.id,
        f"🔢 <b>{number}</b> (десятичное)\n"
        f"💻 <b>{binary}</b> (двоичное)",
        parse_mode="HTML",
    )
    logger.info("User %s: %s -> %s", user_name, number, binary)


# ---------------------------------------------------------------------------
# Обработка нажатий на инлайн-кнопки (примеры)
# ---------------------------------------------------------------------------

@bot.callback_query_handler(func=lambda call: call.data.startswith("example:"))
def handle_example_callback(call: types.CallbackQuery) -> None:
    """Пользователь нажал на кнопку-пример — показываем результат."""
    try:
        number = int(call.data.split(":", 1)[1])
        binary = decimal_to_binary(number)
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            f"🔢 <b>{number}</b> (десятичное)\n"
            f"💻 <b>{binary}</b> (двоичное)",
            parse_mode="HTML",
        )
    except Exception as exc:  # на всякий случай, чтобы бот не падал
        logger.exception("Ошибка при обработке примера: %s", exc)
        bot.answer_callback_query(call.id, "Ошибка, попробуйте ещё раз")


# ---------------------------------------------------------------------------
# Обработчик всего остального (фото, стикеры, голос и т. п.)
# ---------------------------------------------------------------------------

@bot.message_handler(content_types=[
    "audio", "document", "photo", "sticker", "video",
    "video_note", "voice", "location", "contact",
])
def handle_non_text(message: types.Message) -> None:
    """Вежливо отвечаем, что принимаем только текстовые числа."""
    bot.send_message(
        message.chat.id,
        "Я работаю только с текстом. "
        "Пожалуйста, пришлите целое десятичное число.",
    )


# ---------------------------------------------------------------------------
# Точка входа
# ---------------------------------------------------------------------------

def main() -> None:
    """Запустить бота в режиме long polling с защитой от падения."""
    logger.info("Бот запущен. Ожидание сообщений…")
    # infinity_polling перехватывает сетевые ошибки и перезапускает
    # опрос сервера — бот не упадёт из-за кратковременных проблем
    # с интернетом или API Telegram.
    bot.infinity_polling(timeout=30, long_polling_timeout=30)


if __name__ == "__main__":
    main()
