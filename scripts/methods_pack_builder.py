#!/usr/bin/env python3
"""Generate a lightweight methods and reporting pack for an MR project."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_manifest(project_root: Path) -> dict:
    manifest_path = project_root / "metadata" / "dataset_manifest.json"
    if manifest_path.exists():
        return json.loads(manifest_path.read_text(encoding="utf-8"))
    return {}


def main() -> None:
    parser = argparse.ArgumentParser(description="Create STROBE-MR-oriented report drafts.")
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--primary-method", default="IVW with supporting sensitivity analyses")
    parser.add_argument("--binary-outcome", action="store_true")
    parser.add_argument("--exposure-unit", default="per unit defined in the source GWAS")
    parser.add_argument("--outcome-unit", default="per unit defined in the source GWAS")
    args = parser.parse_args()

    project_root = Path(args.project_root).expanduser().resolve()
    reports_dir = project_root / "reports"
    figures_dir = project_root / "figures"
    reports_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    manifest = load_manifest(project_root)
    exposure = manifest.get("exposure", {}).get("label", "Exposure trait")
    outcome = manifest.get("outcome", {}).get("label", "Outcome trait")
    route = manifest.get("route", "unspecified route")
    regime = manifest.get("analysis_regime", "unspecified regime")

    methods = f"""# Methods skeleton

## Study objective
We evaluated whether genetically predicted {exposure} was associated with {outcome} using a Mendelian randomization framework.

## Data sources
The exposure and outcome summary statistics were prepared through the `{route}` route and tracked in the project manifest.

## Analysis design
The project was routed to the `{regime}` regime. The primary analytical method was {args.primary_method}.

## Reporting notes
- Exposure unit: {args.exposure_unit}
- Outcome unit: {args.outcome_unit}
- Binary outcome: {"yes" if args.binary_outcome else "no"}
- Replace placeholders with actual instrument thresholds, harmonisation settings, and sensitivity analyses used in the run.
"""

    strobe = f"""# STROBE-MR checklist draft

- [ ] State the causal direction explicitly: {exposure} -> {outcome}
- [ ] Describe exposure and outcome sources
- [ ] Report instrument selection rules
- [ ] Report route used: {route}
- [ ] Describe harmonisation choices
- [ ] Describe primary method: {args.primary_method}
- [ ] Report sensitivity analyses
- [ ] Discuss overlap, ancestry, and scale limitations
- [ ] Avoid language that implies deterministic proof of causality
"""

    result_shell = f"""# Result summary shell

## Primary finding
Report the main estimate for genetically predicted {exposure} on {outcome}, including the effect size, confidence interval, and p-value.

## Sensitivity interpretation
Summarize heterogeneity, pleiotropy, directionality, and leave-one-out findings only if they were actually run.

## Caution
State clearly whether the pattern supports, weakens, or does not support causal-effect evidence under the chosen MR assumptions.
"""

    captions = f"""# Figure caption prompts

1. Scatter plot
   - "Scatter plot showing SNP-level associations for genetically predicted {exposure} and {outcome}, with the primary MR slope and sensitivity-model slopes overlaid."

2. Forest plot
   - "Forest plot summarizing SNP-specific and pooled Mendelian randomization estimates for {exposure} on {outcome}."

3. Leave-one-out plot
   - "Leave-one-out analysis assessing the stability of the pooled MR estimate for {exposure} on {outcome} after sequential removal of each instrument."

4. Funnel plot
   - "Funnel plot used to visually inspect directional asymmetry among SNP-level MR estimates for the {exposure}-{outcome} analysis."
"""

    (reports_dir / "methods_skeleton.md").write_text(methods, encoding="utf-8")
    (reports_dir / "strobe_mr_checklist_draft.md").write_text(strobe, encoding="utf-8")
    (reports_dir / "result_summary_shell.md").write_text(result_shell, encoding="utf-8")
    (figures_dir / "mr_figure_caption_prompts.md").write_text(captions, encoding="utf-8")

    print(f"Methods pack written to: {reports_dir}")


if __name__ == "__main__":
    main()
