"""
Валидаторы идентификаторов для стран СНГ (Беларусь, Казахстан)
"""

def validate_unp(unp: str) -> bool:
    """
    Проверка УНП (Учетный номер плательщика) Республики Беларусь.
    - 9 цифр
    - Проверка контрольной суммы по алгоритму Минского НИИ РИВШ
    """
    if not isinstance(unp, str):
        unp = str(unp)
    unp = unp.strip()
    
    if len(unp) != 9 or not unp.isdigit():
        return False
    
    digits = [int(c) for c in unp]
    
    # Веса для первого контрольного числа
    weights1 = [29, 23, 19, 17, 13, 7, 5, 3]
    total1 = sum(digits[i] * weights1[i] for i in range(8))
    remainder1 = total1 % 11
    
    if remainder1 < 10:
        check_digit = remainder1
    else:
        # Если остаток 10, пересчитываем с другими весами (включая контрольную)
        weights2 = [29, 23, 19, 17, 13, 7, 5, 3, 1]
        total2 = sum(digits[i] * weights2[i] for i in range(9))
        remainder2 = total2 % 11
        check_digit = remainder2 if remainder2 < 10 else 0
        
    return check_digit == digits[8]


def _validate_kz_12_digit_code(code: str) -> bool:
    """
    Внутренняя функция для проверки 12-значных кодов Казахстана (ИИН и БИН).
    
    Алгоритм:
    - K1 (11-я цифра) рассчитывается из C1..C10
    - K2 (12-я цифра) рассчитывается из C1..C10 + K1 (НЕ включая саму K2!)
    """
    if len(code) != 12 or not code.isdigit():
        return False
    
    digits = [int(c) for c in code]
    
    # === Проверка K1 (11-я цифра, индекс 10) ===
    # K1 рассчитывается из первых 10 цифр
    weights1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    total1 = sum(digits[i] * weights1[i] for i in range(10))
    remainder1 = total1 % 11
    
    if remainder1 < 10:
        expected_k1 = remainder1
    else:
        # Если остаток = 10, используем другие веса
        weights2 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1]
        total2 = sum(digits[i] * weights2[i] for i in range(10))
        remainder2 = total2 % 11
        expected_k1 = remainder2
    
    if digits[10] != expected_k1:
        return False
    
    # === Проверка K2 (12-я цифра, индекс 11) ===
    # K2 рассчитывается из первых 11 цифр (C1..C10 + K1)
    weights3 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2]
    total3 = sum(digits[i] * weights3[i] for i in range(11))
    remainder3 = total3 % 11
    
    if remainder3 < 10:
        expected_k2 = remainder3
    else:
        # Если остаток = 10, используем другие веса
        weights4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
        total4 = sum(digits[i] * weights4[i] for i in range(11))
        remainder4 = total4 % 11
        expected_k2 = remainder4
    
    if digits[11] != expected_k2:
        return False
    
    return True


def validate_iin_kz(iin: str) -> bool:
    """
    Проверка ИИН (Индивидуальный идентификационный номер) Казахстана.
    - 12 цифр
    - Проверка контрольных сумм
    """
    if not isinstance(iin, str):
        iin = str(iin)
    iin = iin.strip()
    return _validate_kz_12_digit_code(iin)


def validate_bin_kz(bin_code: str) -> bool:
    """
    Проверка БИН (Бизнес-идентификационный номер) Казахстана.
    - 12 цифр
    - Проверка контрольных сумм (алгоритм идентичен ИИН)
    """
    if not isinstance(bin_code, str):
        bin_code = str(bin_code)
    bin_code = bin_code.strip()
    return _validate_kz_12_digit_code(bin_code)
