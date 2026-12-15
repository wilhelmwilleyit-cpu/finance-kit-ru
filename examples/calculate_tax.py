#!/usr/bin/env python3
"""Пример использования finance-kit-ru"""

import sys
sys.path.insert(0, '..')

from finance_kit_ru import TaxCalculator, SalaryCalculator

print("=" * 60)
print("ПРИМЕР 1: Расчёт налогов ИП на УСН 6%")
print("=" * 60)

tax_calc = TaxCalculator(regime="usn_6")
tax_calc.add_income(150_000, "2026-01-15")
tax_calc.add_income(80_000, "2026-02-20")
tax_calc.add_income(200_000, "2026-03-10")

report = tax_calc.calculate_quarter(quarter=1, year=2026)

print(f"Режим: {report['regime']}")
print(f"Доход за 1 квартал: {report['total_income']:,.2f} ₽")
print(f"Налог начислен: {report['tax_amount']:,.2f} ₽")
print(f"Страховые взносы: {report['insurance_deduction']:,.2f} ₽")
print(f"К оплате: {report['tax_to_pay']:,.2f} ₽")
print(f"Срок оплаты: {report['deadline']}")

print("\n" + "=" * 60)
print("ПРИМЕР 2: Расчёт зарплаты")
print("=" * 60)

salary = SalaryCalculator(gross=100_000)
result = salary.calculate()

print(f"Оклад (gross): {result['gross']:,.2f} ₽")
print(f"НДФЛ (13%): {result['ndfl']:,.2f} ₽")
print(f"На руки: {result['net_to_employee']:,.2f} ₽")
print(f"\nВзносы работодателя:")
print(f"  ПФР (22%): {result['insurance_breakdown']['pfr']:,.2f} ₽")
print(f"  ФOMS (5.1%): {result['insurance_breakdown']['foms']:,.2f} ₽")
print(f"  ФСС (2.9%): {result['insurance_breakdown']['fss']:,.2f} ₽")
print(f"  Итого взносы: {result['total_insurance']:,.2f} ₽")
print(f"\nОбщая стоимость для компании: {result['total_employer_cost']:,.2f} ₽")
