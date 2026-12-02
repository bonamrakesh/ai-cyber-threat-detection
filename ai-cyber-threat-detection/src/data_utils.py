import re
import numpy as np
import pandas as pd

LABEL_CANDIDATES = ["Label", "label", "attack_cat", "Attack", "Class", "class", "Category"]

def clean_column_names(df):
    df = df.copy()
    df.columns = [str(c).strip().replace("\ufeff", "") for c in df.columns]
    return df

def find_label_column(df):
    for candidate in LABEL_CANDIDATES:
        if candidate in df.columns:
            return candidate
    for col in df.columns:
        if str(col).strip().lower() in {"label", "attack_cat", "class", "category"}:
            return col
    raise ValueError("Could not find a label column. Expected Label, attack_cat, Class, or Category.")

def normalize_label(value):
    text = str(value).strip()
    return "Normal" if text.lower() in {"benign", "normal", "0", "false"} else text

def prepare_xy(df, label_col=None):
    df = clean_column_names(df)
    label_col = label_col or find_label_column(df)
    y_raw = df[label_col].map(normalize_label)
    y = (y_raw.str.lower() != "normal").astype(int)
    X = df.drop(columns=[label_col])
    X = X.select_dtypes(include=[np.number]).replace([np.inf, -np.inf], np.nan)
    X = X.loc[:, X.notna().any()]
    X = X.fillna(X.median(numeric_only=True)).fillna(0)
    if X.empty:
        raise ValueError("No numeric feature columns found in the dataset.")
    return X, y, y_raw

def select_numeric_features(df, expected_features):
    df = clean_column_names(df)
    X = df.reindex(columns=expected_features)
    for col in X.columns:
        X[col] = pd.to_numeric(X[col], errors="coerce")
    return X.replace([np.inf, -np.inf], np.nan).fillna(0)
