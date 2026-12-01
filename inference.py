"""Run CI/CD build outcome inference inside the container."""
from pathlib import Path
import pickle

import pandas as pd

INPUT_PATH = Path("/input/data/cicd_build_test_data.csv")
OUTPUT_PATH = Path("/output/predictions.csv")
MODEL_PATH = Path("model.pkl")
TARGET = "build_status"

def main() -> None:
    if not INPUT_PATH.exists():
        raise FileNotFoundError(f"Expected input file was not found: {INPUT_PATH}")
    with MODEL_PATH.open("rb") as model_file:
        artifact = pickle.load(model_file)
    model = artifact["model"]
    features = artifact["features"]
    data = pd.read_csv(INPUT_PATH)
    missing = set(features) - set(data.columns)
    if missing:
        raise ValueError(f"Input data is missing required features: {sorted(missing)}")
    predictions = model.predict(data[features])
    results = pd.DataFrame({"build_id": data["build_id"], "predicted_build_status": predictions})
    if TARGET in data.columns:
        results["actual_build_status"] = data[TARGET]
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(results)} predictions to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
