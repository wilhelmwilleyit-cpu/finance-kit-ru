import tomllib
from pathlib import Path
from decimal import Decimal
from functools import lru_cache

# Базовая директория для конфигов (папка config в корне проекта)
BASE_CONFIG_DIR = Path(__file__).parent.parent.parent / "config"

def _convert_rates_to_decimal(data: dict) -> dict:
    """Рекурсивно превращает строковые ставки из TOML в Decimal"""
    result = {}
    for key, value in data.items():
        if isinstance(value, dict):
            result[key] = _convert_rates_to_decimal(value)
        elif isinstance(value, str) and key.endswith("_rate"):
            result[key] = Decimal(value)
        else:
            result[key] = value
    return result

@lru_cache(maxsize=None)
def load_config(region: str = "ru", year: int = 2026) -> dict:
    """Загружает конфиг для региона и года. Если года нет — берет 2026."""
    config_path = BASE_CONFIG_DIR / region / f"{year}.toml"
    
    if not config_path.exists():
        # Фоллбэк на 2026, если конкретный год не найден
        config_path = BASE_CONFIG_DIR / region / "2026.toml"
        
    if not config_path.exists():
        raise FileNotFoundError(f"Конфигурация для {region}/{year} не найдена")
        
    with open(config_path, "rb") as f:
        raw_data = tomllib.load(f)
        
    return _convert_rates_to_decimal(raw_data)
