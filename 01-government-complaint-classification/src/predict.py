"""Predict the responsible department and expose an interpretable SVM margin.

The decision margin is a model score, not a calibrated probability.
"""
import argparse
import json

import joblib


def predict_with_margin(model, text: str) -> dict:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Complaint text must not be empty.")

    department = str(model.predict([cleaned])[0])
    result = {
        "predicted_department": department,
        "decision_margin": None,
        "score_note": "Decision margin is not a probability or a guarantee of correctness.",
    }

    if hasattr(model, "decision_function"):
        scores = model.decision_function([cleaned])
        # LinearSVC returns one score for binary classification and one per
        # class for multiclass classification.
        values = scores[0]
        if getattr(values, "ndim", 0) == 0:
            margin = abs(float(values))
        else:
            ordered = sorted((float(value) for value in values), reverse=True)
            margin = ordered[0] if len(ordered) == 1 else ordered[0] - ordered[1]
        result["decision_margin"] = round(margin, 6)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", required=True)
    parser.add_argument("--model", default="artifacts/complaint_model.joblib")
    args = parser.parse_args()
    model = joblib.load(args.model)
    print(json.dumps(predict_with_margin(model, args.text), indent=2))


if __name__ == "__main__":
    main()
