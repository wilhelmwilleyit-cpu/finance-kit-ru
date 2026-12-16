from datetime import date
from typing import Dict, Union
from ..core.money import to_decimal, round_money, Money
from ..core.config import load_config

# Упрощенный справочник потенциального дохода (ПВД) в год для примера
POTENTIAL_INCOME_DB = {
    "77": {  # Москва
        "it": 1_000_000,      # Разработка ПО
        "retail": 2_500_000,  # Розничная торговля
        "services": 1_500_000 # Бытовые услуги
    },
    "78": {  # Санкт-Петербург
        "it": 800_000,
        "retail": 2_000_000,
        "services": 1_200_000
    }
}

class PatentCalculator:
    def __init__(
        self, 
        region_code: str, 
        activity: str, 
        months: int, 
        employees: int = 0,
        year: int = 2026
    ):
        if not (1 <= months <= 12):
            raise ValueError("Срок патента должен быть от 1 до 12 месяцев")
        
        self.region_code = region_code
        self.activity = activity
        self.months = months
        self.employees = employees
        self.config = load_config("ru", year)
        
        self._potential_income = self._get_potential_income()

    def _get_potential_income(self) -> Money:
        region_data = POTENTIAL_INCOME_DB.get(self.region_code)
        if not region_data:
            raise ValueError(f"Регион {self.region_code} пока не поддерживается в справочнике")
        
        income = region_data.get(self.activity)
        if not income:
            raise ValueError(f"Вид деятельности '{self.activity}' не найден для региона {self.region_code}")
            
        return to_decimal(income)

    def calculate(self) -> Dict:
        # 1. Доход на срок патента
        income_for_term = round_money(self._potential_income / 12 * self.months)
        
        # 2. Ставка налога
        if self.activity == "it" and self.region_code == "77":
            rate = to_decimal(self.config["patent"]["it_rate_moscow"])
        else:
            rate = to_decimal(self.config["patent"]["base_rate"])
            
        tax_amount = round_money(income_for_term * rate)
        
        # 3. Взносы (берём из конфига!)
        fixed_contributions = to_decimal(self.config["insurance"]["fixed_contributions"])
        employee_rate = to_decimal(self.config["patent"]["employee_contribution_rate"])
        employee_contributions = round_money(income_for_term * employee_rate) * self.employees
        
        # 4. Уменьшение налога на взносы (лимиты из конфига!)
        if self.employees == 0:
            max_deduction_rate = to_decimal(self.config["patent"]["max_deduction_no_employees"])
        else:
            max_deduction_rate = to_decimal(self.config["patent"]["max_deduction_with_employees"])
            
        max_deduction = round_money(tax_amount * max_deduction_rate)
        total_deduction = min(fixed_contributions + employee_contributions, max_deduction)
        tax_to_pay = max(Money("0"), tax_amount - total_deduction)
            
        return {
            "region": self.region_code,
            "activity": self.activity,
            "months": self.months,
            "employees": self.employees,
            "potential_income": income_for_term,
            "tax_rate": rate,
            "tax_amount": tax_amount,
            "deductions": round_money(total_deduction),
            "tax_to_pay": tax_to_pay,
        }
