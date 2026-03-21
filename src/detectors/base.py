from abc import ABC, abstractmethod

class BaseDetector(ABC):
    @abstractmethod
    def detect(self, text):
        """Returns (threat_detected: bool, reason: str)"""
        pass
