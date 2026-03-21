import joblib
import numpy as np

class AnomalyDetector:
    def __init__(self, model_path="models/anomaly_model.pkl", vec_path="models/vectorizer.pkl"):
        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vec_path)

    def detect(self, text):
        """
        Returns (is_anomaly: bool, reason: str)
        """
        vec = self.vectorizer.transform([text]).toarray()
        score = self.model.decision_function(vec)[0]   # higher = more normal
        pred = self.model.predict(vec)[0]               # 1 = normal, -1 = anomaly
        if pred == -1:
            return True, f"Anomalous query (score: {score:.2f})"
        return False, "Normal query"
