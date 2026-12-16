from datetime import date
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from ..core.money import round_money, Money
from .ndfl6 import NDFL6Calculator
from .fonts import register_fonts, get_font_name

register_fonts()

class NDFL6ReportGenerator:
    """Генератор PDF-отчёта 6-НДФЛ"""
    
    def __init__(self, calculator: NDFL6Calculator, quarter: int):
        self.calculator = calculator
        self.quarter = quarter

    def generate(self, filename: str):
        """Генерирует PDF отчёт 6-НДФЛ"""
        doc = SimpleDocTemplate(
            filename,
            pagesize=A4,
            rightMargin=15*mm,
            leftMargin=15*mm,
            topMargin=15*mm,
            bottomMargin=15*mm
        )
        
        title_style = ParagraphStyle(
            'Title',
            fontName=get_font_name(bold=True),
            fontSize=14,
            alignment=TA_CENTER,
            spaceAfter=10
        )
        
        heading_style = ParagraphStyle(
            'Heading',
            fontName=get_font_name(bold=True),
            fontSize=12,
            alignment=TA_LEFT,
            spaceAfter=6,
            spaceBefore=10
        )
        
        body_style = ParagraphStyle(
            'Body',
            fontName=get_font_name(),
            fontSize=10,
            alignment=TA_LEFT
        )
        
        story = []
        
        # Заголовок
        story.append(Paragraph(
            f"Расчёт сумм НДФЛ, исчисленных и удержанных налоговым агентом (6-НДФЛ)",
            title_style
        ))
        story.append(Paragraph(
            f"за {self.quarter} квартал {self.calculator.year} года",
            title_style
        ))
        story.append(Spacer(1, 8*mm))
        
        # Раздел 1
        section1 = self.calculator.calculate_section1(self.quarter)
        story.append(Paragraph("Раздел 1. Общие суммы налога", heading_style))
        
        s1_data = [
            ['Показатель', 'Значение'],
            ['Общая сумма дохода', f"{section1['total_income']:,.2f} ₽"],
            ['НДФЛ исчисленный', f"{section1['ndfl_assessed']:,.2f} ₽"],
            ['НДФЛ удержанный', f"{section1['ndfl_withheld']:,.2f} ₽"],
            ['НДФЛ перечисленный', f"{section1['ndfl_transferred']:,.2f} ₽"],
            ['НДФЛ не перечисленный', f"{section1['ndfl_not_transferred']:,.2f} ₽"],
        ]
        
        s1_table = Table(s1_data, colWidths=[80*mm, 80*mm])
        s1_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, 0), get_font_name(bold=True)),
            ('FONTNAME', (0, 1), (-1, -1), get_font_name()),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 0.5, 'black'),
            ('BACKGROUND', (0, 0), (-1, 0), 'lightgrey'),
            ('PADDING', (0, 0), (-1, -1), 4),
        ]))
        story.append(s1_table)
        story.append(Spacer(1, 8*mm))
        
        # Раздел 2
        section2 = self.calculator.calculate_section2(self.quarter)
        story.append(Paragraph("Раздел 2. Сроки уплаты налога", heading_style))
        
        if section2['rows']:
            s2_data = [['Срок уплаты', 'Сумма дохода', 'Сумма НДФЛ', 'Кол-во выплат']]
            for row in section2['rows']:
                s2_data.append([
                    row['deadline'],
                    f"{row['income_amount']:,.2f} ₽",
                    f"{row['ndfl_amount']:,.2f} ₽",
                    str(row['payments_count'])
                ])
            
            s2_table = Table(s2_data, colWidths=[40*mm, 45*mm, 45*mm, 30*mm])
            s2_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, 0), get_font_name(bold=True)),
                ('FONTNAME', (0, 1), (-1, -1), get_font_name()),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('GRID', (0, 0), (-1, -1), 0.5, 'black'),
                ('BACKGROUND', (0, 0), (-1, 0), 'lightgrey'),
                ('PADDING', (0, 0), (-1, -1), 3),
            ]))
            story.append(s2_table)
        else:
            story.append(Paragraph("Нет данных за выбранный период", body_style))
        
        doc.build(story)
        print(f"✅ Отчёт 6-НДФЛ сохранён: {filename}")
