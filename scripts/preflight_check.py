#!/usr/bin/env python3
"""Run a compact MR design preflight check."""

from __future__ import annotations

import argparse
import json


def choose_regime(args: argparse.Namespace) -> str:
    if args.analysis_regime != "auto":
        return args.analysis_regime
    if args.suspected_overlap:
        return "overlap-aware"
    if args.cis_candidate:
        return "cis"
    if args.multivariable:
        return "mvmr"
    if args.report_only:
        return "report-only"
    return "standard"


def main() -> None:
    parser = argparse.ArgumentParser(description="Check route and design fit before MR execution.")
    parser.add_argument("--exposure-label", required=True)
    parser.add_argument("--outcome-label", required=True)
    parser.add_argument("--route", required=True, choices=["opengwas-api", "browser-download", "local-vcf", "local-table", "formatted-table"])
    parser.add_argument("--analysis-regime", default="auto", choices=["auto", "standard", "overlap-aware", "cis", "mvmr", "report-only"])
    parser.add_argument("--exposure-ancestry", default="")
    parser.add_argument("--outcome-ancestry", default="")
    parser.add_argument("--suspected-overlap", action="store_true")
    parser.add_argument("--binary-outcome", action="store_true")
    parser.add_argument("--cis-candidate", action="store_true")
    parser.add_argument("--multivariable", action="store_true")
    parser.add_argument("--report-only", action="store_true")
    args = parser.parse_args()

    warnings = []
    if args.suspected_overlap:
        warnings.append("Potential sample overlap detected; consider an overlap-aware lane such as MRlap.")
    if args.exposure_ancestry and args.outcome_ancestry and args.exposure_ancestry.lower() != args.outcome_ancestry.lower():
        warnings.append("Exposure and outcome ancestry do not match exactly; document transferability and heterogeneity risk.")
    if args.binary_outcome:
        warnings.append("Outcome is flagged as binary; report log-odds-scale assumptions clearly before OR conversion.")
    if args.route == "formatted-table":
        warnings.append("Formatted-table route assumes prior harmonisation choices are already encoded; verify provenance before reruns.")

    regime = choose_regime(args)
    record = {
        "exposure_label": args.exposure_label,
        "outcome_label": args.outcome_label,
        "route": args.route,
        "recommended_regime": regime,
        "warnings": warnings,
        "ready_for_execution": not args.report_only,
    }

    print(json.dumps(record, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
