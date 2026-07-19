# Release Process

Use this lightweight process when publishing a new version of `mr-study-copilot`.

## 1. Update project files

- update `README.md` if routes, guardrails, or outputs changed
- update `CHANGELOG.md`
- update any changed files under `references/`, `scripts/`, or `assets/`

## 2. Prepare release notes

Start from:

- `.github/release-template.md`

Keep the release notes short, concrete, and user-facing.

## 3. Structure to preserve

A good release note for this repo usually includes:

1. one-sentence summary
2. highlights
3. added
4. improved
5. fixed
6. who this helps
7. recommended next step

## 4. Good style for this repo

- emphasize execution-first value
- name route or reporting improvements clearly
- mention reproducibility or design-guard changes when relevant
- avoid writing as if MR proves causality automatically

## 5. Example command flow

```powershell
git add .
git commit -m "Describe the release work"
git push origin main
gh release create vX.Y.Z --title "vX.Y.Z - Short release title" --notes-file release-notes.md
```
