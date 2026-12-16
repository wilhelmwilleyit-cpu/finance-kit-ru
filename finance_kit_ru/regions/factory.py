from typing import Dict, Type
from .base import TaxRegion
from .russia import RussiaRegion

REGISTRY: Dict[str, Type[TaxRegion]] = {
    "ru": RussiaRegion,
    # "by": BelarusRegion,  # Будет добавлено
    # "kz": KazakhstanRegion,  # Будет добавлено
}

def get_region(code: str, year: int = 2026) -> TaxRegion:
    """Фабрика налоговых регионов"""
    region_class = REGISTRY.get(code.lower())
    if not region_class:
        raise ValueError(f"Регион '{code}' не поддерживается. Доступны: {list(REGISTRY.keys())}")
    return region_class(year)
