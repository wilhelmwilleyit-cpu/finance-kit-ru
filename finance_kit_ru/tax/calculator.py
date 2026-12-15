from datetime import date, datetime
from typing import List, Dict
from dataclasses import dataclass

@dataclass
class Income:
    amount: float
    date: date
    
class TaxCalculator:
    """Калькулятор налогов для ИП и самозанятых"""
    
    REGIMES = {
        "usn_6": {"rate": 0.06, "name": "УСН 6% (доходы)"},
        "usn_15": {"rate": 0.15, "name": "УСН 15% (доходы-расходы)"},
        "npd_4": {"rate": 0.04, "name": "НПД 4% (физлица)"},
        "npd_6": {"rate": 0.06, "name": "НПД 6% (юрлица)"},
    }
    
    INSURANCE_FIXED = 49_500
    INSURANCE_1PERCENT_THRESHOLD = 300_000
    
    def __init__(self, regime: str = "usn_6"):
        if regime not in self.REGIMES:
            raise ValueError(f"Неизвестный режим: {regime}. Доступны: {list(self.REGIMES.keys())}")
        
        self.regime = regime
        self.rate = self.REGIMES[regime]["rate"]
        self.incomes: List[Income] = []
    
    def add_income(self, amount: float, date_str: str):
        income_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        self.incomes.append(Income(amount, income_date))
    
    def calculate_quarter(self, quarter: int, year: int = 2026) -> Dict:
        quarter_start = date(year, (quarter - 1) * 3 + 1, 1)
        quarter_end = date(year, quarter * 3, 30 if quarter in [2, 3] else 31)
        
        quarter_incomes = [
            inc for inc in self.incomes 
            if quarter_start <= inc.date <= quarter_end
        ]
        
        total_income = sum(inc.amount for inc in quarter_incomes)
        tax_amount = total_income * self.rate
        insurance = self._calculate_insurance(total_income, year)
        
        if self.regime == "usn_6":
            tax_after_deduction = max(0, tax_amount - insurance)
        else:
            tax_after_deduction = tax_amount
        
        deadlines = {
            1: "28 апреля",
            2: "28 июля", 
            3: "28 октября",
            4: "28 апреля следующего года"
        }
        
        return {
            "regime": self.REGIMES[self.regime]["name"],
            "quarter": quarter,
            "year": year,
            "total_income": total_income,
            "tax_amount": round(tax_amount, 2),
            "insurance_deduction": round(insurance, 2),
            "tax_to_pay": round(tax_after_deduction, 2),
            "deadline": deadlines[quarter],
        }
    
    def _calculate_insurance(self, income: float, year: int) -> float:
        fixed = self.INSURANCE_FIXED
        
        if income > self.INSURANCE_1PERCENT_THRESHOLD:
            additional = (income - self.INSURANCE_1PERCENT_THRESHOLD) * 0.01
            additional = min(additional, fixed * 8)
        else:
            additional = 0
            
        return fixed + additional
