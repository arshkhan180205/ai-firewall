import importlib
import pkgutil
from .base import BaseDetector

def load_detectors(plugin_dir="src.detectors"):
    detectors = []
    # Iterate over modules in the detectors package
    for finder, name, ispkg in pkgutil.iter_modules(["src/detectors"]):
        if name.endswith("_detector") and name != "base":
            module = importlib.import_module(f"src.detectors.{name}")
            for attr in dir(module):
                cls = getattr(module, attr)
                if isinstance(cls, type) and issubclass(cls, BaseDetector) and cls != BaseDetector:
                    detectors.append(cls())
    return detectors
