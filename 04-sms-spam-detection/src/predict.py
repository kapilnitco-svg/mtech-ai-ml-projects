"""Predict whether an SMS is spam or ham using the tuned threshold."""
import argparse
import joblib


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", required=True)
    parser.add_argument("--model", default="artifacts/spam_pipeline.joblib")
    args = parser.parse_args()
    saved = joblib.load(args.model)
    model = saved["model"] if isinstance(saved, dict) else saved
    threshold = saved.get("threshold", 0.5) if isinstance(saved, dict) else 0.5
    probability = float(model.predict_proba([args.text])[0][1])
    label = "spam" if probability >= threshold else "ham"
    print({
        "label": label,
        "spam_probability": round(probability, 4),
        "decision_threshold": round(float(threshold), 4),
    })


if __name__ == "__main__":
    main()
