# app/utils.py
# Вспомогательные функции: базовая62-энкодинг и очистка/валидация URL.

import re
from urllib.parse import urlparse, urlunparse

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

def encode_base62(num: int) -> str:
    """Преобразует целое число в строку base62. Используется для короткого кода."""
    if num == 0:
        return ALPHABET[0]
    s = ""
    base = len(ALPHABET)
    while num > 0:
        s = ALPHABET[num % base] + s
        num //= base
    return s

def normalize_url(url: str) -> str:
    """
    Если у пользователя нет схемы (http/https), добавляем http://.
    Также выполняем базовую валидацию.
    Возвращает нормализованный URL или пустую строку при некорректном вводе.
    """
    url = url.strip()
    if not url:
        return ""

    # если нет схемы, добавим http://
    parsed = urlparse(url, scheme="http")
    # urlparse может принять 'example.com' как path, поэтому:
    if not parsed.netloc:
        # попробуем снова, добавив схему
        parsed = urlparse("http://" + url)

    # простая проверка домена/хоста
    if not parsed.netloc:
        return ""

    # соберём обратно корректный URL
    return urlunparse(parsed)

def is_valid_custom_alias(alias: str) -> bool:
    """Проверим, что алиас содержит только буквы/цифры и дефис/подчёрки (и длина разумная)."""
    if not alias:
        return False
    if len(alias) > 32:
        return False
    return re.match(r"^[A-Za-z0-9\-_]+$", alias) is not None
