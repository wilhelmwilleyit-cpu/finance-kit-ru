
from datetime import date, timedelta
from dataclasses import dataclass, field
from typing import List, Dict
from collections import defaultdict

@dataclass
class Payment:
    """Выплата сотруднику"""
    employee_name: str
    payment_date: date
    income_amount: float
    ndfl_amount: float
    payment_type: str = "salary"  # salary, bonus, vacation, sickleave

@dataclass
class NDFL6Calculator:
    """
    Калькулятор для формирования расчёта 6-НДФЛ
    
    Раздел 1: Обобщённые данные по обязательствам налогового агента
    Раздел 2: Расчёт сумм налога на доходы физических лиц
    """
    
    year: int = 2026
    payments: List[Payment] = field(default_factory=list)
    
    # Ставки НДФЛ
    NDFL_RATES = {
        "resident": 0.13,      # Налоговые резиденты РФ
        "non_resident": 0.30,  # Налоговые нерезиденты
        "dividend": 0.13,      # Дивиденды
    }
    
    # Коды доходов (по справочнику ФНС)
    INCOME_CODES = {
        "salary": 2000,        # Заработная плата
        "bonus": 2003,         # Премии
        "vacation": 2012,      # Отпускные
        "sickleave": 2010,     # Больничные
        "material_aid": 2760,  # Материальная помощь
    }
    
    # Коды вычетов
    DEDUCTION_CODES = {
        "standard_child": 126,     # Стандартный вычет на детей
        "standard_employee": 103,  # Стандартный вычет сотрудника
    }
    
    def add_payment(self, employee_name: str, payment_date: date, 
                   income_amount: float, ndfl_amount: float, 
                   payment_type: str = "salary"):
        """Добавить выплату сотруднику"""
        if not isinstance(payment_date, date):
            payment_date = date.fromisoformat(payment_date)
            
        payment = Payment(
            employee_name=employee_name,
            payment_date=payment_date,
            income_amount=income_amount,
            ndfl_amount=ndfl_amount,
            payment_type=payment_type
        )
        self.payments.append(payment)
    
    def get_ndfl_deadline(self, payment_date: date) -> date:
        """
        Рассчитать срок перечисления НДФЛ
        С 2024 года: не позднее следующего рабочего дня после выплаты
        """
        deadline = payment_date + timedelta(days=1)
        
        # Если попал на выходной — переносим на понедельник
        while deadline.weekday() >= 5:  # 5 = суббота, 6 = воскресенье
            deadline += timedelta(days=1)
            
        return deadline
    
    def calculate_section1(self, quarter: int) -> Dict:
        """
        Раздел 1: Обобщённые данные
        
        Показывает нарастающим итогом с начала года:
        - Сумма дохода
        - Сумма налога исчисленного
        - Сумма налога удержанного
        - Сумма налога перечисленного
        """
        quarter_end = date(self.year, quarter * 3, 30 if quarter in [2, 3] else 31)
        year_start = date(self.year, 1, 1)
        
        # Фильтруем выплаты за период с начала года до конца квартала
        relevant_payments = [
            p for p in self.payments
            if year_start <= p.payment_date <= quarter_end
        ]
        
        total_income = sum(p.income_amount for p in relevant_payments)
        total_ndfl_assessed = sum(p.ndfl_amount for p in relevant_payments)
        total_ndfl_withheld = total_ndfl_assessed  # Упрощённо: удержали всё
        total_ndfl_transferred = total_ndfl_assessed  # Упрощённо: перечислили всё
        
        return {
            "section": 1,
            "quarter": quarter,
            "year": self.year,
            "total_income": round(total_income, 2),
            "ndfl_assessed": round(total_ndfl_assessed, 2),      # Исчислено
            "ndfl_withheld": round(total_ndfl_withheld, 2),      # Удержано
            "ndfl_transferred": round(total_ndfl_transferred, 2), # Перечислено
            "ndfl_not_transferred": 0,  # Не перечислено в срок
        }
    
    def calculate_section2(self, quarter: int) -> Dict:
        """
        Раздел 2: Детализация по датам
        
        Группирует выплаты по срокам перечисления НДФЛ
        """
        quarter_start = date(self.year, (quarter - 1) * 3 + 1, 1)
        quarter_end = date(self.year, quarter * 3, 30 if quarter in [2, 3] else 31)
        
        # Фильтруем выплаты за квартал
        quarter_payments = [
            p for p in self.payments
            if quarter_start <= p.payment_date <= quarter_end
        ]
        
        # Группируем по сроку перечисления
        by_deadline = defaultdict(lambda: {
            "income": 0,
            "ndfl": 0,
            "payments_count": 0
        })
        
        for payment in quarter_payments:
            deadline = self.get_ndfl_deadline(payment.payment_date)
            key = deadline.isoformat()
            
            by_deadline[key]["income"] += payment.income_amount
            by_deadline[key]["ndfl"] += payment.ndfl_amount
            by_deadline[key]["payments_count"] += 1
        
        # Формируем список строк для раздела 2
        rows = []
        for deadline_str, data in sorted(by_deadline.items()):
            rows.append({
                "deadline": deadline_str,
                "income_amount": round(data["income"], 2),
                "ndfl_amount": round(data["ndfl"], 2),
                "payments_count": data["payments_count"]
            })
        
        return {
            "section": 2,
            "quarter": quarter,
            "year": self.year,
            "rows": rows
        }
    
    def generate_full_report(self, quarter: int) -> Dict:
        """Полный отчёт 6-НДФЛ (оба раздела)"""
        return {
            "title": f"Расчёт 6-НДФЛ за {quarter} квартал {self.year} года",
            "section1": self.calculate_section1(quarter),
            "section2": self.calculate_section2(quarter),
        }
    
    def calculate_ndfl_for_payment(self, income: float, is_resident: bool = True) -> float:
        """Рассчитать сумму НДФЛ для выплаты"""
        rate = self.NDFL_RATES["resident"] if is_resident else self.NDFL_RATES["non_resident"]
        return round(income * rate, 2)
