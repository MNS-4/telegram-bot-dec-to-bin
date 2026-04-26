# Telegram-бот: конвертор десятичных чисел в двоичный код

Лабораторная работа №4 по дисциплине «Программирование на Python».
**Вариант 33.** Группа 24-СТВ(Т).

Telegram-бот принимает целое десятичное число и возвращает его двоичное
представление. Например: `5` → `101`.

## Возможности

- Команды `/start` и `/help`.
- Приветствие пользователя по имени.
- Управление кнопками — ручной ввод сведён к минимуму:
  - **🔢 Конвертировать число** — запрос ввода числа.
  - **ℹ️ Помощь** — справка.
  - **📋 Примеры** — инлайн-кнопки с готовыми числами (2, 5, 10, 16, 255, 1024).
- Поддержка отрицательных чисел (`-5` → `-101`).
- Защита от некорректного ввода: бот не падает на буквах, пустых
  сообщениях, стикерах, фото и слишком длинных строках.
- Автоматическое восстановление при сетевых сбоях
  (`bot.infinity_polling`).

## Стек

- Python 3.9+
- [pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI)
  (`telebot`)

## Установка и запуск (локально)

```bash
# 1. Клонировать репозиторий
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

# 2. Создать виртуальное окружение и установить зависимости
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Получить токен у @BotFather и задать переменную окружения
export BOT_TOKEN="123456789:AAE..."   # Windows (PowerShell): $env:BOT_TOKEN="..."

# 4. Запустить бота
python bot.py
```

После запуска бот пишет в консоль `Бот запущен. Ожидание сообщений…`
и ждёт сообщений от пользователей.

## Запуск на сервере (Ubuntu, systemd)

Краткая инструкция для постоянной работы 24/7:

```bash
# На сервере
apt install -y python3-venv
mkdir -p /root/tgbot && cd /root/tgbot
# (скопировать сюда bot.py через scp)
python3 -m venv venv
./venv/bin/pip install pyTelegramBotAPI
echo 'BOT_TOKEN=ВАШ_ТОКЕН' > bot.env && chmod 600 bot.env
```

Юнит `/etc/systemd/system/tgbot.service`:

```ini
[Unit]
Description=Telegram bot variant 33 (dec -> bin)
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/tgbot
EnvironmentFile=/root/tgbot/bot.env
ExecStart=/root/tgbot/venv/bin/python /root/tgbot/bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
systemctl daemon-reload
systemctl enable --now tgbot
journalctl -u tgbot -f      # смотреть логи
```

## Username бота

`@stvt_24_var33_bot` *(если занят — указать актуальный username)*.

## Структура проекта

```
.
├── bot.py             # исходный код бота
├── requirements.txt   # зависимости pip
├── .gitignore         # исключения для git
└── README.md          # этот файл
```

## Безопасность

Токен бота **никогда не коммитится** в репозиторий. Он передаётся через
переменную окружения `BOT_TOKEN` или файл `bot.env` (внесён в
`.gitignore`).

## Автор

Студент группы 24-СТВ(Т), вариант 33.
