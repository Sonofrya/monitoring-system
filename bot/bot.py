from flask import Flask, request, jsonify
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
import asyncio
import logging
import os
import requests
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from config import config

logging.basicConfig(level=getattr(logging, config.LOG_LEVEL))

app = Flask(__name__)

try:
    config.validate_config()
except ValueError as e:
    logging.error(f"Ошибка конфигурации: {e}")
    exit(1)

bot = Bot(token=config.get_bot_token())
dp = Dispatcher()

alert_counter = Counter('telegram_alerts_total', 'Total number of alerts sent', ['status'])
alert_duration = Histogram('telegram_alert_duration_seconds', 'Time spent processing alerts')

async def send_telegram_message(chat_id, message):
    try:
        await bot.send_message(chat_id=chat_id, text=message)
        print("Сообщение отправлено успешно")
    except Exception as e:
        print(f"Ошибка отправки: {e}")

def send_alert_to_telegram(chat_id, message):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        loop.run_until_complete(send_telegram_message(chat_id, message))
    finally:
        loop.close()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "🚀 Добро пожаловать в систему мониторинга!\n\n"
        "Доступные команды:\n"
        "/status - статус всех сервисов\n"
        "/metrics - получить метрики\n"
        "/help - помощь"
    )

@dp.message(Command("status"))
async def cmd_status(message: Message):
    try:
        services = config.SERVICES
        
        status_text = "📊 Статус сервисов:\n\n"
        
        for service_name, url in services.items():
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    status_text += f"✅ {service_name}: OK\n"
                else:
                    status_text += f"❌ {service_name}: ERROR ({response.status_code})\n"
            except:
                status_text += f"❌ {service_name}: НЕДОСТУПЕН\n"
        
        await message.answer(status_text)
        
    except Exception as e:
        await message.answer(f"❌ Ошибка получения статуса: {str(e)}")

@dp.message(Command("metrics"))
async def cmd_metrics(message: Message):
    try:
        response = requests.get(f"{config.PROMETHEUS_URL}/api/v1/query?query=up", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data['status'] == 'success' and data['data']['result']:
                metrics_text = "📈 Метрики сервисов:\n\n"
                for result in data['data']['result']:
                    service = result['metric'].get('job', 'unknown')
                    value = result['value'][1]
                    status = "✅ UP" if value == "1" else "❌ DOWN"
                    metrics_text += f"{service}: {status}\n"
                
                await message.answer(metrics_text)
            else:
                await message.answer("❌ Нет данных метрик")
        else:
            await message.answer("❌ Ошибка получения метрик")
            
    except Exception as e:
        await message.answer(f"❌ Ошибка: {str(e)}")

@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "🆘 Помощь по командам:\n\n"
        "/start - начать работу с ботом\n"
        "/status - проверить статус всех сервисов\n"
        "/metrics - получить метрики системы\n"
        "/help - показать эту справку\n\n"
        "Бот автоматически отправляет уведомления о проблемах в системе мониторинга."
    )

@dp.message()
async def handle_message(message: Message):
    await message.answer("❓ Неизвестная команда. Используйте /help для списка команд.")

@app.route('/alert', methods=['POST'])
def alert():
    with alert_duration.time():
        try:
            data = request.json
            print(f"Получены данные: {data}")
            
            if data and 'status' in data:
                if 'alerts' in data:
                    alerts = data['alerts']
                    status = data['status']
                    
                    if status == 'firing':
                        emoji = "🚨"
                        status_text = "КРИТИЧЕСКИЙ АЛЕРТ"
                        alert_counter.labels(status='firing').inc()
                    elif status == 'resolved':
                        emoji = "✅"
                        status_text = "АЛЕРТ РЕШЕН"
                        alert_counter.labels(status='resolved').inc()
                    else:
                        emoji = "⚠️"
                        status_text = f"АЛЕРТ: {status.upper()}"
                        alert_counter.labels(status='other').inc()
                    
                    message = f"{emoji} {status_text}\n"
                    message += f"📊 Количество алертов: {len(alerts)}\n\n"
                    
                    for i, alert in enumerate(alerts[:5], 1):
                        if 'annotations' in alert:
                            summary = alert['annotations'].get('summary', 'Нет описания')
                            description = alert['annotations'].get('description', '')
                            message += f"{i}. {summary}\n"
                            if description:
                                message += f"   📝 {description}\n"
                        message += "\n"
                    
                    if len(alerts) > 5:
                        message += f"... и еще {len(alerts) - 5} алертов"
                        
                elif 'commonAnnotations' in data:
                    message = f"🚨 Алерт: {data['status']}\n📋 {data['commonAnnotations']['summary']}\n📝 {data['commonAnnotations']['description']}"
                    alert_counter.labels(status='legacy').inc()
                else:
                    return jsonify({"status": "error", "message": "Invalid alert format"}), 400
                
                send_alert_to_telegram(config.get_chat_id(), message)
                
                return jsonify({"status": "success", "message": "Alert processed"})
            else:
                return jsonify({"status": "error", "message": "Invalid data format"}), 400
                
        except Exception as e:
            print(f"Ошибка обработки запроса: {e}")
            alert_counter.labels(status='error').inc()
            return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

@app.route('/metrics', methods=['GET'])
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        update = types.Update(**request.json)
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            loop.run_until_complete(dp.process_update(update))
        finally:
            loop.close()
        return jsonify({"status": "ok"})
    except Exception as e:
        print(f"Ошибка обработки webhook: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    print(f"🚀 Telegram Bot сервер запущен на порту {config.FLASK_PORT}")
    print("📊 Доступные endpoints:")
    print("  - /health - проверка здоровья")
    print("  - /metrics - Prometheus метрики")
    print("  - /alert - получение алертов")
    print("  - /webhook - Telegram webhook")
    app.run(host=config.FLASK_HOST, port=config.FLASK_PORT, debug=config.FLASK_DEBUG)