from src.predict import predict_with_margin


class BinaryStub:
    def predict(self, texts):
        return ["Water Department"]

    def decision_function(self, texts):
        return [0.8]


class MulticlassStub:
    def predict(self, texts):
        return ["Roads Department"]

    def decision_function(self, texts):
        return [[0.2, 1.1, 0.4]]


def test_prediction_returns_department_and_binary_margin():
    result = predict_with_margin(BinaryStub(), "Water leak near my house")
    assert result["predicted_department"] == "Water Department"
    assert result["decision_margin"] == 0.8
    assert "not a probability" in result["score_note"]


def test_multiclass_margin_is_top_score_gap():
    result = predict_with_margin(MulticlassStub(), "Pothole on road")
    assert result["predicted_department"] == "Roads Department"
    assert result["decision_margin"] == 0.7


def test_empty_complaint_is_rejected():
    try:
        predict_with_margin(BinaryStub(), "   ")
    except ValueError as exc:
        assert "must not be empty" in str(exc)
    else:
        raise AssertionError("Expected empty complaint to be rejected")
