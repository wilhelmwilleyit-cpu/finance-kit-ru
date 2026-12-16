"""Генератор валидных номеров для тестов"""

def generate_valid_unp():
    """Генерирует валидный УНП Беларуси"""
    import random
    weights1 = [29, 23, 19, 17, 13, 7, 5, 3]
    
    while True:
        digits = [random.randint(0, 9) for _ in range(8)]
        
        total = sum(digits[i] * weights1[i] for i in range(8))
        remainder = total % 11
        
        if remainder < 10:
            control_digit = remainder
        else:
            weights2 = [29, 23, 19, 17, 13, 7, 5, 3, 1]
            digits_with_zero = digits + [0]
            total2 = sum(digits_with_zero[i] * weights2[i] for i in range(9))
            remainder2 = total2 % 11
            control_digit = remainder2 if remainder2 < 10 else 0
        
        return ''.join(map(str, digits)) + str(control_digit)


def generate_valid_iin_kz():
    """Генерирует валидный ИИН Казахстана с правильными контрольными цифрами"""
    import random
    
    while True:
        # Генерируем первые 10 цифр (C1..C10)
        digits = [random.randint(0, 9) for _ in range(10)]
        
        # === Рассчитываем K1 (11-я цифра) из первых 10 цифр ===
        weights1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        total1 = sum(digits[i] * weights1[i] for i in range(10))
        remainder1 = total1 % 11
        
        if remainder1 < 10:
            k1 = remainder1
        else:
            weights2 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1]
            total2 = sum(digits[i] * weights2[i] for i in range(10))
            remainder2 = total2 % 11
            k1 = remainder2
        
        digits.append(k1)
        
        # === Рассчитываем K2 (12-я цифра) из первых 11 цифр ===
        weights3 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2]
        total3 = sum(digits[i] * weights3[i] for i in range(11))
        remainder3 = total3 % 11
        
        if remainder3 < 10:
            k2 = remainder3
        else:
            weights4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
            total4 = sum(digits[i] * weights4[i] for i in range(11))
            remainder4 = total4 % 11
            k2 = remainder4
        
        digits.append(k2)
        
        return ''.join(map(str, digits))


if __name__ == "__main__":
    unp = generate_valid_unp()
    iin = generate_valid_iin_kz()
    print(f"Валидный УНП Беларуси: {unp}")
    print(f"Валидный ИИН Казахстана: {iin}")
    
    # Проверяем, что они действительно валидные
    import sys
    sys.path.insert(0, '..')
    from finance_kit_ru import validate_unp, validate_iin_kz
    print(f"УНП валиден: {validate_unp(unp)}")
    print(f"ИИН валиден: {validate_iin_kz(iin)}")
