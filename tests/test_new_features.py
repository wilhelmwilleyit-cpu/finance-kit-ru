import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from decimal import Decimal
from finance_kit_ru.tax.patent import PatentCalculator
from finance_kit_ru.export.excel import export_salary_to_excel, export_tax_to_excel
from finance_kit_ru.salary.calculator import SalaryCalculator
from finance_kit_ru.tax.calculator import TaxCalculator
from datetime import date

def test_patent_calculator():
    """Тест расчёта патента (ИТ в Москве)"""
    calc = PatentCalculator(region_code="77", activity="it", months=6, employees=0)
    res = calc.calculate()
    
    # ПВД для IT в Москве = 1 000 000. За 6 месяцев = 500 000. Ставка 1%.
    assert res["potential_income"] == Decimal("500000.00")
    assert res["tax_amount"] == Decimal("5000.00") # 1% от 500к
    # Взносы 50800 больше налога 5000, поэтому к уплате 0
    assert res["tax_to_pay"] == Decimal("0.00")
    print("✓ test_patent_calculator passed")

def test_patent_calculator_retail():
    """Тест расчёта патента (Розница в СПб)"""
    calc = PatentCalculator(region_code="78", activity="retail", months=12, employees=1)
    res = calc.calculate()
    
    # ПВД 2 000 000. Ставка 6%. Налог 120 000.
    assert res["tax_amount"] == Decimal("120000.00")
    assert res["employees"] == 1
    print("✓ test_patent_calculator_retail passed")

def test_excel_export():
    """Тест экспорта в Excel"""
    # 1. Генерируем данные ЗП
    salaries = []
    for name in ["Иванов И.И.", "Петров П.П."]:
        s = SalaryCalculator(100000)
        res = s.calculate()
        res["employee_name"] = name
        salaries.append(res)
        
    export_salary_to_excel(salaries, "tests/test_salary.xlsx")
    assert os.path.exists("tests/test_salary.xlsx")
    
    # 2. Генерируем данные Налогов
    taxes = []
    t = TaxCalculator("usn_6")
    t.add_income(500000, "2026-01-01")
    taxes.append(t.calculate_quarter(1, 2026))
    
    export_tax_to_excel(taxes, "tests/test_tax.xlsx")
    assert os.path.exists("tests/test_tax.xlsx")
    
    print("✓ test_excel_export passed")

if __name__ == "__main__":
    test_patent_calculator()
    test_patent_calculator_retail()
    test_excel_export()
    print("\n✅ Все тесты новых фич пройдены!")
