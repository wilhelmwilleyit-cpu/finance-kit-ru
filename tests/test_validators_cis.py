import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from finance_kit_ru import validate_unp, validate_iin_kz, validate_bin_kz
from generate_test_numbers import generate_valid_unp, generate_valid_iin_kz

def test_unp_belarus():
    """Тест валидации УНП Беларуси"""
    # Генерируем валидный УНП
    valid_unp = generate_valid_unp()
    assert validate_unp(valid_unp) == True, f"Сгенерированный УНП {valid_unp} должен быть валидным"
    
    # Делаем его невалидным, изменив последнюю цифру
    invalid_unp = valid_unp[:-1] + str((int(valid_unp[-1]) + 1) % 10)
    assert validate_unp(invalid_unp) == False, f"УНП {invalid_unp} должен быть невалидным"
    
    # Неверная длина
    assert validate_unp("12345678") == False
    print("✓ test_unp_belarus passed")

def test_iin_kazakhstan():
    """Тест валидации ИИН Казахстана"""
    # Генерируем валидный ИИН
    valid_iin = generate_valid_iin_kz()
    assert validate_iin_kz(valid_iin) == True, f"Сгенерированный ИИН {valid_iin} должен быть валидным"
    
    # Делаем его невалидным
    invalid_iin = valid_iin[:-1] + str((int(valid_iin[-1]) + 1) % 10)
    assert validate_iin_kz(invalid_iin) == False, f"ИИН {invalid_iin} должен быть невалидным"
    
    # Неверная длина
    assert validate_iin_kz("12345678901") == False
    print("✓ test_iin_kazakhstan passed")

def test_bin_kazakhstan():
    """Тест валидации БИН Казахстана"""
    # БИН использует тот же алгоритм, что и ИИН
    valid_bin = generate_valid_iin_kz()  # Алгоритм идентичен
    assert validate_bin_kz(valid_bin) == True
    
    invalid_bin = valid_bin[:-1] + str((int(valid_bin[-1]) + 1) % 10)
    assert validate_bin_kz(invalid_bin) == False
    print("✓ test_bin_kazakhstan passed")

if __name__ == "__main__":
    test_unp_belarus()
    test_iin_kazakhstan()
    test_bin_kazakhstan()
    print("\n✅ Все тесты валидаторов СНГ пройдены!")
