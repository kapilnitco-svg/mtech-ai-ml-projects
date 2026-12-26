# Security Audit Notes

## Automated checks

The repository's security workflow runs on pushes, pull requests, and weekly:

- **Bandit** scans first-party Python code for medium/high-severity security patterns.
- **pip-audit** checks every project `requirements.txt` manifest for known Python package vulnerabilities.
- The workflow uses read-only repository permissions and does not need project secrets.

## Findings and remediation

### REHAB26 metadata download

The metadata inspection script downloads a fixed Zenodo CSV URL. The script now checks that the URL uses HTTPS and the exact approved `zenodo.org` host before opening it. Bandit's B310 suppression is limited to that single fixed-URL call; no user-supplied URL is accepted.

### CNN/DailyMail benchmark source

The Hugging Face dataset download now pins the dataset repository to immutable revision `96df5e6` rather than following a moving branch. The dataset configuration remains `3.0.0`.

### Pillow dependency

The first dependency audit found Pillow 13.0.0 in the complaint-classification environment, affected by CVE-2026-137940. The project requirements now set a minimum of Pillow 13.1.0. This is a dependency-resolution fix; the complete audit must pass before the remediation is considered verified.

## Review policy

- Do not suppress a security finding without documenting the exact call site and why the input is trusted.
- Do not bulk-upgrade unrelated packages just to silence a scanner; check compatibility and rerun project tests.
- Treat transitive dependency alerts as real until reviewed.
- A clean static scan is not proof of security. It supplements, rather than replaces, code review, threat modelling, and runtime testing.
