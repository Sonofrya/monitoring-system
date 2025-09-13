# 🚀 Система мониторинга с Telegram уведомлениями

Комплексная система мониторинга инфраструктуры с автоматическими уведомлениями в Telegram.

## 📋 Компоненты системы

- **Prometheus** (порт 9090) - сбор и хранение метрик
- **Alertmanager** (порт 9093) - управление алертами
- **Grafana** (порт 3000) - визуализация данных
- **Node Exporter** (порт 9100) - системные метрики
- **cAdvisor** (порт 8080) - метрики Docker контейнеров
- **Blackbox Exporter** (порт 9115) - мониторинг внешних сервисов
- **Netdata** (порт 19999) - мониторинг в реальном времени
- **Telegram Bot** (порт 5000) - уведомления в Telegram

## 🚀 Быстрый старт

### 1. Настройка переменных окружения

Отредактируйте файл `docker.env` с вашими параметрами:
```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here
GRAFANA_ADMIN_PASSWORD=your_secure_password
```

### 2. Запуск системы

```bash
# Запуск всех сервисов
docker-compose up -d

# Проверка статуса
docker-compose ps

# Просмотр логов
docker-compose logs -f
```

### 3. Доступ к интерфейсам

- **Grafana**: http://localhost:3000 (admin/your_password)
- **Prometheus**: http://localhost:9090
- **Alertmanager**: http://localhost:9093
- **cAdvisor**: http://localhost:8080
- **Blackbox Exporter**: http://localhost:9115
- **Netdata**: http://localhost:19999
- **Telegram Bot**: http://localhost:5000

## 📊 Мониторинг

### Системные алерты

- **CPU**: > 90% в течение 5 минут
- **Память**: > 90% в течение 5 минут
- **Диск**: < 15% свободного места (критично), < 25% (предупреждение)
- **Сеть**: высокая нагрузка > 100MB/s

### Сервисные алерты

- **Prometheus недоступен**
- **Alertmanager недоступен**
- **Любой сервис недоступен**
- **Медленный ответ** сервиса (> 5 секунд)
- **HTTP статус не OK** (не 200)

### Blackbox алерты

- **Сервис недоступен** - HTTP/TCP проверки
- **Медленный ответ** - время отклика > 5 секунд
- **Неправильный HTTP статус** - не 200

### Docker алерты

- **Контейнеры недоступны**
- **Высокое использование ресурсов** контейнерами

## 🔧 Настройка Telegram бота

### Получение токена бота

1. Напишите @BotFather в Telegram
2. Создайте нового бота командой `/newbot`
3. Скопируйте полученный токен

### Получение Chat ID

1. Напишите @userinfobot в Telegram
2. Скопируйте ваш Chat ID

### Команды Telegram бота

- `/start` - начать работу с ботом
- `/status` - проверить статус всех сервисов
- `/metrics` - получить метрики системы
- `/help` - показать справку

## 📈 Расширенные возможности

### Добавление новых алертов

Отредактируйте `prometheus/alert.rules.yml`:

```yaml
- alert: CustomAlert
  expr: your_promql_query > threshold
  for: 5m
  labels:
    severity: warning
  annotations:
    summary: "Custom alert summary"
    description: "Detailed description"
```

### Мониторинг внешних сервисов

Добавьте в `prometheus/prometheus.yml`:

```yaml
- job_name: 'external-service'
  static_configs:
    - targets: ['external-service:port']
```

## 🛠️ Управление системой

### Остановка сервисов

```bash
docker-compose down
```

### Перезапуск сервиса

```bash
docker-compose restart service_name
```

### Обновление конфигурации

```bash
# Перезагрузка Prometheus
curl -X POST http://localhost:9090/-/reload

# Перезагрузка Alertmanager
curl -X POST http://localhost:9093/-/reload
```

## 🔍 Troubleshooting

### Проверка здоровья сервисов

```bash
# Проверка всех сервисов
docker-compose ps

# Проверка конкретного сервиса
docker-compose logs service_name
```

### Тестирование Telegram бота

```bash
curl -X GET http://localhost:5000/health
```

### Проверка метрик

```bash
# Node Exporter
curl http://localhost:9100/metrics

# cAdvisor
curl http://localhost:8080/metrics
```

## 📝 Логи

Все логи доступны через:

```bash
docker-compose logs -f [service_name]
```

## 🔒 Безопасность

- Все секреты хранятся в переменных окружения
- Health checks для всех сервисов
- Изолированная Docker сеть
- Настроенные retention политики

## 📚 Полезные ссылки

- [Prometheus Documentation](https://prometheus.io/docs/)
- [Grafana Documentation](https://grafana.com/docs/)
- [Alertmanager Documentation](https://prometheus.io/docs/alerting/latest/alertmanager/)
- [cAdvisor Documentation](https://github.com/google/cadvisor)
