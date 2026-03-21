import spacy
from .base import BaseDetector

class NLPDetector(BaseDetector):
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")
        self.dangerous_verbs = ["delete", "remove", "execute", "drop", "truncate", "shutdown", "erase"]

    def detect(self, text):
        doc = self.nlp(text.lower())
        for token in doc:
            if token.lemma_ in self.dangerous_verbs and token.pos_ == "VERB":
                return True, f"Dangerous verb '{token.text}' detected"
        return False, "OK"
