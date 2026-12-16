from typing import Dict, Union
from ..core.money import to_decimal, round_money, Money
from ..core.config import load_config

class SalaryCalculator:
    def __init__(self, gross: Union[float, int, Money], region: str = "ru", year: int = 2026):
        self.gross = to_decimal(gross)
        self.config = load_config(region, year)

    def calculate(self) -> Dict:
        ndfl_rate = self.config["ndfl"]["resident_rate"]
        pfr_rate = self.config["insurance"]["pfr_rate"]
        foms_rate = self.config["insurance"]["foms_rate"]
        fss_rate = self.config["insurance"]["fss_rate"]
        
        ndfl = round_money(self.gross * ndfl_rate)
        net = round_money(self.gross - ndfl)
        
        pfr = round_money(self.gross * pfr_rate)
        foms = round_money(self.gross * foms_rate)
        fss = round_money(self.gross * fss_rate)
        
        total_insurance = round_money(pfr + foms + fss)
        total_cost = round_money(self.gross + total_insurance)
        
        return {
            "gross": self.gross,
            "ndfl": ndfl,
            "net_to_employee": net,
            "insurance_breakdown": {
                "pfr": pfr,
                "foms": foms,
                "fss": fss,
            },
            "total_insurance": total_insurance,
            "total_employer_cost": total_cost,
        }
