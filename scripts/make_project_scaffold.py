#!/usr/bin/env python3
"""Create a portable Mendelian randomization project scaffold."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DEFAULT_DIRS = [
    "code",
    "metadata",
    "00.rawdata/exposure",
    "00.rawdata/outcome",
    "01.formatted/exposure",
    "01.formatted/outcome",
    "02.results/tables",
    "02.results/plots",
    "reports",
    "figures",
    "logs",
]


def slugify(value: str) -> str:
    return "-".join(part for part in "".join(ch.lower() if ch.isalnum() else "-" for ch in value).split("-") if part)


def build_readme(project_root: Path, exposure: str, outcome: str) -> str:
    return f"""# MR project scaffold

This project was scaffolded for the causal direction:

- Exposure: {exposure}
- Outcome: {outcome}

## Notes

- Keep raw downloads under `00.rawdata/`.
- Save formatted analysis-ready tables under `01.formatted/`.
- Save runnable scripts under `code/`.
- Save methods, summaries, and checklist drafts under `reports/`.
- Do not store credentials or tokens in this folder.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a reusable MR project scaffold.")
    parser.add_argument("--project-root", required=True, help="Destination project directory.")
    parser.add_argument("--exposure-label", required=True, help="Human-readable exposure label.")
    parser.add_argument("--outcome-label", required=True, help="Human-readable outcome label.")
    parser.add_argument("--project-name", help="Optional project name override.")
    args = parser.parse_args()

    project_root = Path(args.project_root).expanduser().resolve()
    project_root.mkdir(parents=True, exist_ok=True)

    for relative in DEFAULT_DIRS:
        (project_root / relative).mkdir(parents=True, exist_ok=True)

    project_name = args.project_name or f"{slugify(args.exposure_label)}-to-{slugify(args.outcome_label)}"
    scaffold_record = {
        "project_name": project_name,
        "project_root": str(project_root),
        "exposure_label": args.exposure_label,
        "outcome_label": args.outcome_label,
        "created_by": "mr-study-copilot",
        "directories": DEFAULT_DIRS,
    }

    (project_root / "README.md").write_text(
        build_readme(project_root, args.exposure_label, args.outcome_label),
        encoding="utf-8",
    )
    (project_root / "metadata" / "scaffold_record.json").write_text(
        json.dumps(scaffold_record, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (project_root / "metadata" / "dataset_card_template.json").write_text(
        json.dumps(
            {
                "exposure": {"label": args.exposure_label, "source": "", "ancestry": "", "sample_size": ""},
                "outcome": {"label": args.outcome_label, "source": "", "ancestry": "", "sample_size": ""},
                "route": "",
                "analysis_regime": "",
                "notes": [],
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print(f"Scaffold created at: {project_root}")


if __name__ == "__main__":
    main()
