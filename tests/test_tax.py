import sys
sys.path.insert(0, '..')

from finance_kit_ru import TaxCalculator

def test_usn_6_calculation():
    calc = TaxCalculator(regime="usn_6")
    calc.add_income(100_000, "2026-01-15")
    result = calc.calculate_quarter(1, 2026)
    
    assert result['total_income'] == 100_000
    assert result['tax_amount'] == 6000
    print("✓ test_usn_6_calculation passed")

def test_salary_calculation():
    from finance_kit_ru import SalaryCalculator
    salary = SalaryCalculator(gross=100_000)
    result = salary.calculate()
    
    assert result['ndfl'] == 13_000
    assert result['net_to_employee'] == 87_000
    print("✓ test_salary_calculation passed")

if __name__ == "__main__":
    test_usn_6_calculation()
    test_salary_calculation()
    print("\n✅ Все тесты пройдены!")
