from datetime import date
from typing import List
from decimal import Decimal
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from ..core.money import to_decimal, round_money, Money
from .invoice import Client
from .fonts import register_fonts, get_font_name

register_fonts()

class ContractGenerator:
    """Генератор договора оказания услуг"""
    
    def __init__(
        self,
        number: str,
        date: date = None,
        from_company: str = "",
        from_inn: str = "",
        from_address: str = "",
        to_client: Client = None,
        service_description: str = "",
        price: Money = None,
        deadline_days: int = 30,
    ):
        self.number = number
        self.date = date or date.today()
        self.from_company = from_company
        self.from_inn = from_inn
        self.from_address = from_address
        self.to_client = to_client
        self.service_description = service_description
        self.price = to_decimal(price) if price else Money("0")
        self.deadline_days = deadline_days

    def generate(self, filename: str):
        """Генерирует PDF договора"""
        doc = SimpleDocTemplate(
            filename,
            pagesize=A4,
            rightMargin=20*mm,
            leftMargin=20*mm,
            topMargin=20*mm,
            bottomMargin=20*mm
        )
        
        styles = getSampleStyleSheet()
        
        # Кастомные стили с поддержкой кириллицы
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontName=get_font_name(bold=True),
            fontSize=14,
            alignment=TA_CENTER,
            spaceAfter=12
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontName=get_font_name(bold=True),
            fontSize=12,
            alignment=TA_LEFT,
            spaceAfter=6,
            spaceBefore=12
        )
        
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['Normal'],
            fontName=get_font_name(),
            fontSize=10,
            alignment=TA_JUSTIFY,
            leading=14
        )
        
        story = []
        
        # Заголовок
        story.append(Paragraph(f"ДОГОВОР ОКАЗАНИЯ УСЛУГ № {self.number}", title_style))
        story.append(Paragraph(f"от {self.date.strftime('%d.%m.%Y')} г.", title_style))
        story.append(Spacer(1, 10*mm))
        
        # Преамбула
        story.append(Paragraph(
            f"<b>{self.from_company}</b>, именуемый в дальнейшем «Исполнитель», "
            f"в лице _________________, действующего на основании _________________, "
            f"с одной стороны, и "
            f"<b>{self.to_client.name if self.to_client else '_______________'}</b>, "
            f"именуемый в дальнейшем «Заказчик», в лице _________________, "
            f"действующего на основании _________________, с другой стороны, "
            f"заключили настоящий договор о нижеследующем:",
            body_style
        ))
        story.append(Spacer(1, 5*mm))
        
        # 1. Предмет договора
        story.append(Paragraph("1. ПРЕДМЕТ ДОГОВОРА", heading_style))
        story.append(Paragraph(
            f"1.1. Исполнитель обязуется оказать Заказчику следующие услуги: "
            f"<b>{self.service_description}</b>.",
            body_style
        ))
        story.append(Paragraph(
            "1.2. Заказчик обязуется принять и оплатить оказанные услуги.",
            body_style
        ))
        story.append(Spacer(1, 3*mm))
        
        # 2. Стоимость и порядок расчётов
        story.append(Paragraph("2. СТОИМОСТЬ УСЛУГ И ПОРЯДОК РАСЧЁТОВ", heading_style))
        story.append(Paragraph(
            f"2.1. Стоимость услуг по настоящему договору составляет "
            f"<b>{self.price:,.2f} ₽</b> (НДС не облагается).",
            body_style
        ))
        story.append(Paragraph(
            "2.2. Оплата производится в течение 5 (пяти) банковских дней "
            "с момента подписания акта об оказании услуг.",
            body_style
        ))
        story.append(Spacer(1, 3*mm))
        
        # 3. Сроки
        story.append(Paragraph("3. СРОКИ ОКАЗАНИЯ УСЛУГ", heading_style))
        story.append(Paragraph(
            f"3.1. Исполнитель обязуется оказать услуги в течение "
            f"<b>{self.deadline_days} (_______________) календарных дней</b> "
            f"с момента подписания настоящего договора.",
            body_style
        ))
        story.append(Spacer(1, 3*mm))
        
        # 4. Реквизиты сторон
        story.append(Paragraph("4. РЕКВИЗИТЫ СТОРОН", heading_style))
        
        # Таблица реквизитов
        requisites_data = [
            ['Исполнитель', 'Заказчик'],
            [self.from_company, self.to_client.name if self.to_client else ''],
            [f'ИНН: {self.from_inn}', f'ИНН: {self.to_client.inn if self.to_client else ""}'],
            [f'Адрес: {self.from_address}', f'Адрес: {self.to_client.address if self.to_client else ""}'],
        ]
        
        req_table = Table(requisites_data, colWidths=[80*mm, 80*mm])
        req_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, 0), get_font_name(bold=True)),
            ('FONTNAME', (0, 1), (-1, -1), get_font_name()),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 0.5, 'black'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('PADDING', (0, 0), (-1, -1), 4),
        ]))
        story.append(req_table)
        story.append(Spacer(1, 10*mm))
        
        # Подписи
        story.append(Paragraph("5. ПОДПИСИ СТОРОН", heading_style))
        story.append(Spacer(1, 10*mm))
        
        signatures_data = [
            ['Исполнитель: _________________', 'Заказчик: _________________'],
            ['М.П.', 'М.П.'],
        ]
        sig_table = Table(signatures_data, colWidths=[80*mm, 80*mm])
        sig_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), get_font_name()),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ]))
        story.append(sig_table)
        
        doc.build(story)
        print(f"✅ Договор сохранён: {filename}")
