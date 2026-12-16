from datetime import date
from typing import List, Dict, Union
from ..core.money import to_decimal, round_money, Money
from ..core.config import load_config

class TaxCalculator:
    def __init__(self, regime: str, region: str = "ru", year: int = 2026):
        self.regime = regime
        self.config = load_config(region, year)
        self.incomes: List[Dict] = []
        
        self._validate_regime()

    def _validate_regime(self):
        valid = ["usn_6", "usn_15", "npd_4", "npd_6"]
        if self.regime not in valid:
            raise ValueError(f"Неизвестный режим: {self.regime}. Доступны: {valid}")

    def add_income(self, amount: Union[float, int, Money], date_str: str):
        self.incomes.append({
            "amount": to_decimal(amount),
            "date": date.fromisoformat(date_str)
        })

    def calculate_quarter(self, quarter: int, year: int = 2026) -> Dict:
        # Определяем границы квартала
        start_month = (quarter - 1) * 3 + 1
        end_month = quarter * 3
        end_day = 30 if end_month in [4, 6, 9, 11] else 31
        
        start_date = date(year, start_month, 1)
        end_date = date(year, end_month, end_day)
        
        # Фильтруем доходы
        quarter_incomes = [
            i for i in self.incomes 
            if start_date <= i["date"] <= end_date
        ]
        
        total_income = sum((i["amount"] for i in quarter_incomes), Money("0"))
        
        # Берем ставку из конфига
        rate_key = f"{self.regime}_rate" if self.regime.startswith("npd") else f"{self.regime}_rate"
        # Для npd_4 и npd_6 маппинг немного другой, упростим:
        if self.regime == "npd_4": rate_key = "npd_self_rate"
        elif self.regime == "npd_6": rate_key = "npd_business_rate"
        
        rate = self.config["tax_regimes"][rate_key]
        
        tax_amount = round_money(total_income * rate)
        
        # Упрощенный расчет взносов (фиксированный пример для демонстрации)
        insurance = Money("50800.00") 
        
        tax_to_pay = max(Money("0"), tax_amount - insurance)
        
        return {
            "regime": self.regime.upper(),
            "total_income": total_income,
            "tax_amount": tax_amount,
            "insurance_deduction": insurance,
            "tax_to_pay": tax_to_pay,
            "deadline": f"{self.config['deadlines']['usn_quarter_deadline']} апреля"
        }
