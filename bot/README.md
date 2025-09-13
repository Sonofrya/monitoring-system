# Telegram Bot для системы мониторинга

Этот бот предназначен для отправки уведомлений о состоянии системы мониторинга через Telegram.

## Настройка

### 1. Создание Telegram бота

1. Найдите бота [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте команду `/newbot`
3. Следуйте инструкциям для создания бота
4. Сохраните полученный токен

### 2. Получение Chat ID

1. Найдите бота [@userinfobot](https://t.me/userinfobot) в Telegram
2. Отправьте ему любое сообщение
3. Скопируйте ваш Chat ID

### 3. Настройка переменных окружения

#### Для локального запуска:

1. Скопируйте файл `env.example` в `.env`:
   ```bash
   cp env.example .env
   ```

2. Отредактируйте файл `.env` и укажите ваши данные:
   ```
   TELEGRAM_BOT_TOKEN=ваш_токен_бота
   TELEGRAM_CHAT_ID=ваш_chat_id
   ```

#### Для Docker:

1. Скопируйте файл `../docker.env.example` в `../docker.env`:
   ```bash
   cp ../docker.env.example ../docker.env
   ```

2. Отредактируйте файл `../docker.env` и укажите ваши данные:
   ```
   TELEGRAM_BOT_TOKEN=ваш_токен_бота
   TELEGRAM_CHAT_ID=ваш_chat_id
   ```

## Запуск

### Локальный запуск

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Запустите бота:
   ```bash
   python bot.py
   ```

### Docker

1. Из корневой директории проекта:
   ```bash
   docker-compose up telegram-bot
   ```

## Доступные команды

- `/start` - начать работу с ботом
- `/status` - проверить статус всех сервисов
- `/metrics` - получить метрики системы
- `/help` - показать справку

## Безопасность

- Никогда не коммитьте файлы `.env` и `docker.env` в репозиторий
- Используйте сильные пароли для Grafana
- Регулярно обновляйте токены ботов

## Структура файлов

- `bot.py` - основной файл бота
- `config.py` - конфигурационный файл
- `requirements.txt` - зависимости Python
- `Dockerfile` - конфигурация Docker
- `env.example` - пример переменных окружения
