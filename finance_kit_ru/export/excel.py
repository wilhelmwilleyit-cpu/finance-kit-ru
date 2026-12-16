from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from decimal import Decimal
from typing import Dict, List

def _format_money(value) -> str:
    """Форматирует Decimal в строку с разделителями"""
    if isinstance(value, Decimal):
        return f"{value:,.2f} ₽".replace(",", " ")
    return str(value)

def export_salary_to_excel(salaries: List[Dict], filename: str):
    """Экспортирует список расчётов зарплаты в Excel"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Расчёт зарплаты"
    
    # Заголовки
    headers = ["Сотрудник", "Оклад (Gross)", "НДФЛ (13%)", "На руки (Net)", "Взносы ПФР", "Взносы ФСС", "Взносы ФФОМС", "Итого затрат"]
    ws.append(headers)
    
    # Стилизация заголовков
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
    for cell in ws[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")
        
    # Данные
    for s in salaries:
        ws.append([
            s.get("employee_name", "Сотрудник"),
            _format_money(s["gross"]),
            _format_money(s["ndfl"]),
            _format_money(s["net_to_employee"]),
            _format_money(s["insurance_breakdown"]["pfr"]),
            _format_money(s["insurance_breakdown"]["fss"]),
            _format_money(s["insurance_breakdown"]["foms"]),
            _format_money(s["total_employer_cost"])
        ])
        
    # Автоширина столбцов
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        ws.column_dimensions[column_letter].width = max_length + 2
        
    wb.save(filename)
    print(f"✅ Excel файл сохранён: {filename}")

def export_tax_to_excel(tax_reports: List[Dict], filename: str):
    """Экспортирует отчёты по налогам ИП в Excel"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Налоги ИП"
    
    headers = ["Режим", "Доход", "Начислено налога", "Вычет (взносы)", "К уплате", "Дедлайн"]
    ws.append(headers)
    
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
    for cell in ws[1]:
        cell.font = header_font
        cell.fill = header_fill
        
    for t in tax_reports:
        ws.append([
            t.get("regime", "УСН"),
            _format_money(t["total_income"]),
            _format_money(t["tax_amount"]),
            _format_money(t["insurance_deduction"]),
            _format_money(t["tax_to_pay"]),
            t.get("deadline", "-")
        ])
        
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        ws.column_dimensions[column_letter].width = max_length + 2
        
    wb.save(filename)
    print(f"✅ Excel файл сохранён: {filename}")
