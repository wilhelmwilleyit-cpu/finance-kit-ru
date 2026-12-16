from datetime import date, timedelta
from dataclasses import dataclass, field
from typing import List, Dict
from collections import defaultdict
from ..core.money import to_decimal, round_money, Money

@dataclass
class Payment:
    employee_name: str
    payment_date: date
    income_amount: Money
    ndfl_amount: Money
    payment_type: str = "salary"

@dataclass
class NDFL6Calculator:
    year: int = 2026
    payments: List[Payment] = field(default_factory=list)
    
    def add_payment(self, employee_name: str, payment_date: date, 
                   income_amount, ndfl_amount, payment_type: str = "salary"):
        if not isinstance(payment_date, date):
            payment_date = date.fromisoformat(payment_date)
            
        payment = Payment(
            employee_name=employee_name,
            payment_date=payment_date,
            income_amount=to_decimal(income_amount),
            ndfl_amount=to_decimal(ndfl_amount),
            payment_type=payment_type
        )
        self.payments.append(payment)
    
    def get_ndfl_deadline(self, payment_date: date) -> date:
        deadline = payment_date + timedelta(days=1)
        while deadline.weekday() >= 5:
            deadline += timedelta(days=1)
        return deadline
    
    def calculate_section1(self, quarter: int) -> Dict:
        quarter_end = date(self.year, quarter * 3, 30 if quarter in [2, 3] else 31)
        year_start = date(self.year, 1, 1)
        
        relevant_payments = [p for p in self.payments if year_start <= p.payment_date <= quarter_end]
        
        total_income = sum((p.income_amount for p in relevant_payments), Money("0"))
        total_ndfl = sum((p.ndfl_amount for p in relevant_payments), Money("0"))
        
        return {
            "section": 1,
            "quarter": quarter,
            "year": self.year,
            "total_income": round_money(total_income),
            "ndfl_assessed": round_money(total_ndfl),
            "ndfl_withheld": round_money(total_ndfl),
            "ndfl_transferred": round_money(total_ndfl),
            "ndfl_not_transferred": Money("0"),
        }

    def calculate_section2(self, quarter: int) -> Dict:
        quarter_start = date(self.year, (quarter - 1) * 3 + 1, 1)
        quarter_end = date(self.year, quarter * 3, 30 if quarter in [2, 3] else 31)
        
        quarter_payments = [p for p in self.payments if quarter_start <= p.payment_date <= quarter_end]
        
        by_deadline = defaultdict(lambda: {"income": Money("0"), "ndfl": Money("0"), "count": 0})
        
        for p in quarter_payments:
            deadline = self.get_ndfl_deadline(p.payment_date)
            key = deadline.isoformat()
            by_deadline[key]["income"] += p.income_amount
            by_deadline[key]["ndfl"] += p.ndfl_amount
            by_deadline[key]["count"] += 1
            
        rows = [
            {
                "deadline": k,
                "income_amount": round_money(v["income"]),
                "ndfl_amount": round_money(v["ndfl"]),
                "payments_count": v["count"]
            }
            for k, v in sorted(by_deadline.items())
        ]
        
        return {"section": 2, "quarter": quarter, "year": self.year, "rows": rows}

    def generate_full_report(self, quarter: int) -> Dict:
        return {
            "title": f"Расчёт 6-НДФЛ за {quarter} квартал {self.year} года",
            "section1": self.calculate_section1(quarter),
            "section2": self.calculate_section2(quarter),
        }
