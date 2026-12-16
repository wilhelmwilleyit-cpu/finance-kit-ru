import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from finance_kit_ru import (
    validate_bik, validate_ks, validate_rs, validate_rs_with_bik,
    validate_snils, validate_okato, validate_oktmo
)

def test_bik():
    """Тест валидации БИК"""
    assert validate_bik("044525225") == True  # Сбербанк
    assert validate_bik("047701001") == False  # Неправильное подразделение
    assert validate_bik("12345678") == False  # Не 9 цифр
    assert validate_bik("04452522") == False  # 8 цифр
    print("✓ test_bik passed")

def test_ks():
    """Тест валидации корр. счёта"""
    assert validate_ks("30101810400000000225") == True  # Сбербанк
    assert validate_ks("40702810123456789012") == False  # Это расчётный счёт
    assert validate_ks("12345678901234567890") == False  # Не начинается с 301
    print("✓ test_ks passed")

def test_rs():
    """Тест валидации расчётного счёта"""
    assert validate_rs("40702810123456789012") == True  # Валидный формат
    assert validate_rs("1234567890123456789") == False  # 19 цифр
    assert validate_rs("407028101234567890123") == False  # 21 цифра
    print("✓ test_rs passed")

def test_snils():
    """Тест валидации СНИЛС"""
    # Валидный СНИЛС: 112-233-445 95 (контрольная сумма 95)
    assert validate_snils("112-233-445 95") == True  # Формат с разделителями
    assert validate_snils("11223344595") == True  # Без разделителей
    assert validate_snils("12345678900") == False  # Неправильная контрольная сумма
    assert validate_snils("1234567890") == False  # 10 цифр
    print("✓ test_snils passed")

def test_okato():
    """Тест валидации ОКАТО"""
    assert validate_okato("45263559") == True  # 8 цифр
    assert validate_okato("45263559000") == True  # 11 цифр
    assert validate_okato("1234567") == False  # 7 цифр
    assert validate_okato("123456789") == False  # 9 цифр
    assert validate_okato("abcdefgh") == False  # Буквы
    print("✓ test_okato passed")

def test_oktmo():
    """Тест валидации ОКТМО"""
    assert validate_oktmo("45375000") == True  # 8 цифр
    assert validate_oktmo("45375000000") == True  # 11 цифр
    assert validate_oktmo("1234567") == False  # 7 цифр
    assert validate_oktmo("123456789") == False  # 9 цифр
    assert validate_oktmo("abcdefgh") == False  # Буквы
    print("✓ test_oktmo passed")

if __name__ == "__main__":
    test_bik()
    test_ks()
    test_rs()
    test_snils()
    test_okato()
    test_oktmo()
    print("\n✅ Все расширенные тесты валидаторов пройдены!")
