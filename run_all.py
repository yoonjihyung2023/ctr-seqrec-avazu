import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    metrics_path = root / "reports" / "metrics.json"

    if not metrics_path.is_file():
        raise SystemExit(
            "No recorded metrics found. "
            "Run the corresponding experiment first."
        )

    with metrics_path.open(encoding="utf-8") as file:
        metrics = json.load(file)

    print("=== Recorded Experiment Metrics ===")
    print(json.dumps(metrics, indent=2, allow_nan=False))
    print("\nExisting results displayed.")
    print("No model training was performed.")


if __name__ == "__main__":
    main()
