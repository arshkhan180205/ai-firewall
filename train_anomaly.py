import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import IsolationForest
import joblib
import os

# Create models directory if it doesn't exist
os.makedirs("models", exist_ok=True)

# Load normal queries
with open("data/normal_queries.txt") as f:
    normal = [line.strip() for line in f if line.strip()]

# Convert text to numerical vectors (TF-IDF)
vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
X = vectorizer.fit_transform(normal).toarray()

# Train Isolation Forest model
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(X)

# Save model and vectorizer to disk
joblib.dump(model, "models/anomaly_model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")

print(f"Model trained on {len(normal)} normal queries.")
print("Saved to models/")
