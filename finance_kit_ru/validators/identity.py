"""
Валидаторы персональных и территориальных идентификаторов
"""

def validate_snils(snils: str) -> bool:
    """
    Проверка СНИЛС (Страховой Номер Индивидуального Лицевого Счёта)
    - Формат: XXX-XXX-XXX YY
    - 11 цифр
    - Последние 2 цифры — контрольное число
    """
    if not isinstance(snils, str):
        snils = str(snils)
    
    # Убираем пробелы и дефисы
    snils = snils.replace("-", "").replace(" ", "")
    
    if len(snils) != 11:
        return False
    
    if not snils.isdigit():
        return False
    
    # Рассчитываем контрольную сумму
    number = snils[:9]
    control = int(snils[9:11])
    
    total = 0
    for i, digit in enumerate(number):
        total += int(digit) * (9 - i)
    
    # Если сумма < 100, контрольное число равно сумме
    # Если сумма >= 100, берём остаток от деления на 101
    if total < 100:
        calculated_control = total
    elif total == 100 or total == 101:
        calculated_control = 0
    else:
        calculated_control = total % 101
        if calculated_control == 100:
            calculated_control = 0
    
    return calculated_control == control


def validate_okato(okato: str) -> bool:
    """
    Проверка ОКАТО (Общероссийский Классификатор Административно-Территориальных Объектов)
    - 8 или 11 цифр
    """
    if not isinstance(okato, str):
        okato = str(okato)
    
    okato = okato.strip()
    
    if len(okato) not in [8, 11]:
        return False
    
    if not okato.isdigit():
        return False
    
    return True


def validate_oktmo(oktmo: str) -> bool:
    """
    Проверка ОКТМО (Общероссийский Классификатор Территорий Муниципальных Образований)
    - 8 или 11 цифр
    """
    if not isinstance(oktmo, str):
        oktmo = str(oktmo)
    
    oktmo = oktmo.strip()
    
    if len(oktmo) not in [8, 11]:
        return False
    
    if not oktmo.isdigit():
        return False
    
    return True
