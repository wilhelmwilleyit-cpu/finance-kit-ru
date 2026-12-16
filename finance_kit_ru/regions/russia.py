from decimal import Decimal
from typing import Dict
from .base import TaxRegion
from ..core.config import load_config

class RussiaRegion(TaxRegion):
    """Налоговый регион России"""
    
    def __init__(self, year: int = 2026):
        self.config = load_config("ru", year)
    
    def get_ndfl_rate(self, is_resident: bool = True) -> Decimal:
        if is_resident:
            return self.config["ndfl"]["resident_rate"]
        return self.config["ndfl"]["non_resident_rate"]
    
    def get_insurance_rates(self) -> Dict[str, Decimal]:
        return {
            "pfr": self.config["insurance"]["pfr_rate"],
            "foms": self.config["insurance"]["foms_rate"],
            "fss": self.config["insurance"]["fss_rate"],
        }
    
    def get_tax_regimes(self) -> Dict[str, Decimal]:
        return {
            "usn_6": self.config["tax_regimes"]["usn_6_rate"],
            "usn_15": self.config["tax_regimes"]["usn_15_rate"],
            "npd_self": self.config["tax_regimes"]["npd_self_rate"],
            "npd_business": self.config["tax_regimes"]["npd_business_rate"],
        }
    
    def get_currency(self) -> str:
        return "RUB"
