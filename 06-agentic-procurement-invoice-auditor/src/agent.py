"""Agentic procurement invoice audit workflow using local policy and mock records."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

VENDOR_POLICIES = {
    "ACME Office Supplies": {"currency": "INR", "max_auto_review_amount": 25000, "requires_po": True},
    "Northwind Software": {"currency": "INR", "max_auto_review_amount": 100000, "requires_po": True},
}

def validate_invoice(invoice: dict) -> list[str]:
    issues = []
    if not invoice.get("invoice_id"):
        issues.append("missing_invoice_id")
    if not invoice.get("vendor"):
        issues.append("missing_vendor")
    if not invoice.get("po_number"):
        issues.append("missing_purchase_order")
    if not invoice.get("line_items"):
        issues.append("missing_line_items")
    for index, item in enumerate(invoice.get("line_items", [])):
        try:
            quantity = float(item["quantity"])
            unit_price = float(item["unit_price"])
            if quantity <= 0 or unit_price < 0:
                issues.append(f"invalid_line_item_{index}")
        except (KeyError, TypeError, ValueError):
            issues.append(f"invalid_line_item_{index}")
    try:
        total = float(invoice["total"])
        if total < 0:
            issues.append("invalid_total")
    except (KeyError, TypeError, ValueError):
        issues.append("invalid_total")
    return issues

def calculate_line_total(invoice: dict) -> float:
    return round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in invoice.get("line_items", [])), 2)

def check_vendor_policy(invoice: dict) -> dict:
    policy = VENDOR_POLICIES.get(invoice.get("vendor"))
    if policy is None:
        return {"known_vendor": False, "policy_issues": ["unknown_vendor"], "policy": None}
    issues = []
    if policy["requires_po"] and not invoice.get("po_number"):
        issues.append("purchase_order_required")
    if invoice.get("currency", "INR") != policy["currency"]:
        issues.append("currency_mismatch")
    return {"known_vendor": True, "policy_issues": issues, "policy": policy}

def audit_invoice(invoice: dict, known_invoice_ids: list[str] | None = None) -> dict:
    known_invoice_ids = known_invoice_ids or []
    issues = validate_invoice(invoice)
    policy_result = check_vendor_policy(invoice)
    issues.extend(policy_result["policy_issues"])
    if invoice.get("invoice_id") in known_invoice_ids:
        issues.append("possible_duplicate_invoice")
    calculated = calculate_line_total(invoice) if not any(x.startswith("invalid_line_item") for x in issues) else None
    declared = invoice.get("total")
    variance = round(float(declared) - calculated, 2) if calculated is not None and declared is not None else None
    if variance is not None and abs(variance) > 0.01:
        issues.append("line_total_mismatch")
    policy = policy_result["policy"]
    if not policy_result["known_vendor"]:
        route = "manual_vendor_review"
    elif issues:
        route = "procurement_exception_queue"
    elif float(invoice["total"]) > policy["max_auto_review_amount"]:
        route = "manager_approval"
    else:
        route = "standard_accounts_payable_review"
    return {
        "invoice_id": invoice.get("invoice_id", "UNASSIGNED"),
        "vendor": invoice.get("vendor", "UNKNOWN"),
        "calculated_line_total": calculated,
        "declared_total": declared,
        "variance": variance,
        "issues": sorted(set(issues)),
        "routing": route,
        "payment_status": "not_processed",
        "human_review_required": route != "standard_accounts_payable_review",
        "audit_note": "This workflow audits and routes only; it never approves or sends a payment.",
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="examples/invoice.json")
    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(audit_invoice(payload["invoice"], payload.get("known_invoice_ids", [])), indent=2))

if __name__ == "__main__":
    main()
