def validate_inn(inn: str) -> bool:
    """
    Проверка корректности ИНН по алгоритму ФНС России.
    
    Args:
        inn: Строка с ИНН (10 или 12 цифр)
    
    Returns:
        True если ИНН корректен, False иначе
    """
    inn = str(inn).strip()
    
    # Проверка длины
    if len(inn) not in [10, 12]:
        return False
    
    # Проверка что все цифры
    if not inn.isdigit():
        return False
    
    # Алгоритм проверки контрольных цифр
    if len(inn) == 10:
        # ИНН юридического лица (10 цифр)
        coefficients = [2, 4, 10, 3, 5, 9, 4, 6, 8]
        checksum = sum(int(inn[i]) * coefficients[i] for i in range(9)) % 11 % 10
        
        if checksum != int(inn[9]):
            return False
            
    elif len(inn) == 12:
        # ИНН физического лица (12 цифр)
        coefficients_10 = [7, 2, 4, 10, 3, 5, 9, 4, 6, 8]
        coefficients_11 = [3, 7, 2, 4, 10, 3, 5, 9, 4, 6, 8]
        
        checksum_10 = sum(int(inn[i]) * coefficients_10[i] for i in range(10)) % 11 % 10
        checksum_11 = sum(int(inn[i]) * coefficients_11[i] for i in range(11)) % 11 % 10
        
        if checksum_10 != int(inn[10]) or checksum_11 != int(inn[11]):
            return False
    
    return True


def validate_kpp(kpp: str) -> bool:
    """
    Проверка формата КПП (9 символов: 4 цифры + 2 буквы/цифры + 3 цифры)
    
    Args:
        kpp: Строка с КПП
    
    Returns:
        True если КПП корректен, False иначе
    """
    kpp = str(kpp).strip()
    
    if len(kpp) != 9:
        return False
    
    # Первые 4 символа - цифры
    if not kpp[:4].isdigit():
        return False
    
    # Последние 3 символа - цифры
    if not kpp[6:].isdigit():
        return False
    
    # Средние 2 символа - буквы или цифры
    if not kpp[4:6].isalnum():
        return False
    
    return True


def validate_ogrn(ogrn: str) -> bool:
    """
    Проверка корректности ОГРН/ОГРНИП (13 или 15 цифр)
    
    Args:
        ogrn: Строка с ОГРН
    
    Returns:
        True если ОГРН корректен, False иначе
    """
    ogrn = str(ogrn).strip()
    
    if len(ogrn) not in [13, 15]:
        return False
    
    if not ogrn.isdigit():
        return False
    
    # Проверка контрольной цифры (последняя цифра = остаток от деления числа без последней цифры на 11 или 13)
    if len(ogrn) == 13:
        check_number = int(ogrn[:-1]) % 11 % 10
    else:  # 15 цифр (ОГРНИП)
        check_number = int(ogrn[:-1]) % 13 % 10
    
    return check_number == int(ogrn[-1])
