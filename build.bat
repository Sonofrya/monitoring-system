@echo off
echo ========================================
echo    Переупаковка системы мониторинга
echo ========================================
echo.

echo Остановка текущих контейнеров...
docker-compose down

echo Удаление старых образов...
docker-compose down --rmi all

echo Сборка новых образов...
docker-compose build --no-cache

echo Запуск системы...
docker-compose up -d

echo Проверка статуса сервисов...
docker-compose ps

echo.
echo ========================================
echo    Система переупакована и запущена!
echo ========================================
echo.
echo Доступные интерфейсы:
echo   Grafana:        http://localhost:3000
echo   Prometheus:      http://localhost:9090
echo   Alertmanager:    http://localhost:9093
echo   cAdvisor:        http://localhost:8080
echo   Blackbox:        http://localhost:9115
echo   Netdata:         http://localhost:19999
echo   Telegram Bot:    http://localhost:5000
echo.
echo Логин Grafana: admin / admin123
echo.
pause

