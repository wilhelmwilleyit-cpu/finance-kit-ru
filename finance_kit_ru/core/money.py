from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

# Тип Money для аннотаций
Money = Decimal

def to_decimal(value) -> Decimal:
    """Безопасно конвертирует int, float или str в Decimal"""
    if isinstance(value, Decimal):
        return value
    # Конвертируем float в str, чтобы избежать ошибок точности (0.1 + 0.2)
    return Decimal(str(value))

def round_money(value: Decimal) -> Decimal:
    """Бухгалтерское округление до 2 знаков (до копеек)"""
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
