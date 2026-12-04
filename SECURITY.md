# Security Policy

## Scope

This repository contains educational AI/ML prototypes. It is not a production service and should not be assumed secure for deployment without a separate security review.

## Reporting a concern

Please do not publish secrets, personal information, or exploit details in public issues. Contact the repository maintainer privately through GitHub's available private contact options and include:
- A concise description of the issue
- Affected file or component
- Steps to reproduce, where safe
- Potential impact

## Safe-use requirements

- Never commit AWS keys, tokens, passwords, or private configuration.
- Use IAM least privilege for any AWS deployment.
- Do not expose the SMS API publicly without appropriate authentication, rate limiting, and monitoring.
- Do not upload identifiable citizen complaints or rehabilitation video without valid consent and legal basis.
- Treat model predictions as decision support; retain human review for consequential decisions.
- The PhysioVision prototype is not a medical device.
