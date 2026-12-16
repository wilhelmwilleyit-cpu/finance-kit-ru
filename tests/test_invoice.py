import sys
import os

# Правильно добавляем корень проекта в пути поиска
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from decimal import Decimal
from datetime import date
from finance_kit_ru import InvoiceGenerator, Client

def test_invoice_calculation():
    """Тест расчёта сумм счёта"""
    client = Client(
        name="ООО Ромашка",
        inn="7701234567",
        kpp="770101001",
        address="г. Москва, ул. Ленина, д. 1"
    )
    
    invoice = InvoiceGenerator(
        number="2026-042",
        date=date(2026, 12, 16),
        from_company="ИП Иванов И.И.",
        from_inn="771234567890",
        from_account="40702810123456789012",
        from_bank="ПАО Сбербанк",
        from_bik="044525225",
        from_corr_account="30101810400000000225",
        to_client=client
    )
    
    invoice.add_item("Разработка сайта", 50000, 1)
    invoice.add_item("Техническая поддержка", 15000, 2)
    invoice.add_item("Хостинг на год", 12000, 1)
    
    assert invoice.subtotal == Decimal("92000.00"), f"Ожидалось 92000.00, получено {invoice.subtotal}"
    assert invoice.vat == Decimal("0.00")
    assert invoice.total == Decimal("92000.00")
    print("✓ test_invoice_calculation passed")

def test_invoice_generation():
    """Тест генерации PDF с кириллицей"""
    client = Client(
        name="ООО Тест Кириллица",
        inn="7701234567",
        kpp="770101001",
        address="г. Москва, ул. Тестовая, д. 10"
    )
    
    invoice = InvoiceGenerator(
        number="2026-099",
        date=date(2026, 12, 16),
        from_company="ИП Иванов Иван Иванович",
        from_inn="771234567890",
        from_account="40702810123456789012",
        from_bank="ПАО Сбербанк",
        from_bik="044525225",
        from_corr_account="30101810400000000225",
        to_client=client
    )
    
    invoice.add_item("Разработка сайта", 50000, 1)
    invoice.add_item("Техническая поддержка", 15000, 2)
    
    test_file = "tests/test_invoice_cyrillic.pdf"
    invoice.generate(test_file)
    
    assert os.path.exists(test_file), f"Файл {test_file} не создан"
    assert os.path.getsize(test_file) > 0, "Файл пустой"
    assert invoice.total == Decimal("80000.00")
    
    os.remove(test_file)
    print("✓ test_invoice_generation passed")

def test_invoice_with_float_input():
    """Тест передачи float значений (должны конвертироваться в Decimal)"""
    invoice = InvoiceGenerator(
        number="2026-100",
        date=date(2026, 12, 16),
        from_company="Тест",
        from_inn="1234567890"
    )
    
    invoice.add_item("Услуга", 10000.50, 2)
    
    assert invoice.total == Decimal("20001.00"), f"Ожидалось 20001.00, получено {invoice.total}"
    print("✓ test_invoice_with_float_input passed")

def test_invoice_empty():
    """Тест пустого счёта"""
    invoice = InvoiceGenerator(
        number="2026-000",
        date=date(2026, 12, 16),
        from_company="Тест",
        from_inn="1234567890"
    )
    
    assert invoice.total == Decimal("0.00")
    assert invoice.subtotal == Decimal("0.00")
    print("✓ test_invoice_empty passed")

if __name__ == "__main__":
    test_invoice_calculation()
    test_invoice_generation()
    test_invoice_with_float_input()
    test_invoice_empty()
    print("\n✅ Все тесты счетов пройдены!")
