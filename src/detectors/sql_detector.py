import re
from .base import BaseDetector

class SQLInjectionDetector(BaseDetector):
    PATTERNS = [
        r'\b(select|insert|update|delete|drop|union|exec|execute|create|alter)\b.*\b(from|into|table|database)\b',
        r'(\-\-|#|;|\|\||&&)',
        r'(\b(or|and)\b\s+\d+\s*[=<>])',
        r'(\bunion\b.*\bselect\b)',
        r'(char|nchar|varchar|nvarchar)\s*\(',
        r'(waitfor\s+delay|benchmark|sleep)',
        r'(\binto\s+outfile\b|\binto\s+dumpfile\b)',
    ]

    def detect(self, text):
        print(f"🔍 SQLDetector received: '{text}'")
        lower = text.lower()
        for pattern in self.PATTERNS:
            if re.search(pattern, lower, re.IGNORECASE):
                return True, "SQL injection detected"
        return False, "OK"
