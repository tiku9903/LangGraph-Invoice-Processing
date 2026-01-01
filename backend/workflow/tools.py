# backend/workflow/tools.py

from datetime import datetime


def now_iso() -> str:
    """
    Returns current UTC time in ISO format.
    """
    return datetime.utcnow().isoformat()


def safe_float(value, default: float = 0.0) -> float:
    """
    Safely convert a value to float.
    """
    try:
        return float(value)
    except Exception:
        return default
