"""Train and save the Random Forest CI/CD build outcome model."""
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "cicd_build_training_dataset.csv"
MODEL_PATH = ROOT / "model.pkl"
TARGET = "build_status"
EXCLUDED_FEATURES = {TARGET, "build_id"}

def main() -> None:
    data = pd.read_csv(DATASET)
    features = [column for column in data.columns if column not in EXCLUDED_FEATURES]
    x = data[features]
    y = data[TARGET]
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.20, random_state=42, stratify=y
    )
    model = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
    model.fit(x_train, y_train)
    accuracy = accuracy_score(y_test, model.predict(x_test))
    with MODEL_PATH.open("wb") as model_file:
        pickle.dump({"model": model, "features": features}, model_file)
    print(f"Model saved to {MODEL_PATH.name}; validation accuracy: {accuracy:.3f}")

if __name__ == "__main__":
    main()
