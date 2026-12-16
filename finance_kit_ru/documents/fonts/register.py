from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
import subprocess

_registered = False
_use_fallback = False

def _find_system_font():
    """Ищет системный шрифт с поддержкой кириллицы"""
    # Пробуем разные варианты в порядке предпочтения
    candidates = [
        ("Liberation Sans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
        ("Ubuntu", "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf"),
        ("DejaVu Sans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ]
    
    for font_name, font_path in candidates:
        try:
            # Проверяем, есть ли файл
            with open(font_path, 'rb') as f:
                f.read(10)  # Читаем первые 10 байт для проверки
            return font_name, font_path
        except (FileNotFoundError, IOError):
            continue
    
    return None, None

def register_fonts():
    """Регистрирует системный шрифт с поддержкой кириллицы"""
    global _registered, _use_fallback
    if _registered:
        return
    
    font_name, font_path = _find_system_font()
    
    if font_path:
        try:
            # Регистрируем Regular
            pdfmetrics.registerFont(TTFont(font_name, font_path))
            print(f"✓ Шрифт загружен: {font_name} ({font_path})")
            
            # Для Bold используем тот же файл (reportlab сам сделает имитацию жирного)
            pdfmetrics.registerFont(TTFont(f"{font_name}-Bold", font_path))
            
            # Маппинг для автоматического выбора
            addMapping(font_name, 0, 0, font_name)
            addMapping(font_name, 1, 0, f"{font_name}-Bold")
            addMapping(font_name, 0, 1, font_name)
            addMapping(font_name, 1, 1, f"{font_name}-Bold")
            
            print("✅ Шрифты зарегистрированы")
        except Exception as e:
            print(f"⚠ Ошибка загрузки шрифта: {e}")
            _use_fallback = True
    else:
        print("⚠ Системный шрифт не найден, используем Helvetica")
        _use_fallback = True
    
    _registered = True

def get_font_name(bold: bool = False) -> str:
    """Возвращает имя шрифта"""
    if _use_fallback:
        return "Helvetica-Bold" if bold else "Helvetica"
    
    font_name, _ = _find_system_font()
    if bold:
        return f"{font_name}-Bold"
    return font_name
