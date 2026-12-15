#!/usr/bin/env python3
"""Пример генерации PDF-счёта"""

import sys
sys.path.insert(0, '..')

from datetime import date
from finance_kit_ru import InvoiceGenerator, Client

# Создаём клиента
client = Client(
    name="ООО Ромашка",
    inn="7701234567",
    kpp="770101001",
    address="г. Москва, ул. Ленина, д. 1"
)

# Создаём счёт
invoice = InvoiceGenerator(
    number="2026-042",
    date=date(2026, 12, 16),
    from_company="ИП Иванов Иван Иванович",
    from_inn="771234567890",
    from_account="40702810123456789012",
    from_bank="ПАО Сбербанк",
    from_bik="044525225",
    from_corr_account="30101810400000000225",
    to_client=client
)

# Добавляем услуги
invoice.add_item("Разработка сайта", 50_000, 1)
invoice.add_item("Техническая поддержка, месяц", 15_000, 2)
invoice.add_item("Хостинг на год", 12_000, 1)

# Генерируем PDF
invoice.generate("invoice_2026_042.pdf")
print(f"\n💰 Итого к оплате: {invoice.total:,.2f} ₽")
