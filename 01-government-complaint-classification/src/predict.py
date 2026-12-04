"""Predict the responsible department and expose an interpretable SVM margin.

The decision margin is a model score, not a calibrated probability.
"""
import argparse
import json

import joblib
import numpy as np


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
        scores = np.asarray(model.decision_function([cleaned]))
        # Binary LinearSVC returns one signed score; multiclass returns one
        # score per class. The gap between the two largest class scores is a
        # useful separation measure for multiclass predictions.
        values = scores.reshape(-1)
        if values.size == 1:
            margin = abs(float(values[0]))
        else:
            ordered = np.sort(values)[::-1]
            margin = float(ordered[0] - ordered[1])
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
