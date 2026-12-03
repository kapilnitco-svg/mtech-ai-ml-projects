"""AWS Lambda handler for the SMS spam model.

Package artifacts/spam_pipeline.joblib and compatible Python dependencies
with this function when building the deployment artifact.
"""
import json
from pathlib import Path
import joblib

MODEL_PATH = Path(__file__).parent / "artifacts" / "spam_pipeline.joblib"
_model = None


def get_model():
    global _model
    if _model is None:
        if not MODEL_PATH.exists():
            raise RuntimeError("Model artifact is missing from the Lambda package")
        _model = joblib.load(MODEL_PATH)
    return _model


def lambda_handler(event, context):
    try:
        body = event.get("body") or "{}"
        if isinstance(body, str):
            body = json.loads(body)
        message = body.get("message", "").strip()
        if not message:
            return {"statusCode": 400, "headers": {"content-type": "application/json"},
                    "body": json.dumps({"error": "Provide a non-empty 'message' field"})}
        model = get_model()
        label = int(model.predict([message])[0])
        probability = float(model.predict_proba([message])[0][1])
        payload = {"label": "spam" if label else "ham",
                   "spam_probability": round(probability, 4)}
        return {"statusCode": 200, "headers": {"content-type": "application/json"},
                "body": json.dumps(payload)}
    except Exception:
        return {"statusCode": 500, "headers": {"content-type": "application/json"},
                "body": json.dumps({"error": "Prediction service failed"})}
