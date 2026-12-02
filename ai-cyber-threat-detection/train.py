from pathlib import Path
import pandas as pd
from src.training import train_models

RAW = Path("data/raw")
OUT = Path("models")
OUT.mkdir(exist_ok=True)

def main():
    csv_files = list(RAW.glob("*.csv"))
    if not csv_files:
        raise SystemExit("No CSV files found. Put CICIDS2017 or UNSW-NB15 CSV files in data/raw/")
    frames = []
    for path in csv_files:
        print(f"Loading {path.name} ...")
        try:
            frames.append(pd.read_csv(path, low_memory=False))
        except Exception as exc:
            print(f"Skipping {path.name}: {exc}")
    if not frames:
        raise SystemExit("No readable CSV files found.")
    data = pd.concat(frames, ignore_index=True)
    train_models(data, OUT)
    print("Training complete. Model files saved in models/")
if __name__ == "__main__":
    main()
