import json
from pathlib import Path
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from src.data_utils import prepare_xy

def train_models(data, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    X, y, original_labels = prepare_xy(data)
    # Keep memory use reasonable on large benchmark CSVs.
    if len(X) > 200000:
        sample_idx = X.sample(200000, random_state=42).index
        X, y = X.loc[sample_idx], y.loc[sample_idx]
    if y.nunique() < 2:
        raise ValueError("Training data must contain both normal and attack rows.")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    classifier = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(
            n_estimators=160, class_weight="balanced", random_state=42,
            n_jobs=-1, min_samples_leaf=2
        ))
    ])
    classifier.fit(X_train, y_train)
    pred = classifier.predict(X_test)
    report = classification_report(y_test, pred, target_names=["Normal", "Attack"], output_dict=True, zero_division=0)
    joblib.dump(classifier, output_dir / "random_forest.joblib")

    # Unsupervised anomaly model is trained on the same numeric flow features.
    benign = X_train.loc[y_train == 0]
    if len(benign) < 10:
        benign = X_train
    anomaly = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", IsolationForest(n_estimators=120, contamination="auto", random_state=42, n_jobs=-1))
    ])
    anomaly.fit(benign)
    joblib.dump(anomaly, output_dir / "isolation_forest.joblib")

    metadata = {
        "features": list(X.columns),
        "accuracy": float(accuracy_score(y_test, pred)),
        "classification_report": report,
        "rows_used": int(len(X)),
        "source_labels": sorted(map(str, original_labels.unique()))[:100]
    }
    (output_dir / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"Binary accuracy: {metadata['accuracy']:.4f}")
    print(classification_report(y_test, pred, target_names=["Normal", "Attack"], zero_division=0))
    return metadata
