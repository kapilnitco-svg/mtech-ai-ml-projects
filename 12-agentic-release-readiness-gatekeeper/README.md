# 12. Agentic Release Readiness & Deployment Gatekeeper

A local release-review orchestrator that validates a release manifest, evaluates test/security/migration/rollback/owner checks, applies environment policy, and returns a release decision with blockers and warnings.

## Architecture

`Release manifest → schema validator → CI/security/migration check tools → policy retriever → risk evaluator → human release-manager decision`

The MVP uses local JSON evidence and transparent rules. It is not connected to a CI provider or deployment platform.

## Run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/agent.py --input examples/release.json
pytest -q
```

## Safety and limitations

- The example is synthetic; check results must be supplied by a trusted CI/security system in production.
- The agent never deploys, merges, changes infrastructure, or bypasses approval.
- A `ready_for_human_release_approval` decision is not deployment authorization.
- Production adoption needs authenticated evidence adapters, signed artifacts, policy ownership, audit retention, and integration tests.
