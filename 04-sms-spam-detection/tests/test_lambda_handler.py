import json
import lambda_function


class FakeModel:
    def predict(self, messages):
        return [1]

    def predict_proba(self, messages):
        return [[0.1, 0.9]]


def test_lambda_returns_prediction(monkeypatch):
    monkeypatch.setattr(lambda_function, "get_model", lambda: FakeModel())
    response = lambda_function.lambda_handler(
        {"body": json.dumps({"message": "You won a free prize"})}, None
    )
    assert response["statusCode"] == 200
    payload = json.loads(response["body"])
    assert payload["label"] == "spam"
    assert payload["spam_probability"] == 0.9


def test_lambda_rejects_empty_message():
    response = lambda_function.lambda_handler({"body": json.dumps({"message": " "})}, None)
    assert response["statusCode"] == 400
