<!-- # 🧮 finance-kit-ru





**Python-библиотека для финансовых расчётов и автоматизации бухгалтерии в РФ/СНГ**


[![PyPI version](https://badge.fury.io/py/finance-kit-ru.svg)](https://pypi.org/project/finance-kit-ru/)

[![Downloads](https://static.pepy.tech/badge/finance-kit-ru)](https://pepy.tech/project/finance-kit-ru)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-0.2.0-orange.svg)](https://github.com/wilhelmwilleyit-cpu/finance-kit-ru)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)](https://github.com/wilhelmwilleyit-cpu/finance-kit-ru)


---

## 📖 О проекте

`finance-kit-ru` — это **универсальный набор инструментов** для работы с финансами в российском и СНГ-сегменте. Библиотека решает типичные боли разработчиков, которым нужно добавить в свой проект:

- 🧾 Расчёт налогов для ИП и самозанятых
- 💰 Калькулятор зарплаты с учётом всех взносов
- 📄 Генерацию красивых PDF-счетов и актов
- ✅ Валидацию ИНН, КПП, ОГРН по алгоритмам ФНС

**Идеально подходит для:**
- CRM и ERP систем
- Личных кабинетов для ИП/фрилансеров
- HR-приложений и сервисов расчёта зарплаты
- Любых проектов, где нужна бизнес-логика РФ

---

## ✨ Возможности

| Модуль | Описание | Статус |
|--------|----------|--------|
| `TaxCalculator` | Расчёт налогов ИП (УСН 6%, УСН 15%, НПД 4%/6%) | ✅ Готово |
| `SalaryCalculator` | Полный расчёт зарплаты с НДФЛ и взносами | ✅ Готово |
| `InvoiceGenerator` | Генерация PDF-счетов с реквизитами | ✅ Готово |
| `validate_inn/kpp/ogrn` | Валидация реквизитов по алгоритмам ФНС | ✅ Готово |
| `ActGenerator` | Генерация актов выполненных работ | 🚧 В разработке |
| `PatentCalculator` | Расчёт стоимости патента | 🚧 В разработке |
| `6-NDFL` | Расчёт 6-НДФЛ для налоговых агентов | 📋 В планах |

---

## 🚀 Установка

### Из PyPI (после публикации)
```bash
pip install finance-kit-ru
```

### Для разработки
```bash
git clone https://github.com/wilhelmwilleyit-cpu/finance-kit-ru.git
cd finance-kit-ru
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
pip install reportlab
```

---

## 📚 Подробная документация API

### 🔧 1. Импорт библиотеки

Все классы и функции доступны из главного модуля:

```python
from finance_kit_ru import (
    TaxCalculator,
    SalaryCalculator,
    InvoiceGenerator,
    Client,
    Item,
    validate_inn,
    validate_kpp,
    validate_ogrn,
)
```

---

## 🧾 2. TaxCalculator — Расчёт налогов для ИП

### Создание объекта

```python
from finance_kit_ru import TaxCalculator

# Создаём калькулятор с нужным режимом налогообложения
tax = TaxCalculator(regime="usn_6")
```

**Параметры конструктора:**

| Параметр | Тип | Описание | Допустимые значения |
|----------|-----|----------|---------------------|
| `regime` | `str` | Режим налогообложения | `"usn_6"`, `"usn_15"`, `"npd_4"`, `"npd_6"` |

**Доступные режимы:**
- `"usn_6"` — УСН 6% с доходов
- `"usn_15"` — УСН 15% с разницы доходов и расходов
- `"npd_4"` — НПД 4% (самозанятые, доход от физлиц)
- `"npd_6"` — НПД 6% (самозанятые, доход от юрлиц)

### Добавление доходов

```python
# Метод add_income принимает сумму и дату в формате YYYY-MM-DD
tax.add_income(150_000, "2026-01-15")
tax.add_income(80_000, "2026-02-20")
tax.add_income(200_000, "2026-03-10")
```

**Параметры метода `add_income`:**

| Параметр | Тип | Описание |
|----------|-----|----------|
| `amount` | `float` | Сумма дохода в рублях |
| `date_str` | `str` | Дата получения дохода в формате `"YYYY-MM-DD"` |

### Расчёт налога за квартал

```python
# Считаем налог за 1 квартал 2026 года
report = tax.calculate_quarter(quarter=1, year=2026)
```

**Параметры метода `calculate_quarter`:**

| Параметр | Тип | Описание |
|----------|-----|----------|
| `quarter` | `int` | Номер квартала (1, 2, 3 или 4) |
| `year` | `int` | Год (по умолчанию 2026) |

**Возвращаемый словарь `report`:**

```python
{
    "regime": "УСН 6% (доходы)",          # Название режима
    "quarter": 1,                          # Номер квартала
    "year": 2026,                          # Год
    "total_income": 430000.0,              # Сумма доходов за квартал
    "tax_amount": 25800.0,                 # Начисленный налог
    "insurance_deduction": 50800.0,        # Страховые взносы
    "tax_to_pay": 0.0,                     # К оплате (налог - взносы)
    "deadline": "28 апреля"                # Крайний срок уплаты
}
```

### Полный пример

```python
from finance_kit_ru import TaxCalculator

tax = TaxCalculator(regime="usn_6")
tax.add_income(150_000, "2026-01-15")
tax.add_income(80_000, "2026-02-20")
tax.add_income(200_000, "2026-03-10")

report = tax.calculate_quarter(quarter=1, year=2026)

print(f"Режим: {report['regime']}")
print(f"Доход за 1 квартал: {report['total_income']:,.2f} ₽")
print(f"Налог начислен: {report['tax_amount']:,.2f} ₽")
print(f"Страховые взносы: {report['insurance_deduction']:,.2f} ₽")
print(f"К оплате: {report['tax_to_pay']:,.2f} ₽")
print(f"Срок оплаты: {report['deadline']}")
```

**Вывод:**
```
Режим: УСН 6% (доходы)
Доход за 1 квартал: 430,000.00 ₽
Налог начислен: 25,800.00 ₽
Страховые взносы: 50,800.00 ₽
К оплате: 0.00 ₽
Срок оплаты: 28 апреля
```

---

## 💰 3. SalaryCalculator — Расчёт зарплаты

### Создание объекта

```python
from finance_kit_ru import SalaryCalculator

# Создаём калькулятор с окладом "грязными" (до вычета НДФЛ)
salary = SalaryCalculator(gross=100_000)
```

**Параметры конструктора:**

| Параметр | Тип | Описание |
|----------|-----|----------|
| `gross` | `float` | Оклад до вычета НДФЛ в рублях |

### Расчёт зарплаты

```python
# Метод calculate возвращает словарь с полным расчётом
result = salary.calculate()
```

**Возвращаемый словарь `result`:**

```python
{
    "gross": 100000.0,                     # Оклад до вычета
    "ndfl": 13000.0,                       # НДФЛ (13%)
    "net_to_employee": 87000.0,            # На руки сотруднику
    "insurance_breakdown": {               # Детализация взносов
        "pfr": 22000.0,                    # ПФР (22%)
        "foms": 5100.0,                    # ФОМС (5.1%)
        "fss": 2900.0,                     # ФСС (2.9%)
    },
    "total_insurance": 30000.0,            # Сумма всех взносов
    "total_employer_cost": 130000.0,       # Полная стоимость для компании
}
```

### Полный пример

```python
from finance_kit_ru import SalaryCalculator

salary = SalaryCalculator(gross=100_000)
result = salary.calculate()

print(f"Оклад (gross): {result['gross']:,.2f} ₽")
print(f"НДФЛ (13%): {result['ndfl']:,.2f} ₽")
print(f"На руки: {result['net_to_employee']:,.2f} ₽")
print()
print("Взносы работодателя:")
print(f"  ПФР (22%): {result['insurance_breakdown']['pfr']:,.2f} ₽")
print(f"  ФОМС (5.1%): {result['insurance_breakdown']['foms']:,.2f} ₽")
print(f"  ФСС (2.9%): {result['insurance_breakdown']['fss']:,.2f} ₽")
print(f"  Итого взносы: {result['total_insurance']:,.2f} ₽")
print()
print(f"Общая стоимость для компании: {result['total_employer_cost']:,.2f} ₽")
```

**Вывод:**
```
Оклад (gross): 100,000.00 ₽
НДФЛ (13%): 13,000.00 ₽
На руки: 87,000.00 ₽

Взносы работодателя:
  ПФР (22%): 22,000.00 ₽
  ФОМС (5.1%): 5,100.00 ₽
  ФСС (2.9%): 2,900.00 ₽
  Итого взносы: 30,000.00 ₽

Общая стоимость для компании: 130,000.00 ₽
```

---

## 📄 4. InvoiceGenerator — Генерация PDF-счетов

### Создание клиента

```python
from finance_kit_ru import Client

# Создаём объект клиента с реквизитами
client = Client(
    name="ООО Ромашка",           # Название компании
    inn="7701234567",              # ИНН (10 или 12 цифр)
    kpp="770101001",               # КПП (9 символов)
    address="г. Москва, ул. Ленина, д. 1"  # Адрес
)
```

**Параметры класса `Client`:**

| Параметр | Тип | Обязательный | Описание |
|----------|-----|--------------|----------|
| `name` | `str` | ✅ | Название организации или ФИО |
| `inn` | `str` | ✅ | ИНН (10 цифр для юрлиц, 12 для физлиц) |
| `kpp` | `str` | ❌ | КПП (только для юрлиц) |
| `address` | `str` | ❌ | Юридический адрес |

### Создание счёта

```python
from datetime import date
from finance_kit_ru import InvoiceGenerator

invoice = InvoiceGenerator(
    number="2026-042",                    # Номер счёта
    date=date(2026, 12, 16),              # Дата выставления
    from_company="ИП Иванов И.И.",        # Название поставщика
    from_inn="771234567890",              # ИНН поставщика
    from_account="40702810123456789012",  # Расчётный счёт
    from_bank="ПАО Сбербанк",             # Название банка
    from_bik="044525225",                 # БИК банка
    from_corr_account="30101810400000000225",  # Корр. счёт
    to_client=client                      # Объект Client
)
```

**Параметры класса `InvoiceGenerator`:**

| Параметр | Тип | Обязательный | Описание |
|----------|-----|--------------|----------|
| `number` | `str` | ✅ | Номер счёта |
| `date` | `date` | ❌ | Дата (по умолчанию сегодня) |
| `from_company` | `str` | ❌ | Название поставщика |
| `from_inn` | `str` | ❌ | ИНН поставщика |
| `from_account` | `str` | ❌ | Расчётный счёт |
| `from_bank` | `str` | ❌ | Название банка |
| `from_bik` | `str` | ❌ | БИК банка |
| `from_corr_account` | `str` | ❌ | Корреспондентский счёт |
| `to_client` | `Client` | ❌ | Объект клиента |

### Добавление товаров/услуг

```python
# Метод add_item добавляет позицию в счёт
invoice.add_item("Разработка сайта", 50_000, 1)
invoice.add_item("Техническая поддержка", 15_000, 2)
invoice.add_item("Хостинг на год", 12_000, 1)
```

**Параметры метода `add_item`:**

| Параметр | Тип | Описание |
|----------|-----|----------|
| `name` | `str` | Наименование товара/услуги |
| `price` | `float` | Цена за единицу |
| `quantity` | `int` | Количество (по умолчанию 1) |

### Доступ к расчётным свойствам

```python
# Свойства объекта (read-only)
print(invoice.subtotal)  # 92000.0 — сумма без НДС
print(invoice.vat)       # 0 — НДС (пока не реализован)
print(invoice.total)     # 92000.0 — итоговая сумма
```

### Генерация PDF

```python
# Метод generate создаёт PDF-файл
invoice.generate("invoice_2026_042.pdf")
```

**Параметры метода `generate`:**

| Параметр | Тип | Описание |
|----------|-----|----------|
| `filename` | `str` | Имя выходного PDF-файла |

### Полный пример

```python
from datetime import date
from finance_kit_ru import InvoiceGenerator, Client

client = Client(
    name="ООО Ромашка",
    inn="7701234567",
    kpp="770101001",
    address="г. Москва, ул. Ленина, д. 1"
)

invoice = InvoiceGenerator(
    number="2026-042",
    date=date(2026, 12, 16),
    from_company="ИП Иванов Иван Иванович",
    from_inn="771234567890",
    from_account="40702810123456789012",
    from_bank="ПАО Сбербанк",
    from_bik="044525225",
    from_corr_account="30101810400000000225",
    to_client=client
)

invoice.add_item("Разработка сайта", 50_000, 1)
invoice.add_item("Техническая поддержка", 15_000, 2)
invoice.add_item("Хостинг на год", 12_000, 1)

invoice.generate("invoice_2026_042.pdf")
print(f"Итого к оплате: {invoice.total:,.2f} ₽")
```

**Вывод:**
```
✅ Счёт сохранён: invoice_2026_042.pdf
💰 Итого к оплате: 92,000.00 ₽
```

---

## ✅ 5. Validators — Валидация реквизитов

### Проверка ИНН

```python
from finance_kit_ru import validate_inn

# ИНН юридического лица (10 цифр)
print(validate_inn("7707083893"))      # True (МТС)

# ИНН физического лица (12 цифр)
print(validate_inn("772816897110"))    # True

# Некорректный ИНН
print(validate_inn("1234567890"))      # False
print(validate_inn("123"))             # False
print(validate_inn("abcdefghij"))      # False
```

**Параметры функции `validate_inn`:**

| Параметр | Тип | Описание |
|----------|-----|----------|
| `inn` | `str` | ИНН для проверки (10 или 12 цифр) |

**Возвращает:** `bool` — `True` если ИНН корректен, `False` иначе

### Проверка КПП

```python
from finance_kit_ru import validate_kpp

print(validate_kpp("770101001"))    # True
print(validate_kpp("7701AB001"))    # True (буквы допустимы)
print(validate_kpp("123"))          # False
```

**Параметры функции `validate_kpp`:**

| Параметр | Тип | Описание |
|----------|-----|----------|
| `kpp` | `str` | КПП для проверки (9 символов) |

**Возвращает:** `bool` — `True` если КПП корректен, `False` иначе

### Проверка ОГРН/ОГРНИП

```python
from finance_kit_ru import validate_ogrn

print(validate_ogrn("1027700132195"))    # True (ОГРН)
print(validate_ogrn("304770000012345"))  # True (ОГРНИП)
print(validate_ogrn("1234567890123"))    # False
```

**Параметры функции `validate_ogrn`:**

| Параметр | Тип | Описание |
|----------|-----|----------|
| `ogrn` | `str` | ОГРН для проверки (13 или 15 цифр) |

**Возвращает:** `bool` — `True` если ОГРН корректен, `False` иначе

---

## 📁 Структура проекта

```
finance-kit-ru/
├── finance_kit_ru/           # Основной пакет
│   ├── __init__.py           # Экспорт главных классов
│   ├── tax/                  # Модуль налогов
│   │   ├── __init__.py
│   │   └── calculator.py     # TaxCalculator
│   ├── salary/               # Модуль зарплаты
│   │   ├── __init__.py
│   │   └── calculator.py     # SalaryCalculator
│   ├── documents/            # Модуль документов
│   │   ├── __init__.py
│   │   ├── invoice.py        # InvoiceGenerator, Client, Item
│   │   └── templates/        # Шаблоны PDF
│   └── validators/           # Модуль валидации
│       ├── __init__.py
│       └── inn.py            # validate_inn/kpp/ogrn
├── tests/                    # Тесты
│   ├── test_tax.py
│   ├── test_invoice.py
│   └── test_validators.py
├── examples/                 # Примеры использования
│   ├── calculate_tax.py
│   ├── generate_invoice.py
│   └── validate_inn.py
├── README.md                 # Этот файл
├── pyproject.toml            # Конфигурация пакета
├── LICENSE                   # MIT лицензия
└── .gitignore
```

---

## 🧪 Тестирование

```bash
# Запуск всех тестов
python tests/test_tax.py
python tests/test_invoice.py
python tests/test_validators.py
```

Все модули покрыты тестами, чтобы гарантировать корректность расчётов.

---

## 🗺 Roadmap

- [ ] **ActGenerator** — генерация актов выполненных работ
- [ ] **PatentCalculator** — расчёт стоимости патента для ИП
- [ ] **6-NDFL** — расчёт отчётности 6-НДФЛ
- [ ] **Договоры** — шаблоны договоров оказания услуг
- [ ] **Экспорт в Excel** — выгрузка расчётов в XLSX
- [ ] **Интеграция с ФНС** — проверка реквизитов через API ФНС
- [ ] **Поддержка других стран** — Беларусь, Казахстан

---

## 🤝 Участие в проекте

Pull request'ы приветствуются! Для крупных изменений сначала откройте issue, чтобы обсудить, что вы хотите изменить.

1. Форкните репозиторий
2. Создайте ветку для фичи (`git checkout -b feature/AmazingFeature`)
3. Закоммитьте изменения (`git commit -m 'Add some AmazingFeature'`)
4. Запушьте в ветку (`git push origin feature/AmazingFeature`)
5. Откройте Pull Request

---

## 📄 Лицензия

Проект распространяется под лицензией **MIT**. Подробнее в файле [LICENSE](https://github.com/wilhelmwilleyit-cpu/finance-kit-ru/blob/main/LICENSE).

---

## ⚠️ Дисклеймер

> Библиотека предоставляет расчёты на основе актуального законодательства РФ, но **не является официальной финансовой или юридической консультацией**. Для принятия важных решений всегда консультируйтесь с бухгалтером или налоговым консультантом.

---

## 👤 Автор

Создано с ❤️ для разработчиков и предпринимателей.

**Нашли баг? Есть идея?** [Откройте issue](https://github.com/wilhelmwilleyit-cpu/finance-kit-ru/issues) — буду рад обратной связи!

---


**⭐ Если проект оказался полезен — поставьте звёздочку на GitHub!**

