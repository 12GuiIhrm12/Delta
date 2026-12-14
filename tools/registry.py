from dataclasses import dataclass
from typing import Callable

@dataclass
class Tool:
    func: Callable
    confirm: bool

REGISTRY: dict[str, Tool] = {}

def tool(confirm=False):
    def decorator(func):
        REGISTRY[func.__name__] = Tool(func, confirm)
        return func
    return decorator
