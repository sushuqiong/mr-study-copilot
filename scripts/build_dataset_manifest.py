#!/usr/bin/env python3
"""Build a compact dataset manifest for an MR study."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def as_int_or_text(value: str) -> int | str:
    if not value:
        return ""
    try:
        return int(value)
    except ValueError:
        return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Write manifest files for MR datasets.")
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--route", required=True, choices=["opengwas-api", "browser-download", "local-vcf", "local-table", "formatted-table"])
    parser.add_argument("--analysis-regime", required=True, choices=["standard", "overlap-aware", "cis", "mvmr", "report-only"])
    parser.add_argument("--exposure-label", required=True)
    parser.add_argument("--outcome-label", required=True)
    parser.add_argument("--exposure-id", default="")
    parser.add_argument("--outcome-id", default="")
    parser.add_argument("--exposure-source", default="")
    parser.add_argument("--outcome-source", default="")
    parser.add_argument("--exposure-ancestry", default="")
    parser.add_argument("--outcome-ancestry", default="")
    parser.add_argument("--exposure-sample-size", default="")
    parser.add_argument("--outcome-sample-size", default="")
    parser.add_argument("--binary-outcome", action="store_true")
    args = parser.parse_args()

    project_root = Path(args.project_root).expanduser().resolve()
    metadata_dir = project_root / "metadata"
    metadata_dir.mkdir(parents=True, exist_ok=True)

    manifest = {
        "skill": "mr-study-copilot",
        "route": args.route,
        "analysis_regime": args.analysis_regime,
        "binary_outcome": args.binary_outcome,
        "exposure": {
            "label": args.exposure_label,
            "id": args.exposure_id,
            "source": args.exposure_source,
            "ancestry": args.exposure_ancestry,
            "sample_size": as_int_or_text(args.exposure_sample_size),
        },
        "outcome": {
            "label": args.outcome_label,
            "id": args.outcome_id,
            "source": args.outcome_source,
            "ancestry": args.outcome_ancestry,
            "sample_size": as_int_or_text(args.outcome_sample_size),
        },
    }

    (metadata_dir / "dataset_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    with (metadata_dir / "dataset_selection.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(["role", "label", "id", "source", "ancestry", "sample_size"])
        writer.writerow(["exposure", args.exposure_label, args.exposure_id, args.exposure_source, args.exposure_ancestry, args.exposure_sample_size])
        writer.writerow(["outcome", args.outcome_label, args.outcome_id, args.outcome_source, args.outcome_ancestry, args.outcome_sample_size])

    print(f"Manifest written to: {metadata_dir}")


if __name__ == "__main__":
    main()
