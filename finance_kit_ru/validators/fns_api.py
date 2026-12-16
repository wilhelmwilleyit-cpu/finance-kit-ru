"""
Интеграция с API ФНС (через api-fns.ru) для проверки контрагентов.
Проверяет статус компании/ИП по ИНН.
"""
import urllib.request
import urllib.error
import json
from typing import Dict, Optional

def check_counterparty(inn: str, timeout: int = 5) -> Dict:
    """
    Проверяет контрагента по ИНН.
    Возвращает словарь со статусом и названием.
    """
    if not isinstance(inn, str) or not inn.isdigit() or len(inn) not in [10, 12]:
        return {"success": False, "error": "Некорректный ИНН"}
        
    url = f"https://api-fns.ru/api/egr?req={inn}&type=ul"
    if len(inn) == 12:
        url = f"https://api-fns.ru/api/egr?req={inn}&type=fl" # ИП
        
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'finance-kit-ru/0.6.0'})
        with urllib.request.urlopen(req, timeout=timeout) as response:
            data = json.loads(response.read().decode('utf-8'))
            
            if data.get('status') == 'ok' and data.get('items'):
                item = data['items'][0]
                return {
                    "success": True,
                    "inn": inn,
                    "name": item.get('name_short', item.get('name_full', 'Неизвестно')),
                    "status": item.get('state_status', 'Неизвестно'),
                    "is_active": item.get('state_status') == 'Действующее',
                    "registration_date": item.get('state_registration_date', ''),
                }
            else:
                return {"success": False, "error": "Контрагент не найден в ЕГР"}
                
    except urllib.error.URLError as e:
        return {"success": False, "error": f"Ошибка сети: {e}"}
    except Exception as e:
        return {"success": False, "error": str(e)}
