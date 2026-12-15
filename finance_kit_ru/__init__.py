"""
finance-kit-ru — Python библиотека для финансовых расчётов в РФ/СНГ
"""

__version__ = "0.3.0"
__author__ = "Твоё Имя"

from .tax.calculator import TaxCalculator
from .tax.ndfl6 import NDFL6Calculator, Payment
from .salary.calculator import SalaryCalculator
from .documents.invoice import InvoiceGenerator, Client, Item
from .validators.inn import validate_inn, validate_kpp, validate_ogrn

__all__ = [
    "TaxCalculator",
    "NDFL6Calculator",
    "Payment",
    "SalaryCalculator",
    "InvoiceGenerator",
    "Client",
    "Item",
    "validate_inn",
    "validate_kpp",
    "validate_ogrn",
]
