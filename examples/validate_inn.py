#!/usr/bin/env python3
"""Пример валидации реквизитов"""

import sys
sys.path.insert(0, '..')

from finance_kit_ru import validate_inn, validate_kpp, validate_ogrn

print("=" * 60)
print("ПРИМЕР: Валидация реквизитов")
print("=" * 60)

# Тестовые данные
test_cases = [
    ("ИНН юрлица (МТС)", "7707083893", validate_inn),
    ("ИНН физлица", "772816897110", validate_inn),
    ("Неверный ИНН", "1234567890", validate_inn),
    ("КПП", "770101001", validate_kpp),
    ("ОГРН", "1027700132195", validate_ogrn),
]

for name, value, validator in test_cases:
    result = validator(value)
    status = "✅" if result else "❌"
    print(f"{status} {name}: {value} → {'корректен' if result else 'некорректен'}")
