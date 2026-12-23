<div align="center">

**Skill Atelier · 13 public Agent Skills**

[中英文首发 / Bilingual Launch](https://sushuqiong.github.io/agent-skills-showcase/launch-2026-12.html) · [完整作品集 / Explore the Collection](https://sushuqiong.github.io/agent-skills-showcase/)

</div>

---

<p align="center">
  <img src="assets/repo-cover.svg" alt="mr-study-copilot cover" width="100%">
</p>

<p align="center">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white"></a>
  <a href="https://api.opengwas.io/"><img alt="OpenGWAS" src="https://img.shields.io/badge/OpenGWAS-route--aware-2563EB"></a>
  <a href="https://mrcieu.github.io/TwoSampleMR/"><img alt="TwoSampleMR" src="https://img.shields.io/badge/TwoSampleMR-supported-0F766E"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/sushuqiong/mr-study-copilot"></a>
  <a href="https://github.com/sushuqiong/mr-study-copilot/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/sushuqiong/mr-study-copilot?style=social"></a>
</p>

# mr-study-copilot

Take a real Mendelian randomization study from intake to scaffolded, report-ready outputs without collapsing into a one-off script mess.

`mr-study-copilot` is a local Codex skill and lightweight helper-toolkit for **execution-first MR workflows**. It helps medical graduate students and biomedical researchers route OpenGWAS or local summary-statistics inputs into a reproducible project structure, check key design risks early, and draft a STROBE-MR-friendly reporting pack.

## Why this is different

- **Execution-first, not encyclopedia-first**: this repo is built around getting a real MR project into a usable state.
- **Route-aware**: OpenGWAS API, browser/manual download, local VCF, and local tables are treated as different paths, not hand-waved as "same enough".
- **Design guard before run**: overlap, ancestry, outcome scale, and regime fit are checked before the workflow gets overly committed.
- **Report packaging built in**: the skill can generate methods, checklist, summary-shell, and figure-caption scaffolds even when the user already has results.
- **Chinese-friendly, public-ready**: English README for GitHub readability, Chinese examples for the actual target users.

## What it helps you answer

- I have OpenGWAS IDs. What route should I use and what project structure should I start with?
- I already have local CSV or VCF files. How do I keep the run reproducible instead of hacking the analysis inline?
- These GWAS may overlap. Should I still treat this as standard two-sample MR?
- I only need methods text and a STROBE-MR draft. Can I skip rerunning everything?
- I only have a disease name. Can I shortlist plausible MR directions before committing to a pair?

## Workflow

```mermaid
flowchart LR
    A["Study intake<br/>pair, IDs, local files, or disease-first prompt"] --> B["Route selector<br/>API, browser, VCF, CSV, formatted tables"]
    B --> C["Design guard<br/>overlap, ancestry, scale, direction"]
    C --> D["Regime router<br/>standard, overlap-aware, cis, MVMR, report-only"]
    D --> E["Project scaffold<br/>manifest, code, logs, outputs"]
    E --> F["Methods and report pack<br/>STROBE-MR draft, result shell, captions"]
```

## Workflow visual

<p align="center">
  <img src="assets/workflow-card.svg" alt="Workflow card" width="92%">
</p>

## Repository contents

| Path | Purpose |
|---|---|
| `SKILL.md` | Core Codex skill instructions and guardrails |
| `scripts/preflight_check.py` | Compact route and design-risk checker |
| `scripts/make_project_scaffold.py` | Portable MR project scaffold generator |
| `scripts/build_dataset_manifest.py` | Dataset manifest and selection-table builder |
| `scripts/methods_pack_builder.py` | Methods, STROBE-MR, result-shell, and caption draft generator |
| `scripts/render_run_summary.py` | Render a compact summary from project artifacts |
| `references/` | Route, design, regime, STROBE-MR, publication notes, and release process guidance |
| `agents/openai.yaml` | UI metadata for the skill |

## Comparison

| Tool type | Good at | Weak point | `mr-study-copilot` stance |
|---|---|---|---|
| Execution-only MR scripts | Fast reruns for one familiar pipeline | Brittle when route or study design changes | Adds intake, route choice, and scaffold discipline |
| Method-only MR reference skills | Broad method coverage | Easy to stay abstract and never become project-ready | Keeps a narrower, project-execution center |
| Fully autonomous discovery agents | Disease-first exploration | Can overreach, require more infrastructure, or drift from user intent | Keeps discovery as a light optional lane, not the default identity |

## Quick start: build a scaffold

```powershell
git clone https://github.com/sushuqiong/mr-study-copilot.git
cd mr-study-copilot

python .\scripts\make_project_scaffold.py `
  --project-root "E:\MR\BMI_to_T2D" `
  --exposure-label "body mass index" `
  --outcome-label "type 2 diabetes"
```

Run a design preflight:

```powershell
python .\scripts\preflight_check.py `
  --exposure-label "body mass index" `
  --outcome-label "type 2 diabetes" `
  --route opengwas-api `
  --exposure-ancestry EUR `
  --outcome-ancestry EUR `
  --binary-outcome
```

Build a dataset manifest:

```powershell
python .\scripts\build_dataset_manifest.py `
  --project-root "E:\MR\BMI_to_T2D" `
  --route opengwas-api `
  --analysis-regime standard `
  --exposure-label "body mass index" `
  --outcome-label "type 2 diabetes" `
  --exposure-id "ieu-a-2" `
  --outcome-id "ebi-a-GCST006867"
```

Create a methods/report pack:

```powershell
python .\scripts\methods_pack_builder.py `
  --project-root "E:\MR\BMI_to_T2D" `
  --binary-outcome
```

## Use as a Codex skill

Clone or copy this repository into your local Codex skills directory, then call it directly.

```text
Use $mr-study-copilot 我只有 OpenGWAS 的 exposure/outcome ID，先帮我做预处理、项目脚手架和 manifest。
```

```text
Use $mr-study-copilot I already have local CSV summary statistics. Route this into a full MR-ready workflow and draft the STROBE-MR methods pack.
```

```text
Use $mr-study-copilot 这两个 GWAS 都来自 UK Biobank，先别跑，先做 overlap-aware 的设计检查。
```

```text
Use $mr-study-copilot I only need Methods, STROBE-MR checklist text, and figure caption prompts for an MR study I already ran.
```

## Suggested prompts

### Execution-first

```text
Use $mr-study-copilot Route a local VCF exposure and a local CSV outcome into a reproducible MR project.
```

### Report-only

```text
Use $mr-study-copilot 帮我基于已有 MR 结果生成 Methods skeleton、STROBE-MR draft 和结果摘要框架。
```

### Light discovery

```text
Use $mr-study-copilot 我只有疾病名“胃癌”，先给我几个适合做 MR 的 exposure / outcome 方向，再建议下一步执行路线。
```

## Privacy and compliance notes

- Do not place JWT, tokens, or credentials in prompts, manifests, or reports.
- Do not put raw clinical identifiers or patient-level data into this workflow.
- Do not describe MR as deterministic proof of causality.
- Do not hide overlap, ancestry, or outcome-scale limitations if they matter for interpretation.

## Reproducibility notes

- Keep project outputs outside the reusable skill folder.
- Save runnable project-local scripts before execution.
- Record the chosen route and analysis regime in the dataset manifest.
- Match methods text to the route actually used, not the route you originally intended.

## Project maintenance

- [CHANGELOG.md](./CHANGELOG.md)
- [references/release-process.md](./references/release-process.md)
- [.github/release-template.md](./.github/release-template.md)

## Related concepts

`Mendelian randomization` · `OpenGWAS` · `TwoSampleMR` · `MRlap` · `cis-MR` · `MVMR` · `causal inference` · `medical research workflow` · `Codex skill`
