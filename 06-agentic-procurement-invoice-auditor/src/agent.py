"""Invoice audit workflow with local policy checks and payment safety boundaries."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

VENDOR_POLICIES = {
    "ACME Office Supplies": {"currency": "INR", "max_auto_review_amount": 25000, "requires_po": True},
    "Northwind Software": {"currency": "INR", "max_auto_review_amount": 100000, "requires_po": True},
}


def _finite_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate_invoice(invoice: dict) -> list[str]:
    if not isinstance(invoice, dict):
        raise ValueError("invoice must be an object")
    issues = []
    for field in ("invoice_id", "vendor", "po_number"):
        value = invoice.get(field)
        if not isinstance(value, str) or not value.strip():
            issues.append(f"missing_{'purchase_order' if field == 'po_number' else field}")
    items = invoice.get("line_items")
    if not isinstance(items, list) or not items:
        issues.append("missing_line_items")
        items = []
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            issues.append(f"invalid_line_item_{index}")
            continue
        quantity = item.get("quantity")
        unit_price = item.get("unit_price")
        if not _finite_number(quantity) or not _finite_number(unit_price) or quantity <= 0 or unit_price < 0:
            issues.append(f"invalid_line_item_{index}")
    total = invoice.get("total")
    if not _finite_number(total) or total < 0:
        issues.append("invalid_total")
    currency = invoice.get("currency", "INR")
    if not isinstance(currency, str) or not currency.strip():
        issues.append("invalid_currency")
    return issues


def calculate_line_total(invoice: dict) -> float:
    if not isinstance(invoice, dict) or not isinstance(invoice.get("line_items"), list):
        raise ValueError("invoice must contain a line_items list")
    total = 0.0
    for item in invoice["line_items"]:
        if not isinstance(item, dict):
            raise ValueError("each line item must be an object")
        quantity, price = item.get("quantity"), item.get("unit_price")
        if not _finite_number(quantity) or not _finite_number(price) or quantity <= 0 or price < 0:
            raise ValueError("line item quantity and unit price must be finite valid numbers")
        total += quantity * price
    if not math.isfinite(total):
        raise ValueError("calculated invoice total is not finite")
    return round(total, 2)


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
    issues = validate_invoice(invoice)
    if known_invoice_ids is not None and not isinstance(known_invoice_ids, list):
        raise ValueError("known_invoice_ids must be a list")
    known_invoice_ids = known_invoice_ids or []
    if not all(isinstance(value, str) for value in known_invoice_ids):
        raise ValueError("known invoice identifiers must be strings")
    policy_result = check_vendor_policy(invoice)
    issues.extend(policy_result["policy_issues"])
    if invoice.get("invoice_id") in known_invoice_ids:
        issues.append("possible_duplicate_invoice")
    invalid_lines = any(x.startswith("invalid_line_item") for x in issues)
    calculated = None
    if not invalid_lines and isinstance(invoice.get("line_items"), list) and invoice["line_items"]:
        calculated = calculate_line_total(invoice)
    declared = invoice.get("total")
    variance = round(float(declared) - calculated, 2) if calculated is not None and _finite_number(declared) else None
    if variance is not None and abs(variance) > 0.01:
        issues.append("line_total_mismatch")
    policy = policy_result["policy"]
    if not policy_result["known_vendor"]:
        route = "manual_vendor_review"
    elif issues:
        route = "procurement_exception_queue"
    elif declared > policy["max_auto_review_amount"]:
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
    if not isinstance(payload, dict) or not isinstance(payload.get("invoice"), dict):
        raise SystemExit("Input must contain an invoice object")
    print(json.dumps(audit_invoice(payload["invoice"], payload.get("known_invoice_ids", [])), indent=2))


if __name__ == "__main__":
    main()
