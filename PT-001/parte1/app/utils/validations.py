
from datetime import datetime
from typing import Any


def is_none(value: Any) -> bool:
    """Verifica si un valor es None o si es una lista o string vacio"""
    if value is None:
        return True
    if isinstance(value, (str, list, dict, tuple, set)):
        return len(value) == 0
    return False


def is_int(value: Any) -> bool:
    """Verifica si un valor es entero"""
    try:
        int(value)
        return True
    except (ValueError, TypeError):
        return False


def is_grater_zero(value: Any) -> bool:
    """ Verifica si un valor es un entero mayor que cero"""
    if not isinstance(value, int):
        return False
    return value > 0


def is_string(value: Any) -> bool:
    """Verifica si un valor es una cadena de texto"""
    return isinstance(value, str)


def is_str_datetime(value: str) -> bool:
    """Verifica si una cadena tiene formato de datetime válido"""
    if not isinstance(value, str):
        return False

    try:
        datetime.strptime(value, '%Y-%m-%d %H:%M:%S')
        return True
    except ValueError:
        return False