from datetime import datetime
from .registry import tool

@tool()
def current_time() -> str:
    """Returns current date or time"""
    return datetime.now().strftime("%d/%m/%Y %H:%M")

