#!/usr/bin/env python3
"""Пример расчёта 6-НДФЛ"""

import sys
sys.path.insert(0, '..')

from datetime import date
from finance_kit_ru import NDFL6Calculator

print("=" * 70)
print("ПРИМЕР: Расчёт 6-НДФЛ за 1 квартал 2026 года")
print("=" * 70)

# Создаём калькулятор
ndfl6 = NDFL6Calculator(year=2026)

# Добавляем выплаты сотрудникам (зарплата за январь-март)
# Зарплата за январь (выплачена 5 февраля)
ndfl6.add_payment(
    employee_name="Иванов И.И.",
    payment_date=date(2026, 2, 5),
    income_amount=100_000,
    ndfl_amount=13_000,
    payment_type="salary"
)

ndfl6.add_payment(
    employee_name="Петров П.П.",
    payment_date=date(2026, 2, 5),
    income_amount=80_000,
    ndfl_amount=10_400,
    payment_type="salary"
)

# Зарплата за февраль (выплачена 5 марта)
ndfl6.add_payment(
    employee_name="Иванов И.И.",
    payment_date=date(2026, 3, 5),
    income_amount=100_000,
    ndfl_amount=13_000,
    payment_type="salary"
)

ndfl6.add_payment(
    employee_name="Петров П.П.",
    payment_date=date(2026, 3, 5),
    income_amount=80_000,
    ndfl_amount=10_400,
    payment_type="salary"
)

# Зарплата за март (выплачена 3 апреля — уже во 2 квартале!)
ndfl6.add_payment(
    employee_name="Иванов И.И.",
    payment_date=date(2026, 4, 3),
    income_amount=100_000,
    ndfl_amount=13_000,
    payment_type="salary"
)

# Премия (выплачена 15 марта)
ndfl6.add_payment(
    employee_name="Иванов И.И.",
    payment_date=date(2026, 3, 15),
    income_amount=50_000,
    ndfl_amount=6_500,
    payment_type="bonus"
)

# Генерируем полный отчёт
report = ndfl6.generate_full_report(quarter=1)

print(f"\n📊 {report['title']}")
print("\n" + "=" * 70)
print("РАЗДЕЛ 1: Обобщённые данные")
print("=" * 70)

s1 = report['section1']
print(f"Сумма дохода (нарастающим итогом): {s1['total_income']:,.2f} ₽")
print(f"Сумма НДФЛ исчисленного:          {s1['ndfl_assessed']:,.2f} ₽")
print(f"Сумма НДФЛ удержанного:           {s1['ndfl_withheld']:,.2f} ₽")
print(f"Сумма НДФЛ перечисленного:        {s1['ndfl_transferred']:,.2f} ₽")

print("\n" + "=" * 70)
print("РАЗДЕЛ 2: Детализация по срокам перечисления")
print("=" * 70)

for row in report['section2']['rows']:
    print(f"\n📅 Срок перечисления: {row['deadline']}")
    print(f"   Сумма дохода: {row['income_amount']:,.2f} ₽")
    print(f"   Сумма НДФЛ:   {row['ndfl_amount']:,.2f} ₽")
    print(f"   Кол-во выплат: {row['payments_count']}")

print("\n" + "=" * 70)
print("💡 Пример расчёта НДФЛ для новой выплаты")
print("=" * 70)

income = 150_000
ndfl_resident = ndfl6.calculate_ndfl_for_payment(income, is_resident=True)
ndfl_non_resident = ndfl6.calculate_ndfl_for_payment(income, is_resident=False)

print(f"Доход: {income:,.2f} ₽")
print(f"НДФЛ для резидента (13%):   {ndfl_resident:,.2f} ₽")
print(f"НДФЛ для нерезидента (30%): {ndfl_non_resident:,.2f} ₽")
