"""Predict whether an SMS is spam or ham."""
import argparse
import joblib


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", required=True)
    parser.add_argument("--model", default="artifacts/spam_pipeline.joblib")
    args = parser.parse_args()
    model = joblib.load(args.model)
    label = int(model.predict([args.text])[0])
    probability = float(model.predict_proba([args.text])[0][1])
    print({"label": "spam" if label else "ham", "spam_probability": round(probability, 4)})


if __name__ == "__main__":
    main()
