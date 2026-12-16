import sys
import os
import json
from unittest.mock import patch, MagicMock
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from finance_kit_ru import check_counterparty

# Имитация ответа от api-fns.ru для Сбербанка
MOCK_SBERBANK_RESPONSE = {
    "status": "ok",
    "items": [
        {
            "name_short": "ПАО Сбербанк",
            "name_full": "Публичное акционерное общество \"Сбербанк России\"",
            "state_status": "Действующее",
            "state_registration_date": "1991-06-20"
        }
    ]
}

def test_fns_api_sberbank_mocked():
    """Тест проверки контрагента с имитацией сетевого запроса (Mock)"""
    # Создаем мок-объект для urlopen
    mock_response = MagicMock()
    mock_response.read.return_value = json.dumps(MOCK_SBERBANK_RESPONSE).encode('utf-8')
    
    # Патчим urllib.request.urlopen, чтобы он возвращал наш мок
    with patch('urllib.request.urlopen', return_value=MagicMock(__enter__=lambda s: mock_response, __exit__=lambda s, *args: None)):
        result = check_counterparty("7707083893")
        
    assert result["success"] == True, f"API вернул ошибку: {result.get('error')}"
    assert result["is_active"] == True, "Сбербанк должен быть действующим!"
    assert "Сбербанк" in result["name"], f"Название не совпадает: {result['name']}"
    print(f"✓ test_fns_api_sberbank_mocked passed (Найдено: {result['name']})")

def test_fns_api_invalid_inn():
    """Проверяем валидацию некорректного ИНН (без сетевых запросов)"""
    result = check_counterparty("12345") # Слишком короткий
    assert result["success"] == False
    assert "Некорректный ИНН" in result["error"]
    print("✓ test_fns_api_invalid_inn passed")

def test_fns_api_network_error():
    """Проверяем, что функция корректно обрабатывает сетевые ошибки"""
    # Патчим urlopen так, чтобы он вызывал ошибку сети
    with patch('urllib.request.urlopen', side_effect=Exception("Network timeout")):
        result = check_counterparty("7707083893")
        
    assert result["success"] == False
    assert "Network timeout" in result["error"]
    print("✓ test_fns_api_network_error passed")

if __name__ == "__main__":
    test_fns_api_sberbank_mocked()
    test_fns_api_invalid_inn()
    test_fns_api_network_error()
    print("\n✅ Все тесты ФНС API пройдены (без реальных сетевых запросов)!")
