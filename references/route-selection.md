# Route Selection Guide

`mr-study-copilot` starts by choosing a data route instead of assuming every MR study should use the same source.

## Supported routes

| Route | Best for | Main checks |
|---|---|---|
| OpenGWAS API | Fast retrieval when IDs are known and JWT is configured | token availability, live metadata, API path stability |
| Browser/manual OpenGWAS download | JWT-free or user-controlled download sessions | actual download completion, VCF/TBI pairing, temporary link handling |
| Local VCF | Existing summary-stat files already downloaded | file integrity, build, role assignment, index presence |
| Local CSV/TSV | Institution or collaborator tables | column mapping, effect scale, allele fields, units |
| Formatted exposure/outcome tables | Mid-project reruns and report generation | object provenance, prior harmonisation assumptions |

## Default policy

1. Prefer the route explicitly requested by the user.
2. Never switch routes silently.
3. Record the chosen route in the dataset manifest and run log.
4. Keep transient download details out of public writeups.

## When to stop and ask for confirmation

- Multiple OpenGWAS candidates fit the same trait label.
- Exposure/outcome direction is ambiguous.
- The user appears to mix API-derived and local-file-derived inputs in one step.
- Key metadata are missing for binary outcomes or ancestry-sensitive analyses.
