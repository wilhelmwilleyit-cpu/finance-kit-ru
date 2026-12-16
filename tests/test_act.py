import sys
sys.path.insert(0, '..')
from decimal import Decimal
from datetime import date
from finance_kit_ru import ActGenerator, Client

def test_act_generation():
    client = Client(
        name="ООО Ромашка",
        inn="7701234567",
        kpp="770101001",
        address="г. Москва, ул. Ленина, д. 1"
    )
    
    act = ActGenerator(
        number="2026-001",
        date=date(2026, 12, 16),
        from_company="ИП Иванов И.И.",
        to_client=client
    )
    
    act.add_item("Разработка сайта", 50000, 1)
    act.add_item("Техническая поддержка", 15000, 2)
    
    act.generate("test_act.pdf")
    
    assert act.total == Decimal("80000.00")
    print("✓ test_act_generation passed")

if __name__ == "__main__":
    test_act_generation()
    print("\n✅ Тесты актов пройдены!")
