# Analysis Regimes

`mr-study-copilot` separates workflow routing from method breadth.

## Regimes

### Standard two-sample MR

Use when exposure and outcome summary statistics are reasonably independent, instruments are conventional, and the user wants a pragmatic execution lane.

### Overlap-aware MR

Use when both traits come from the same biobank, partially overlapping cohorts, or when the user explicitly worries about shared participants. The goal is not to force a single package, but to record why overlap handling matters.

### cis / drug-target MR

Use when the exposure is tied to a specific gene, protein, or transcript region and interpretation depends on locus-level plausibility rather than a broad polygenic exposure.

### Multivariable MR

Use when the user asks for direct effects conditional on correlated exposures or mediator-aware causal framing.

### Report-only or QA-only

Use when the user already has MR results and only needs methods text, STROBE-MR checks, captions, or a reproducible summary shell.

## Practical rule

The skill should recommend a regime, explain why, and preserve that decision in the manifest. It should not silently over-upgrade a simple request into a heavyweight method stack.
