from datetime import date
from typing import List, Dict
from decimal import Decimal
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from ..core.money import to_decimal, round_money, Money
from .fonts import register_fonts, get_font_name

# Регистрируем шрифты при импорте
register_fonts()

class Client:
    def __init__(self, name: str, inn: str, kpp: str = "", address: str = ""):
        self.name = name
        self.inn = inn
        self.kpp = kpp
        self.address = address

class Item:
    def __init__(self, name: str, price, quantity: int = 1):
        self.name = name
        self.price = to_decimal(price)
        self.quantity = quantity
        self.total = round_money(self.price * self.quantity)

class InvoiceGenerator:
    def __init__(
        self,
        number: str,
        date: date = None,
        from_company: str = "",
        from_inn: str = "",
        from_account: str = "",
        from_bank: str = "",
        from_bik: str = "",
        from_corr_account: str = "",
        to_client: Client = None,
    ):
        self.number = number
        self.date = date or date.today()
        self.from_company = from_company
        self.from_inn = from_inn
        self.from_account = from_account
        self.from_bank = from_bank
        self.from_bik = from_bik
        self.from_corr_account = from_corr_account
        self.to_client = to_client
        self.items: List[Item] = []
        self._subtotal = Money("0")
        self._vat = Money("0")
        self._total = Money("0")

    def add_item(self, name: str, price, quantity: int = 1):
        item = Item(name, price, quantity)
        self.items.append(item)
        self._recalculate()

    def _recalculate(self):
        self._subtotal = round_money(sum((item.total for item in self.items), Money("0")))
        self._vat = Money("0")
        self._total = self._subtotal + self._vat

    @property
    def subtotal(self) -> Money:
        return self._subtotal

    @property
    def vat(self) -> Money:
        return self._vat

    @property
    def total(self) -> Money:
        return self._total

    def generate(self, filename: str):
        """Генерирует PDF-счёт"""
        c = canvas.Canvas(filename, pagesize=A4)
        width, height = A4
        
        # Отладка: проверяем, какой шрифт реально используется
        font_normal = get_font_name(bold=False)
        font_bold = get_font_name(bold=True)
        print(f"🔍 [Invoice] Используемые шрифты: Normal='{font_normal}', Bold='{font_bold}'")
        
        # Заголовок
        c.setFont(font_bold, 16)
        c.drawString(20*mm, height - 20*mm, f"Счёт № {self.number} от {self.date.strftime('%d.%m.%Y')}")
        
        # Реквизиты поставщика
        c.setFont(font_bold, 10)
        c.drawString(20*mm, height - 35*mm, "Поставщик:")
        c.setFont(font_normal, 10)
        c.drawString(20*mm, height - 42*mm, self.from_company)
        c.drawString(20*mm, height - 48*mm, f"ИНН: {self.from_inn}")
        c.drawString(20*mm, height - 54*mm, f"Р/с: {self.from_account}")
        c.drawString(20*mm, height - 60*mm, f"Банк: {self.from_bank}")
        c.drawString(20*mm, height - 66*mm, f"БИК: {self.from_bik}")
        c.drawString(20*mm, height - 72*mm, f"К/с: {self.from_corr_account}")
        
        # Реквизиты клиента
        if self.to_client:
            c.setFont(font_bold, 10)
            c.drawString(20*mm, height - 90*mm, "Покупатель:")
            c.setFont(font_normal, 10)
            c.drawString(20*mm, height - 97*mm, self.to_client.name)
            c.drawString(20*mm, height - 103*mm, f"ИНН: {self.to_client.inn}")
            if self.to_client.kpp:
                c.drawString(20*mm, height - 109*mm, f"КПП: {self.to_client.kpp}")
            if self.to_client.address:
                c.drawString(20*mm, height - 115*mm, f"Адрес: {self.to_client.address}")
        
        # Таблица товаров/услуг
        y_pos = height - 135*mm
        c.setFont(font_bold, 10)
        c.drawString(20*mm, y_pos, "№")
        c.drawString(30*mm, y_pos, "Наименование")
        c.drawString(120*mm, y_pos, "Цена")
        c.drawString(145*mm, y_pos, "Кол-во")
        c.drawString(165*mm, y_pos, "Сумма")
        
        y_pos -= 7*mm
        c.setFont(font_normal, 10)
        for i, item in enumerate(self.items, 1):
            c.drawString(20*mm, y_pos, str(i))
            c.drawString(30*mm, y_pos, item.name)
            c.drawString(120*mm, y_pos, f"{item.price:,.2f} ₽")
            c.drawString(145*mm, y_pos, str(item.quantity))
            c.drawString(165*mm, y_pos, f"{item.total:,.2f} ₽")
            y_pos -= 7*mm
        
        # Итого
        y_pos -= 5*mm
        c.setFont(font_bold, 12)
        c.drawString(120*mm, y_pos, "Итого:")
        c.drawString(165*mm, y_pos, f"{self.total:,.2f} ₽")
        
        c.save()
        print(f"✅ Счёт сохранён: {filename}")
