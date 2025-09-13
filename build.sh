#!/bin/bash

echo "🚀 Переупаковка системы мониторинга..."

# Остановка текущих контейнеров
echo "Остановка текущих контейнеров..."
docker-compose down

# Удаление старых образов
echo "Удаление старых образов..."
docker-compose down --rmi all

# Сборка новых образов
echo "Сборка новых образов..."
docker-compose build --no-cache

# Запуск системы
echo "Запуск системы..."
docker-compose up -d

# Проверка статуса
echo "Проверка статуса сервисов..."
docker-compose ps

echo "✅ Система мониторинга переупакована и запущена!"
echo ""
echo "Доступные интерфейсы:"
echo "  Grafana:        http://localhost:3000"
echo "  Prometheus:      http://localhost:9090"
echo "  Alertmanager:    http://localhost:9093"
echo "  cAdvisor:        http://localhost:8080"
echo "  Blackbox:        http://localhost:9115"
echo "  Netdata:         http://localhost:19999"
echo "  Telegram Bot:    http://localhost:5000"
echo ""
echo "Логин Grafana: admin / admin123"

