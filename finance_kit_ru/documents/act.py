from datetime import date
from typing import List
from decimal import Decimal
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from ..core.money import to_decimal, round_money, Money
from .invoice import Client, Item
from .fonts import get_font_name

class ActGenerator:
    def __init__(
        self,
        number: str,
        date: date = None,
        from_company: str = "",
        to_client: Client = None,
    ):
        self.number = number
        self.date = date or date.today()
        self.from_company = from_company
        self.to_client = to_client
        self.items: List[Item] = []
        self._total = Money("0")

    def add_item(self, name: str, price, quantity: int = 1):
        item = Item(name, price, quantity)
        self.items.append(item)
        self._total = round_money(sum((i.total for i in self.items), Money("0")))

    @property
    def total(self) -> Money:
        return self._total

    def generate(self, filename: str):
        """Генерирует PDF акта выполненных работ"""
        c = canvas.Canvas(filename, pagesize=A4)
        width, height = A4
        
        # Заголовок
        c.setFont(get_font_name(bold=True), 16)
        c.drawString(20*mm, height - 20*mm, f"Акт № {self.number} от {self.date.strftime('%d.%m.%Y')}")
        
        c.setFont(get_font_name(), 11)
        c.drawString(20*mm, height - 35*mm, "о выполненных работах (оказанных услугах)")
        
        # Преамбула
        y_pos = height - 55*mm
        c.setFont(get_font_name(), 10)
        text = f"{self.from_company} (далее — Исполнитель) и {self.to_client.name if self.to_client else '___'} (далее — Заказчик) составили настоящий акт о том, что Исполнитель выполнил следующие работы (оказал услуги):"
        
        # Перенос длинного текста
        lines = self._wrap_text(text, width - 40*mm, c)
        for line in lines:
            c.drawString(20*mm, y_pos, line)
            y_pos -= 6*mm
        
        # Таблица
        y_pos -= 10*mm
        c.setFont(get_font_name(bold=True), 10)
        c.drawString(20*mm, y_pos, "№")
        c.drawString(30*mm, y_pos, "Наименование работ/услуг")
        c.drawString(120*mm, y_pos, "Цена")
        c.drawString(145*mm, y_pos, "Кол-во")
        c.drawString(165*mm, y_pos, "Сумма")
        
        y_pos -= 7*mm
        c.setFont(get_font_name(), 10)
        for i, item in enumerate(self.items, 1):
            c.drawString(20*mm, y_pos, str(i))
            c.drawString(30*mm, y_pos, item.name)
            c.drawString(120*mm, y_pos, f"{item.price:,.2f} ₽")
            c.drawString(145*mm, y_pos, str(item.quantity))
            c.drawString(165*mm, y_pos, f"{item.total:,.2f} ₽")
            y_pos -= 7*mm
        
        # Итого
        y_pos -= 5*mm
        c.setFont(get_font_name(bold=True), 12)
        c.drawString(120*mm, y_pos, "Итого:")
        c.drawString(165*mm, y_pos, f"{self.total:,.2f} ₽")
        
        # Подписи
        y_pos -= 20*mm
        c.setFont(get_font_name(), 10)
        c.drawString(20*mm, y_pos, "Исполнитель: _________________")
        c.drawString(110*mm, y_pos, "Заказчик: _________________")
        
        c.save()
        print(f"✅ Акт сохранён: {filename}")

    def _wrap_text(self, text: str, max_width: float, c: canvas.Canvas) -> List[str]:
        """Разбивает длинный текст на строки"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            if c.stringWidth(test_line, get_font_name(), 10) <= max_width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return lines
