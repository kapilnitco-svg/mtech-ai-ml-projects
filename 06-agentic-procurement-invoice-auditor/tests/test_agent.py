import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from agent import audit_invoice, calculate_line_total, validate_invoice


def invoice(**overrides):
    data = {
        "invoice_id": "INV-100",
        "vendor": "ACME Office Supplies",
        "po_number": "PO-55",
        "currency": "INR",
        "line_items": [{"description": "Paper", "quantity": 10, "unit_price": 100}],
        "total": 1000,
    }
    data.update(overrides)
    return data


def test_line_total_calculation():
    assert calculate_line_total(invoice()) == 1000


def test_valid_invoice_routes_to_standard_review():
    result = audit_invoice(invoice())
    assert result["routing"] == "standard_accounts_payable_review"
    assert result["payment_status"] == "not_processed"


def test_duplicate_is_flagged():
    result = audit_invoice(invoice(), ["INV-100"])
    assert "possible_duplicate_invoice" in result["issues"]
    assert result["routing"] == "procurement_exception_queue"


def test_total_mismatch_is_flagged():
    result = audit_invoice(invoice(total=1300))
    assert "line_total_mismatch" in result["issues"]
    assert result["variance"] == 300
    assert result["human_review_required"] is True


def test_unknown_vendor_routes_to_manual_review():
    result = audit_invoice(invoice(vendor="Unknown Vendor"))
    assert result["routing"] == "manual_vendor_review"


def test_missing_purchase_order_is_flagged():
    result = audit_invoice(invoice(po_number=""))
    assert "missing_purchase_order" in result["issues"]
    assert result["routing"] == "procurement_exception_queue"


def test_invalid_quantity_is_reported():
    result = audit_invoice(invoice(line_items=[{"quantity": 0, "unit_price": 10}]))
    assert "invalid_line_item_0" in result["issues"]
    assert result["calculated_line_total"] is None


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), -1, True, "100"])
def test_invalid_amounts_are_flagged_without_crashing(bad):
    result = audit_invoice(invoice(total=bad))
    assert "invalid_total" in result["issues"]
    assert result["routing"] == "procurement_exception_queue"


@pytest.mark.parametrize("item", [
    {"quantity": float("nan"), "unit_price": 1},
    {"quantity": 1, "unit_price": float("inf")},
    {"quantity": True, "unit_price": 1},
    None,
])
def test_invalid_line_items_are_flagged(item):
    result = audit_invoice(invoice(line_items=[item]))
    assert "invalid_line_item_0" in result["issues"]
    assert result["calculated_line_total"] is None


def test_rejects_non_object_invoice_and_bad_duplicate_index():
    with pytest.raises(ValueError):
        validate_invoice([])
    with pytest.raises(ValueError):
        audit_invoice(invoice(), "INV-100")


def test_large_valid_invoice_requires_manager_approval():
    result = audit_invoice(invoice(total=30000, line_items=[{"quantity": 300, "unit_price": 100}]))
    assert result["routing"] == "manager_approval"
    assert result["payment_status"] == "not_processed"
