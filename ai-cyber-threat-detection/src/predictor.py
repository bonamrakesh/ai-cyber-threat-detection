import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from src.data_utils import select_numeric_features

MODEL_DIR = Path("models")

def load_artifacts():
    rf_path = MODEL_DIR / "random_forest.joblib"
    meta_path = MODEL_DIR / "metadata.json"
    if not rf_path.exists() or not meta_path.exists():
        return None
    return {
        "classifier": joblib.load(rf_path),
        "metadata": json.loads(meta_path.read_text(encoding="utf-8"))
    }

def predict_dataframe(df, artifacts):
    features = artifacts["metadata"]["features"]
    X = select_numeric_features(df, features)
    model = artifacts["classifier"]
    probability = model.predict_proba(X)[:, 1]
    prediction = (probability >= 0.5).astype(int)
    result = df.copy()
    result["Prediction"] = np.where(prediction == 1, "Suspicious", "Normal")
    result["Risk Score"] = np.clip(probability * 100, 0, 100).round(1)
    result["Attack Category"] = np.where(prediction == 1, "Attack (binary model)", "BENIGN")
    return result
