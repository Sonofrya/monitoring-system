# 🚀 Быстрый запуск системы мониторинга

## 📋 Что нужно сделать

### 1. Настройте переменные окружения

Отредактируйте файл `docker.env`:

```env
# Замените на ваши данные
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here
GRAFANA_ADMIN_PASSWORD=your_secure_password
```

### 2. Запустите систему

```bash
# Запуск всех сервисов
docker-compose up -d

# Проверка статуса
docker-compose ps

# Просмотр логов
docker-compose logs -f
```

### 3. Откройте интерфейсы

- **Grafana**: http://localhost:3000 (admin/your_password)
- **Prometheus**: http://localhost:9090
- **Alertmanager**: http://localhost:9093
- **cAdvisor**: http://localhost:8080
- **Blackbox Exporter**: http://localhost:9115
- **Netdata**: http://localhost:19999

### 4. Настройте Telegram бота

1. Найдите вашего бота в Telegram
2. Отправьте команду `/start`
3. Проверьте статус командой `/status`

## 🛠️ Управление

### Остановка
```bash
docker-compose down
```

### Перезапуск
```bash
docker-compose restart
```

### Обновление
```bash
docker-compose pull
docker-compose up -d
```

## 📊 Что мониторится

- ✅ CPU, память, диск, сеть
- ✅ Docker контейнеры
- ✅ HTTP сервисы
- ✅ TCP соединения
- ✅ Автоматические алерты в Telegram

## 🔧 Troubleshooting

### Проверка логов
```bash
docker-compose logs [service_name]
```

### Проверка здоровья
```bash
curl http://localhost:5000/health
```

### Перезагрузка конфигурации
```bash
curl -X POST http://localhost:9090/-/reload
curl -X POST http://localhost:9093/-/reload
```

## 🎯 Готово!

Ваша система мониторинга запущена и готова к работе!

