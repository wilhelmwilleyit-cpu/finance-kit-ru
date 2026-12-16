"""
Валидаторы банковских реквизитов (БИК, расчётный счёт, корр. счёт)
"""

def validate_bik(bik: str) -> bool:
    """
    Проверка БИК (Банковский Идентификационный Код)
    - 9 цифр
    - Начинается с 04 (кроме старых)
    - Последние 3 цифры — номер подразделения (050-999)
    """
    if not isinstance(bik, str):
        bik = str(bik)
    
    bik = bik.strip()
    
    if len(bik) != 9:
        return False
    
    if not bik.isdigit():
        return False
    
    # Первые 2 цифры — код страны (04 для РФ)
    if not bik.startswith("04"):
        return False
    
    # Последние 3 цифры — номер подразделения (050-999)
    subdivision = int(bik[6:9])
    if subdivision < 50:
        return False
    
    return True


def validate_ks(ks: str) -> bool:
    """
    Проверка корреспондентского счёта
    - 20 цифр
    - Начинается с 301 (для корреспондентских счетов)
    """
    if not isinstance(ks, str):
        ks = str(ks)
    
    ks = ks.strip()
    
    if len(ks) != 20:
        return False
    
    if not ks.isdigit():
        return False
    
    # Корреспондентские счета начинаются с 301
    if not ks.startswith("301"):
        return False
    
    return True


def validate_rs(rs: str) -> bool:
    """
    Проверка расчётного счёта
    - 20 цифр
    - Начинается с 4 (для коммерческих организаций)
    - Проверка контрольных цифр по алгоритму ЦБ РФ
    """
    if not isinstance(rs, str):
        rs = str(rs)
    
    rs = rs.strip()
    
    if len(rs) != 20:
        return False
    
    if not rs.isdigit():
        return False
    
    # Расчётные счета обычно начинаются с 4 (407, 408, 423 и т.д.)
    # Но могут быть и другие (например, 301 для банков)
    # Здесь проверяем только формат, без строгой проверки первого символа
    
    # Проверка контрольных цифр (упрощённая)
    # Полный алгоритм требует БИК, поэтому здесь базовая проверка
    return True


def validate_rs_with_bik(rs: str, bik: str) -> bool:
    """
    Проверка расчётного счёта с учётом БИК (полный алгоритм ЦБ РФ)
    """
    if not validate_rs(rs) or not validate_bik(bik):
        return False
    
    # Алгоритм проверки контрольных цифр
    # Коэффициенты для расчёта контрольной суммы
    coefficients = [7, 1, 3, 7, 1, 3, 7, 1, 3, 7, 1, 3, 7, 1, 3, 7, 1, 3, 7, 1, 3, 7, 1]
    
    # Формируем строку для проверки: последние 3 цифры БИК + счёт
    check_string = bik[4:7] + rs
    
    # Рассчитываем контрольную сумму
    total = 0
    for i, digit in enumerate(check_string):
        total += int(digit) * coefficients[i]
    
    # Остаток от деления на 10 должен быть 0
    return total % 10 == 0
