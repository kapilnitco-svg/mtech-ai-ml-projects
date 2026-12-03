"""Predict the responsible department for one complaint."""
import argparse
import joblib


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", required=True)
    parser.add_argument("--model", default="artifacts/complaint_model.joblib")
    args = parser.parse_args()
    model = joblib.load(args.model)
    department = model.predict([args.text])[0]
    print({"complaint": args.text, "predicted_department": str(department)})


if __name__ == "__main__":
    main()
