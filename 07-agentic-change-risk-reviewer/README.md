# 07 — Agentic Change Risk Reviewer
A local multi-stage workflow reviews proposed software changes before release. Intake validates metadata; a risk specialist flags security, database and deployment signals; a planner proposes checks; a safety gate holds high-risk or untested changes for human review. It never runs commands or deploys code.

## Architecture
```mermaid
flowchart TD
 A[Change request] --> B[Intake agent]
 B --> C[Risk assessment agent]
 C --> D[Validation planner]
 D --> E[Human-review safety gate]
 E --> F[Report and trace]
```

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/agent.py --input examples/change.json
pytest -q
```

## Safeguards and limitations
The rules are transparent but keyword-based; they can miss context and create false positives. This is a deterministic educational MVP, not an LLM code reviewer. It reviews change metadata rather than full diffs, and does not replace security review, CI or release approval. The output explicitly marks execution as not performed. No GitHub, ticketing or deployment adapter is enabled.
