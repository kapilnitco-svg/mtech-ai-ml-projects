# Contributing

Thank you for helping improve this academic portfolio.

## Before changing code

1. Read the README in the project folder you are changing.
2. Check dataset and model licences in [CITATION.md](CITATION.md).
3. Keep raw datasets, model weights, credentials, and personal information out of Git.
4. Keep changes focused on one project where possible.

## Local checks

Use Python 3.11 unless a project README specifies otherwise. Create a separate virtual environment for each project.

Run the relevant tests:

```bash
python -m pytest -q 01-government-complaint-classification/tests
python -m pytest -q 02-physiovision-ai/tests
python -m pytest -q 03-evidence-grounded-summarization/tests
python -m pytest -q 04-sms-spam-detection/tests
```

Run syntax checks:

```bash
python -m compileall -q 01-government-complaint-classification 02-physiovision-ai 03-evidence-grounded-summarization 04-sms-spam-detection
```

## Experiment reporting

Every reported result should include:
- Dataset name/version and source
- Number of examples and split strategy
- Random seed, where applicable
- Metric definitions and measured values
- Confusion matrix or task-appropriate error analysis
- Known limitations

Do not tune against the final test set or report synthetic smoke-test data as model performance. Distinguish paper-reported values from results independently reproduced in this repository.

## Pull requests

- Explain the problem and the change.
- Include tests or a clear reason tests are not applicable.
- Update the relevant project README and roadmap.
- Avoid committing generated artifacts unless they are intentionally small and useful.
