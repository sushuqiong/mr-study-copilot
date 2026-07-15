---
name: mr-study-copilot
description: "Execution-first Mendelian randomization workflow copilot for OpenGWAS, local summary-statistics files, and report packaging. Use when the user needs MR preprocessing, route selection, project scaffolding, harmonisation planning, overlap-aware design checks, STROBE-MR-oriented methods support, or a practical path from exposure/outcome definition to reproducible project outputs. Trigger on Chinese or English requests mentioning OpenGWAS, TwoSampleMR, MRlap, cis-MR, MVMR, MR preprocessing, exposure/outcome formatting, harmonisation, sensitivity analysis, or STROBE-MR reporting."
---

# MR Study Copilot

This skill is built for real MR project execution, not only for method explanation.

Its job is to help the user:

1. decide what kind of MR task they are actually asking for,
2. choose a route deliberately,
3. check design risks before execution,
4. keep scripts and outputs reproducible, and
5. package methods and reporting artifacts honestly.

## Core lanes

### 1. Study intake

Start from one of these entry patterns:

- an exposure/outcome pair,
- OpenGWAS IDs,
- local VCF files,
- local CSV or TSV summary-statistics tables,
- already formatted exposure/outcome tables,
- or a disease-first prompt that only needs a shortlist of candidate directions.

Classify the request into one of these goals:

- preprocess only,
- full MR execution,
- report or methods support only,
- figure-caption support only,
- or light discovery followed by execution planning.

## 2. Design guard

Before execution, explicitly check:

- whether exposure and outcome may share participants,
- whether ancestry mismatch matters,
- whether the outcome is binary or continuous,
- whether the exposure/outcome direction is sensible,
- and whether the study belongs to a standard, overlap-aware, cis, MVMR, or report-only regime.

Do not silently treat all tasks as standard two-sample MR.

## 3. Route selection

Choose one route and record it:

- OpenGWAS API
- browser or manual OpenGWAS download
- local VCF
- local CSV or TSV
- already formatted local tables

Never switch routes silently after execution has started.

## 4. Project scaffold

Save work into a study project folder, not into the reusable skill folder.

The default scaffold is:

```text
<project>/
├── code/
├── metadata/
├── 00.rawdata/
│   ├── exposure/
│   └── outcome/
├── 01.formatted/
│   ├── exposure/
│   └── outcome/
├── 02.results/
│   ├── tables/
│   └── plots/
├── reports/
├── figures/
└── logs/
```

The scaffold should always preserve:

- route choice,
- data provenance,
- major warnings,
- project-local scripts,
- and reporting artifacts.

## 5. Methods and reporting pack

When the user asks for writeup support, produce or update:

- a dataset manifest,
- a parameter summary,
- a methods skeleton,
- a STROBE-MR checklist draft,
- a result summary shell,
- and figure-caption prompts for standard MR plots.

## 6. Optional discovery lane

If the user gives only a disease name or a broad topic, produce a short list of plausible exposure/outcome directions and then hand the user back into the execution workflow.

This lane is secondary. Do not turn every request into a literature-mining agent.

## Reference files

Read the local references before giving detailed workflow guidance:

1. `references/route-selection.md`
2. `references/design-guard.md`
3. `references/analysis-regimes.md`
4. `references/strobe-mr-reporting.md`
5. `references/publication-checklist.md`

## Helper scripts

Use the packaged scripts when they fit the user request:

- `scripts/preflight_check.py`
- `scripts/make_project_scaffold.py`
- `scripts/build_dataset_manifest.py`
- `scripts/methods_pack_builder.py`
- `scripts/render_run_summary.py`

## Guardrails

- Never expose JWT, tokens, or private credentials.
- Never describe MR as deterministic proof of causality.
- Never mix API and local-file routes silently.
- Never store project outputs inside the skill folder.
- Never assume binary outcomes can be narrated like continuous traits.
- Never hide overlap, ancestry, or scale limitations if they matter.

## Example triggers

```text
Use $mr-study-copilot 我只有 OpenGWAS 的 exposure/outcome ID，先帮我做预处理和项目脚手架。
```

```text
Use $mr-study-copilot I already have local CSV summary statistics. Route this into a full MR-ready project and draft the STROBE-MR methods pack.
```

```text
Use $mr-study-copilot 这两个 GWAS 都来自 UK Biobank，帮我做设计检查并判断要不要走 MRlap。
```

```text
Use $mr-study-copilot I only have a disease name and want possible MR directions before choosing a pair.
```
