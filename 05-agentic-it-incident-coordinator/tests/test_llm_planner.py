from types import SimpleNamespace

import pytest

from src.llm_planner import _parse_tool_plan, plan_incident_with_llm


class FakeResponses:
    def __init__(self, output_text):
        self.output_text = output_text
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        return SimpleNamespace(output_text=self.output_text)


class FakeClient:
    def __init__(self, output_text):
        self.responses = FakeResponses(output_text)


def test_llm_selects_only_allowlisted_read_only_tools():
    client = FakeClient(
        '{"tool_calls":['
        '{"name":"search_runbook","arguments":{"query":"database connection pool"}},'
        '{"name":"read_service_metrics","arguments":{}}]}'
    )
    result = plan_incident_with_llm(
        {"id": "INC-9", "title": "Production service unavailable"},
        {"availability": 97, "error_rate": 8},
        client=client,
        model="test-model",
    )
    assert result["severity"] == "high"
    assert result["approval_required"] is True
    assert result["selected_tools"] == ["search_runbook", "read_service_metrics"]
    assert result["execution_status"] == "recommendation_only"
    assert result["actions_executed"] == []
    assert result["runbook"] == "database connection pool exhausted"
    assert client.responses.calls[0]["model"] == "test-model"


@pytest.mark.parametrize("output", [
    '{"tool_calls":[{"name":"restart_production","arguments":{}}]}',
    '{"tool_calls":[{"name":"delete_data","arguments":{}}]}',
    '{"tool_calls":[{"name":"search_runbook","arguments":{"query":""}}]}',
    '{"tool_calls":[{"name":"read_service_metrics","arguments":{"url":"https://example.com"}}]}',
    '{"tool_calls":[]}',
    '{"tool_calls":[{"name":"search_runbook","arguments":{"query":"x"}},{"name":"search_runbook","arguments":{"query":"y"}}]}',
    '{"tool_calls":[{"name":"search_runbook","arguments":{"query":"ok"}}],"severity":"low"}',
])
def test_rejects_unsafe_or_malformed_tool_plans(output):
    with pytest.raises(ValueError):
        _parse_tool_plan(output)


def test_policy_severity_cannot_be_overridden_by_model_output():
    client = FakeClient('{"tool_calls":[{"name":"search_runbook","arguments":{"query":"something unusual"}}]}')
    result = plan_incident_with_llm(
        {"title": "Confirmed security breach"},
        {},
        client=client,
    )
    assert result["severity"] == "critical"
    assert result["approval_required"] is True


def test_rejects_non_json_model_output():
    with pytest.raises(ValueError, match="valid JSON"):
        _parse_tool_plan("I will inspect the service.")
