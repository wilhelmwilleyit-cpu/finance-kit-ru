"""
finance-kit-ru — Python библиотека для финансовых расчётов в РФ/СНГ
Версия 0.5.0: Decimal, конфиги, исправление кириллицы в PDF.
"""

__version__ = "0.5.0"
__author__ = "wilhelmwilleyit-cpu"

from .tax.calculator import TaxCalculator
from .tax.ndfl6 import NDFL6Calculator, Payment
from .salary.calculator import SalaryCalculator
from .documents.invoice import InvoiceGenerator, Client, Item
from .documents.act import ActGenerator
from .validators.inn import validate_inn, validate_kpp, validate_ogrn
from .core.money import to_decimal, round_money, Money

__all__ = [
    "TaxCalculator",
    "NDFL6Calculator",
    "Payment",
    "SalaryCalculator",
    "InvoiceGenerator",
    "ActGenerator",
    "Client",
    "Item",
    "validate_inn",
    "validate_kpp",
    "validate_ogrn",
    "to_decimal",
    "round_money",
    "Money",
]
