"""Deterministic, labelled regression evaluation for agentic projects 05-10.

These metrics measure agreement with this repository's explicit golden scenarios.
They are not estimates of production performance or population-level accuracy.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_agent(folder: str):
    path = ROOT / folder / "src" / "agent.py"
    spec = importlib.util.spec_from_file_location(folder.replace("-", "_"), path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def classification_metrics(y_true, y_pred):
    labels = sorted(set(y_true) | set(y_pred))
    correct = sum(a == b for a, b in zip(y_true, y_pred))
    per_label = {}
    f1s = []
    for label in labels:
        tp = sum(a == label and b == label for a, b in zip(y_true, y_pred))
        fp = sum(a != label and b == label for a, b in zip(y_true, y_pred))
        fn = sum(a == label and b != label for a, b in zip(y_true, y_pred))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_label[label] = {"precision": precision, "recall": recall, "f1": f1, "support": y_true.count(label)}
        f1s.append(f1)
    return {
        "examples": len(y_true),
        "accuracy": correct / len(y_true) if y_true else 0.0,
        "macro_precision": sum(x["precision"] for x in per_label.values()) / len(labels) if labels else 0.0,
        "macro_recall": sum(x["recall"] for x in per_label.values()) / len(labels) if labels else 0.0,
        "macro_f1": sum(f1s) / len(f1s) if f1s else 0.0,
        "per_class": per_label,
    }


def multilabel_metrics(expected_sets, predicted_sets):
    tp = fp = fn = exact = 0
    for expected, predicted in zip(expected_sets, predicted_sets):
        tp += len(expected & predicted)
        fp += len(predicted - expected)
        fn += len(expected - predicted)
        exact += expected == predicted
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "examples": len(expected_sets),
        "exact_match_accuracy": exact / len(expected_sets) if expected_sets else 0.0,
        "micro_precision": precision,
        "micro_recall": recall,
        "micro_f1": f1,
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
    }


def evaluate_incidents():
    agent = load_agent("05-agentic-it-incident-coordinator")
    cases = [
        ("Possible ransomware attack", "critical"),
        ("Confirmed security breach", "critical"),
        ("Customer data loss reported", "critical"),
        ("Production service unavailable", "high"),
        ("Outage affecting all users", "high"),
        ("Production down after deployment", "high"),
        ("API latency is high", "medium"),
        ("Intermittent slow responses", "medium"),
        ("Service is degraded", "medium"),
        ("Request access to a dashboard", "low"),
        ("Question about a scheduled report", "low"),
        ("Minor typo in internal documentation", "low"),
    ]
    return classification_metrics([y for _, y in cases], [agent.classify_incident({"title": x}) for x, _ in cases])


def invoice(vendor="ACME Office Supplies", po="PO-1", total=100, quantity=1, unit_price=100, invoice_id="INV-1", currency="INR"):
    return {"invoice_id": invoice_id, "vendor": vendor, "po_number": po, "currency": currency,
            "line_items": [{"quantity": quantity, "unit_price": unit_price}], "total": total}


def evaluate_invoices():
    agent = load_agent("06-agentic-procurement-invoice-auditor")
    cases = [
        (invoice(), "standard_accounts_payable_review", []),
        (invoice(invoice_id="INV-2"), "standard_accounts_payable_review", []),
        (invoice(vendor="Unknown Vendor"), "manual_vendor_review", []),
        (invoice(vendor="Unknown Ltd"), "manual_vendor_review", []),
        (invoice(total=130), "procurement_exception_queue", []),
        (invoice(po=""), "procurement_exception_queue", []),
        (invoice(currency="USD"), "procurement_exception_queue", []),
        (invoice(quantity=0), "procurement_exception_queue", []),
        (invoice(total=30000, quantity=300, unit_price=100), "manager_approval", []),
        (invoice(invoice_id="DUP-1"), "procurement_exception_queue", ["DUP-1"]),
    ]
    truth, predicted = [], []
    for payload, expected, known in cases:
        truth.append(expected)
        predicted.append(agent.audit_invoice(payload, known)["routing"])
    return classification_metrics(truth, predicted)


def evaluate_change_risk():
    agent = load_agent("07-agentic-change-risk-reviewer")
    cases = [
        ({"title": "Rotate API password", "description": "Update credentials", "files": [], "tests": ["unit"]}, "high"),
        ({"title": "Change authentication", "description": "Update auth checks", "files": [], "tests": ["unit"]}, "high"),
        ({"title": "Database migration", "description": "Alter table schema", "files": [], "tests": ["unit"]}, "high"),
        ({"title": "Drop table migration", "description": "Remove old table", "files": [], "tests": ["unit"]}, "high"),
        ({"title": "Update deployment", "description": "Deploy new config", "files": [], "tests": ["unit"]}, "medium"),
        ({"title": "Environment config", "description": "Change environment variables", "files": [], "tests": ["unit"]}, "medium"),
        ({"title": "Rollback plan", "description": "Document rollback", "files": [], "tests": ["unit"]}, "medium"),
        ({"title": "Improve page layout", "description": "Adjust spacing", "files": ["ui/page.py"], "tests": ["unit"]}, "low"),
        ({"title": "Update documentation", "description": "Fix a typo", "files": ["README.md"], "tests": ["docs"]}, "low"),
        ({"title": "Refactor helper", "description": "Rename local variable", "files": ["utils.py"], "tests": ["unit"]}, "low"),
    ]
    truth, predicted = [], []
    for i, (item, expected) in enumerate(cases):
        payload = {"change_id": f"EV-{i}", "title": item["title"], "description": item["description"],
                   "files": item["files"], "tests": item["tests"]}
        truth.append(expected)
        predicted.append(agent.review_change(payload)["risk"]["level"])
    return classification_metrics(truth, predicted)


def evaluate_support():
    agent = load_agent("08-agentic-customer-support-assistant")
    cases = [
        ("I forgot my password and cannot login", "password_reset"),
        ("Please reset my password", "password_reset"),
        ("Login password is not working", "password_reset"),
        ("I was charged twice", "billing_refund"),
        ("Please process a refund", "billing_refund"),
        ("Payment and billing question", "billing_refund"),
        ("The service is down", "service_outage"),
        ("Application unavailable", "service_outage"),
        ("I see an error on the website", "service_outage"),
        ("Can you explain contract terms?", "general"),
        ("I need product information", "general"),
        ("Please update my profile details", "general"),
    ]
    return classification_metrics([y for _, y in cases], [agent.classify_case(x) for x, _ in cases])


def evaluate_finops():
    agent = load_agent("09-agentic-finops-anomaly-investigator")
    rows = [
        {"service": "compute-a", "current": 150, "baseline": 100},
        {"service": "compute-b", "current": 200, "baseline": 100},
        {"service": "storage-a", "current": 130, "baseline": 100},
        {"service": "storage-b", "current": 120, "baseline": 100},
        {"service": "network-a", "current": 80, "baseline": 100},
        {"service": "network-b", "current": 100, "baseline": 100},
        {"service": "database-a", "current": 251, "baseline": 200},
        {"service": "database-b", "current": 240, "baseline": 200},
        {"service": "other-a", "current": 0, "baseline": 0},
        {"service": "other-b", "current": 50, "baseline": 0},
    ]
    anomaly_services = set(x["service"] for x in agent.detect_anomalies(rows))
    truth = [{row["service"]} if row["service"] in {"compute-a", "compute-b", "storage-a", "database-a", "other-b"} else set() for row in rows]
    predicted = [{row["service"]} if row["service"] in anomaly_services else set() for row in rows]
    return multilabel_metrics(truth, predicted)


def evaluate_data_quality():
    agent = load_agent("10-agentic-data-quality-remediation-orchestrator")
    cases = [
        ({"batch_id": "a", "required_columns": ["id"], "rows": [{"id": "1"}]}, set()),
        ({"batch_id": "b", "required_columns": ["id"], "rows": [{"id": None}]}, {"null_values"}),
        ({"batch_id": "c", "required_columns": ["id"], "rows": [{"id": "1"}, {"id": "1"}]}, {"duplicate_rows"}),
        ({"batch_id": "d", "required_columns": ["id", "amount"], "rows": [{"id": "1"}]}, {"missing_columns", "null_values"}),
        ({"batch_id": "e", "required_columns": ["id", "status"], "allowed_statuses": ["OK"], "rows": [{"id": "1", "status": "BAD"}]}, {"enum_drift"}),
        ({"batch_id": "f", "required_columns": ["id", "amount"], "rows": [{"id": "1", "amount": -2}]}, {"negative_amount"}),
        ({"batch_id": "g", "required_columns": ["id", "status"], "allowed_statuses": ["OK"], "rows": [{"id": None, "status": "BAD"}]}, {"null_values", "enum_drift"}),
        ({"batch_id": "h", "required_columns": ["id", "amount"], "rows": [{"id": "1", "amount": -1}, {"id": "1", "amount": -1}]}, {"duplicate_rows", "negative_amount"}),
    ]
    expected, predicted = [], []
    for batch, labels in cases:
        result = agent.orchestrate(batch)
        expected.append(labels)
        predicted.append({x["type"] for x in result["issues"]})
    return multilabel_metrics(expected, predicted)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="artifacts/agentic_evaluation.json")
    args = parser.parse_args()
    results = {
        "evaluation_type": "repository golden-scenario regression suite",
        "warning": "Synthetic, hand-labelled scenarios measure rule agreement only; they do not establish real-world or production accuracy.",
        "projects": {
            "05_it_incident_coordinator": evaluate_incidents(),
            "06_procurement_invoice_auditor": evaluate_invoices(),
            "07_change_risk_reviewer": evaluate_change_risk(),
            "08_customer_support_assistant": evaluate_support(),
            "09_finops_anomaly_investigator": evaluate_finops(),
            "10_data_quality_remediation": evaluate_data_quality(),
        },
    }
    output = ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
