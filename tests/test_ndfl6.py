import sys
sys.path.insert(0, '..')

from datetime import date
from finance_kit_ru import NDFL6Calculator

def test_ndfl_calculation():
    calc = NDFL6Calculator(year=2026)
    
    # Тест расчёта НДФЛ
    assert calc.calculate_ndfl_for_payment(100_000, is_resident=True) == 13_000
    assert calc.calculate_ndfl_for_payment(100_000, is_resident=False) == 30_000
    print("✓ test_ndfl_calculation passed")

def test_deadline_calculation():
    calc = NDFL6Calculator()
    
    # Обычный день → следующий день
    assert calc.get_ndfl_deadline(date(2026, 1, 14)) == date(2026, 1, 15)
    
    # Пятница → понедельник
    assert calc.get_ndfl_deadline(date(2026, 1, 16)) == date(2026, 1, 19)
    
    # Суббота → понедельник
    assert calc.get_ndfl_deadline(date(2026, 1, 17)) == date(2026, 1, 19)
    print("✓ test_deadline_calculation passed")

def test_section1():
    calc = NDFL6Calculator(year=2026)
    
    calc.add_payment("Иванов", date(2026, 2, 5), 100_000, 13_000)
    calc.add_payment("Петров", date(2026, 3, 5), 80_000, 10_400)
    
    s1 = calc.calculate_section1(quarter=1)
    
    assert s1['total_income'] == 180_000
    assert s1['ndfl_assessed'] == 23_400
    print("✓ test_section1 passed")

def test_section2():
    calc = NDFL6Calculator(year=2026)
    
    calc.add_payment("Иванов", date(2026, 2, 5), 100_000, 13_000)
    calc.add_payment("Петров", date(2026, 2, 5), 80_000, 10_400)
    
    s2 = calc.calculate_section2(quarter=1)
    
    assert len(s2['rows']) == 1  # Обе выплаты в один срок
    assert s2['rows'][0]['income_amount'] == 180_000
    assert s2['rows'][0]['ndfl_amount'] == 23_400
    print("✓ test_section2 passed")

def test_quarter_filtering():
    calc = NDFL6Calculator(year=2026)
    
    # Выплаты в 1 квартале
    calc.add_payment("Иванов", date(2026, 2, 5), 100_000, 13_000)
    
    # Выплата во 2 квартале (апрель)
    calc.add_payment("Петров", date(2026, 4, 3), 80_000, 10_400)
    
    s1 = calc.calculate_section1(quarter=1)
    
    # Должна учесть только выплату за 1 квартал
    assert s1['total_income'] == 100_000
    assert s1['ndfl_assessed'] == 13_000
    print("✓ test_quarter_filtering passed")

if __name__ == "__main__":
    test_ndfl_calculation()
    test_deadline_calculation()
    test_section1()
    test_section2()
    test_quarter_filtering()
    print("\n✅ Все тесты 6-НДФЛ пройдены!")
