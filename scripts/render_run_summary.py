#!/usr/bin/env python3
"""Render a compact run summary from available project artifacts."""

from __future__ import annotations

import json
from pathlib import Path


def list_relative_files(base: Path, subdir: str) -> list[str]:
    path = base / subdir
    if not path.exists():
        return []
    return sorted(str(item.relative_to(base)) for item in path.rglob("*") if item.is_file())


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Summarize MR project artifacts.")
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args()

    project_root = Path(args.project_root).expanduser().resolve()
    reports_dir = project_root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    manifest_path = project_root / "metadata" / "dataset_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    exposure = manifest.get("exposure", {}).get("label", "Exposure trait")
    outcome = manifest.get("outcome", {}).get("label", "Outcome trait")

    tables = list_relative_files(project_root, "02.results/tables")
    plots = list_relative_files(project_root, "02.results/plots")
    report_files = list_relative_files(project_root, "reports")

    summary = f"""# Run summary

## Study
- Exposure: {exposure}
- Outcome: {outcome}
- Route: {manifest.get("route", "unknown")}
- Analysis regime: {manifest.get("analysis_regime", "unknown")}

## Tables
{chr(10).join(f"- {item}" for item in tables) if tables else "- No tables detected yet"}

## Plots
{chr(10).join(f"- {item}" for item in plots) if plots else "- No plots detected yet"}

## Report artifacts
{chr(10).join(f"- {item}" for item in report_files if not item.endswith('run_summary.md')) if report_files else "- No report artifacts detected yet"}
"""

    (reports_dir / "run_summary.md").write_text(summary, encoding="utf-8")
    print(f"Run summary written to: {reports_dir / 'run_summary.md'}")


if __name__ == "__main__":
    main()
