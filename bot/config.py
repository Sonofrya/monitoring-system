import os
from typing import Optional

class Config:
    
    TELEGRAM_BOT_TOKEN: str = os.getenv('TELEGRAM_BOT_TOKEN', '')
    TELEGRAM_CHAT_ID: str = os.getenv('TELEGRAM_CHAT_ID', '')
    
    FLASK_HOST: str = os.getenv('FLASK_HOST', '0.0.0.0')
    FLASK_PORT: int = int(os.getenv('FLASK_PORT', '5000'))
    FLASK_DEBUG: bool = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    PROMETHEUS_URL: str = os.getenv('PROMETHEUS_URL', 'http://prometheus:9090')
    ALERTMANAGER_URL: str = os.getenv('ALERTMANAGER_URL', 'http://alertmanager:9093')
    GRAFANA_URL: str = os.getenv('GRAFANA_URL', 'http://grafana:3000')
    
    SERVICES = {
        "Prometheus": f"{PROMETHEUS_URL}/-/healthy",
        "Alertmanager": f"{ALERTMANAGER_URL}/-/healthy", 
        "Grafana": f"{GRAFANA_URL}/api/health",
        "Node Exporter": "http://node-exporter:9100/metrics",
        "cAdvisor": "http://cadvisor:8080/healthz",
        "Blackbox Exporter": "http://blackbox-exporter:9115/metrics"
    }
    
    LOG_LEVEL: str = os.getenv('LOG_LEVEL', 'INFO')
    
    @classmethod
    def validate_config(cls) -> bool:
        if not cls.TELEGRAM_BOT_TOKEN:
            raise ValueError("TELEGRAM_BOT_TOKEN не установлен")
        if not cls.TELEGRAM_CHAT_ID:
            raise ValueError("TELEGRAM_CHAT_ID не установлен")
        return True
    
    @classmethod
    def get_bot_token(cls) -> str:
        if not cls.TELEGRAM_BOT_TOKEN:
            raise ValueError("TELEGRAM_BOT_TOKEN не установлен в переменных окружения")
        return cls.TELEGRAM_BOT_TOKEN
    
    @classmethod
    def get_chat_id(cls) -> str:
        if not cls.TELEGRAM_CHAT_ID:
            raise ValueError("TELEGRAM_CHAT_ID не установлен в переменных окружения")
        return cls.TELEGRAM_CHAT_ID

config = Config()
