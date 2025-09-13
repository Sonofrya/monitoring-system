#!/bin/bash

# Скрипт для автоматической настройки Grafana
# Добавляет Prometheus как источник данных и импортирует дашборд

GRAFANA_URL="http://localhost:3000"
ADMIN_USER="admin"
ADMIN_PASSWORD="admin123"

# Ждем запуска Grafana
echo "Ожидание запуска Grafana..."
until curl -f $GRAFANA_URL/api/health; do
  echo "Grafana еще не готова, ждем..."
  sleep 5
done

echo "Grafana запущена!"

# Получаем API ключ
API_KEY=$(curl -s -X POST \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"monitoring\",\"role\":\"Admin\"}" \
  -u $ADMIN_USER:$ADMIN_PASSWORD \
  $GRAFANA_URL/api/auth/keys | jq -r '.key')

if [ "$API_KEY" = "null" ] || [ -z "$API_KEY" ]; then
  echo "Ошибка получения API ключа"
  exit 1
fi

echo "API ключ получен: $API_KEY"

# Добавляем Prometheus как источник данных
curl -X POST \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Prometheus",
    "type": "prometheus",
    "url": "http://prometheus:9090",
    "access": "proxy",
    "isDefault": true
  }' \
  $GRAFANA_URL/api/datasources

echo "Источник данных Prometheus добавлен"

# Импортируем дашборд
curl -X POST \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d @dashboard.json \
  $GRAFANA_URL/api/dashboards/db

echo "Дашборд импортирован"

echo "Настройка Grafana завершена!"
echo "Откройте http://localhost:3000 в браузере"
echo "Логин: admin, Пароль: admin123"

