from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Dict

class TaxRegion(ABC):
    """Базовый интерфейс для налогового региона"""
    
    @abstractmethod
    def get_ndfl_rate(self, is_resident: bool = True) -> Decimal:
        """Ставка НДФЛ для резидента/нерезидента"""
        pass
    
    @abstractmethod
    def get_insurance_rates(self) -> Dict[str, Decimal]:
        """Ставки страховых взносов"""
        pass
    
    @abstractmethod
    def get_tax_regimes(self) -> Dict[str, Decimal]:
        """Ставки налоговых режимов"""
        pass
    
    @abstractmethod
    def get_currency(self) -> str:
        """Валюта региона"""
        pass
