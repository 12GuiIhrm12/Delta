import importlib
import pkgutil

from .registry import REGISTRY

for m in pkgutil.iter_modules(__path__):
    if m.name != "registry":
        importlib.import_module(f"{__name__}.{m.name}")