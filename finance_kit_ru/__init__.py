"""
finance-kit-ru — Python библиотека для финансовых расчётов в РФ/СНГ
Версия 0.6.0: PatentCalculator, Excel, Contracts, СНГ, ФНС API
"""

__version__ = "0.6.2"
__author__ = "wilhelmwilleyit-cpu"

from .tax.calculator import TaxCalculator
from .tax.ndfl6 import NDFL6Calculator, Payment
from .tax.patent import PatentCalculator
from .salary.calculator import SalaryCalculator
from .documents.invoice import InvoiceGenerator, Client, Item
from .documents.act import ActGenerator
from .documents.contract import ContractGenerator
from .validators.inn import validate_inn, validate_kpp, validate_ogrn
from .validators.bank import validate_bik, validate_ks, validate_rs, validate_rs_with_bik
from .validators.identity import validate_snils, validate_okato, validate_oktmo
from .validators.cis import validate_unp, validate_iin_kz, validate_bin_kz
from .validators.fns_api import check_counterparty
from .core.money import to_decimal, round_money, Money
from .regions import get_region

__all__ = [
    "TaxCalculator", "NDFL6Calculator", "Payment", "PatentCalculator", "SalaryCalculator",
    "InvoiceGenerator", "ActGenerator", "ContractGenerator", "Client", "Item",
    "validate_inn", "validate_kpp", "validate_ogrn",
    "validate_bik", "validate_ks", "validate_rs", "validate_rs_with_bik",
    "validate_snils", "validate_okato", "validate_oktmo",
    "validate_unp", "validate_iin_kz", "validate_bin_kz",
    "check_counterparty",
    "to_decimal", "round_money", "Money", "get_region",
]
