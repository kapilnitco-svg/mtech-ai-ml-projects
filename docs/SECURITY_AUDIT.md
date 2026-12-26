# Security Audit Notes

## Automated checks

The repository's security workflow runs on pushes, pull requests, and weekly:

- **Bandit** scans first-party Python code for medium/high-severity security patterns.
- **pip-audit** checks every base and optional `requirements*.txt` manifest, including the optional LLM SDK, for known Python package vulnerabilities.
- The workflow uses read-only repository permissions and does not need project secrets.

## Findings and remediation

### REHAB26 metadata download

The metadata inspection script downloads a fixed Zenodo CSV URL. The script now checks that the URL uses HTTPS and the exact approved `zenodo.org` host before opening it. Bandit's B310 suppression is limited to that single fixed-URL call; no user-supplied URL is accepted.

### CNN/DailyMail benchmark source

The Hugging Face dataset download now pins the dataset repository to immutable revision `96df5e6` rather than following a moving branch. The dataset configuration remains `3.0.0`.

### Pillow dependency — documented exception

The dependency audit found Pillow 13.0.0 in the complaint-classification and PhysioVision environments, affected by CVE-2026-137940. The available package index in the CI environment did not provide the reported fixed release, so setting a minimum version of 13.1.0 made dependency resolution fail. Neither project calls Pillow's ImageMath integer division or modulo operations; the advisory describes a crash requiring those operations on a crafted image. The security workflow therefore documents and narrowly ignores this single CVE for these two affected manifests only, while continuing to fail on other known vulnerabilities.

This is a **temporary, context-based exception**, not a claim that Pillow is patched. Revisit it as soon as a fixed upstream release is installable. Do not add ImageMath processing of untrusted images while this exception remains.

## Review policy

- Do not suppress a security finding without documenting the exact call site and why the input is trusted.
- Do not bulk-upgrade unrelated packages just to silence a scanner; check compatibility and rerun project tests.
- Treat transitive dependency alerts as real until reviewed.
- A clean static scan is not proof of security. It supplements, rather than replaces, code review, threat modelling, and runtime testing.
