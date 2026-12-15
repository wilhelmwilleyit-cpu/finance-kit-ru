import sys
sys.path.insert(0, '..')

from finance_kit_ru import validate_inn, validate_kpp, validate_ogrn

def test_inn_valid():
    assert validate_inn("7707083893") == True     # МТС (юрлицо)
    assert validate_inn("772816897110") == True   # Валидный ИНН физлица (рассчитан по алгоритму)
    print("✓ test_inn_valid passed")

def test_inn_invalid():
    assert validate_inn("1234567890") == False
    assert validate_inn("123") == False
    assert validate_inn("abcdefghij") == False
    assert validate_inn("772816897182") == False  # Наш старый "фейковый" ИНН
    print("✓ test_inn_invalid passed")

def test_kpp_valid():
    assert validate_kpp("770101001") == True
    assert validate_kpp("7701AB001") == True
    print("✓ test_kpp_valid passed")

def test_kpp_invalid():
    assert validate_kpp("123") == False
    assert validate_kpp("1234567890") == False
    print("✓ test_kpp_invalid passed")

def test_ogrn_valid():
    assert validate_ogrn("1027700132195") == True
    print("✓ test_ogrn_valid passed")

def test_ogrn_invalid():
    assert validate_ogrn("1234567890123") == False
    assert validate_ogrn("123") == False
    print("✓ test_ogrn_invalid passed")

if __name__ == "__main__":
    test_inn_valid()
    test_inn_invalid()
    test_kpp_valid()
    test_kpp_invalid()
    test_ogrn_valid()
    test_ogrn_invalid()
    print("\n✅ Все тесты валидации пройдены!")
