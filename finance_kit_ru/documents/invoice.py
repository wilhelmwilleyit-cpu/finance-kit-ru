from datetime import date
from dataclasses import dataclass, field
from typing import List
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

@dataclass
class Client:
    name: str
    inn: str
    kpp: str = ""
    address: str = ""

@dataclass
class Item:
    name: str
    price: float
    quantity: int = 1
    
    @property
    def total(self) -> float:
        return self.price * self.quantity

@dataclass
class InvoiceGenerator:
    number: str
    date: date = field(default_factory=date.today)
    from_company: str = "ИП Иванов И.И."
    from_inn: str = "123456789012"
    from_kpp: str = ""
    from_account: str = "40702810123456789012"
    from_bank: str = "ПАО Сбербанк"
    from_bik: str = "044525225"
    from_corr_account: str = "30101810400000000225"
    
    to_client: Client = None
    items: List[Item] = field(default_factory=list)
    
    def add_item(self, name: str, price: float, quantity: int = 1):
        self.items.append(Item(name, price, quantity))
    
    @property
    def subtotal(self) -> float:
        return sum(item.total for item in self.items)
    
    @property
    def vat(self) -> float:
        return 0  # Без НДС для упрощения
    
    @property
    def total(self) -> float:
        return self.subtotal + self.vat
    
    def generate(self, filename: str):
        """Генерация PDF-счета"""
        doc = SimpleDocTemplate(filename, pagesize=A4, 
                               rightMargin=2*cm, leftMargin=2*cm,
                               topMargin=2*cm, bottomMargin=2*cm)
        
        story = []
        styles = getSampleStyleSheet()
        
        # Заголовок
        title = Paragraph(f"<b>Счёт № {self.number} от {self.date.strftime('%d.%m.%Y')}</b>", 
                         styles['Heading1'])
        story.append(title)
        story.append(Spacer(1, 0.5*cm))
        
        # Поставщик
        supplier_data = [
            ["Поставщик:", self.from_company],
            ["ИНН:", self.from_inn],
            ["Р/с:", self.from_account],
            ["Банк:", self.from_bank],
            ["БИК:", self.from_bik],
            ["К/с:", self.from_corr_account],
        ]
        
        if self.to_client:
            # Покупатель
            buyer_data = [
                ["Покупатель:", self.to_client.name],
                ["ИНН:", self.to_client.inn],
            ]
            if self.to_client.kpp:
                buyer_data.append(["КПП:", self.to_client.kpp])
            if self.to_client.address:
                buyer_data.append(["Адрес:", self.to_client.address])
            
            buyer_table = Table(buyer_data, colWidths=[3*cm, 12*cm])
            buyer_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ]))
            story.append(buyer_table)
            story.append(Spacer(1, 0.5*cm))
        
        supplier_table = Table(supplier_data, colWidths=[3*cm, 12*cm])
        supplier_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(supplier_table)
        story.append(Spacer(1, 0.5*cm))
        
        # Таблица товаров/услуг
        table_data = [
            ["№", "Наименование", "Кол-во", "Цена", "Сумма"],
        ]
        
        for idx, item in enumerate(self.items, 1):
            table_data.append([
                str(idx),
                item.name,
                str(item.quantity),
                f"{item.price:,.2f} ₽",
                f"{item.total:,.2f} ₽",
            ])
        
        # Итого
        table_data.append(["", "", "", "Итого:", f"{self.total:,.2f} ₽"])
        
        items_table = Table(table_data, colWidths=[1*cm, 8*cm, 2*cm, 2.5*cm, 2.5*cm])
        items_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -2), colors.beige),
            ('GRID', (0, 0), (-1, -2), 1, colors.black),
            ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, -1), (-1, -1), 10),
            ('LINEABOVE', (0, -1), (-1, -1), 2, colors.black),
        ]))
        
        story.append(items_table)
        story.append(Spacer(1, 1*cm))
        
        # Подпись
        signature = Paragraph(f"<b>Всего к оплате: {self.total:,.2f} ₽</b>", styles['Heading2'])
        story.append(signature)
        
        doc.build(story)
        print(f"✅ Счёт сохранён: {filename}")
