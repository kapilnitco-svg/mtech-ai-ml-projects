# Agentic Procurement Invoice Auditor

A local-first procurement workflow that validates invoice structure, recalculates line totals, checks vendor rules, detects duplicate invoice IDs, and routes exceptions for human review.

## Why this project

The workflow demonstrates a practical business agent that coordinates specialized tools and applies deterministic controls before handing work to a person. It uses sample JSON records and local vendor policies; it does not connect to an ERP or payment rail.

## Workflow

1. **Intake agent** validates required invoice fields and line items.
2. **Calculation tool** recomputes line totals and checks the declared total.
3. **Vendor-policy tool** checks known vendors, currency, and purchase-order requirements.
4. **Duplicate check** compares the invoice ID against a supplied local registry.
5. **Routing agent** selects standard AP review, procurement exception, manager approval, or manual vendor review.

```mermaid
flowchart TD
 A[Invoice JSON] --> B[Input validation]
 B --> C[Line-item calculation]
 B --> D[Vendor policy lookup]
 B --> E[Duplicate check]
 C --> F[Exception and routing agent]
 D --> F
 E --> F
 F --> G[Human review queue decision]
```

## Run locally

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/agent.py --input examples/invoice.json
```

## Tests

```bash
python -m pytest -q
```

## Safety and limitations

- Sample vendor policies and invoice records are illustrative.
- No ERP, email, bank, or payment API is called.
- The workflow never approves or sends payments.
- Duplicate detection uses only the supplied invoice-ID list; it is not connected to a finance database.
- Production use requires validated tax/accounting rules, secure document ingestion, access controls, audit logs, and human approval.
