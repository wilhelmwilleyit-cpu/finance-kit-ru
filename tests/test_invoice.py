import sys
sys.path.insert(0, '..')

from datetime import date
from finance_kit_ru import InvoiceGenerator, Client, Item

def test_invoice_calculation():
    client = Client(name="Тест", inn="1234567890")
    invoice = InvoiceGenerator(number="001", to_client=client)
    
    invoice.add_item("Услуга 1", 1000, 2)
    invoice.add_item("Услуга 2", 500, 1)
    
    assert invoice.subtotal == 2500
    assert invoice.total == 2500
    print("✓ test_invoice_calculation passed")

def test_invoice_generation():
    client = Client(name="Тест", inn="1234567890")
    invoice = InvoiceGenerator(number="001", to_client=client)
    invoice.add_item("Тест", 100, 1)
    
    invoice.generate("test_invoice.pdf")
    
    import os
    assert os.path.exists("test_invoice.pdf")
    os.remove("test_invoice.pdf")
    print("✓ test_invoice_generation passed")

if __name__ == "__main__":
    test_invoice_calculation()
    test_invoice_generation()
    print("\n✅ Все тесты счетов пройдены!")
