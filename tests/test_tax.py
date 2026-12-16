import sys
sys.path.insert(0, '..')
from decimal import Decimal
from finance_kit_ru import TaxCalculator, SalaryCalculator

def test_usn_6_calculation():
    tax = TaxCalculator("usn_6")
    tax.add_income(430000, "2026-01-15")
    tax.add_income(0, "2026-02-20") # добавим для теста
    
    # Пересоздадим с чистыми доходами
    tax2 = TaxCalculator("usn_6")
    tax2.add_income(100000, "2026-01-15")
    tax2.add_income(200000, "2026-02-20")
    tax2.add_income(130000, "2026-03-10")
    
    report = tax2.calculate_quarter(1, 2026)
    
    assert report["total_income"] == Decimal("430000.00")
    assert report["tax_amount"] == Decimal("25800.00") # 430000 * 0.06
    print("✓ test_usn_6_calculation passed")

def test_salary_calculation():
    salary = SalaryCalculator(100000)
    result = salary.calculate()
    
    assert result["gross"] == Decimal("100000.00")
    assert result["ndfl"] == Decimal("13000.00")
    assert result["net_to_employee"] == Decimal("87000.00")
    assert result["total_insurance"] == Decimal("30000.00")
    print("✓ test_salary_calculation passed")

if __name__ == "__main__":
    test_usn_6_calculation()
    test_salary_calculation()
    print("\n✅ Все тесты налогов и ЗП пройдены!")
