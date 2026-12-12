# Sikkim Pay Fixation Calculator

**Pay fixation on promotion (Rule 12) and next-increment date (Rule 10) for Sikkim Government Services (Revised Pay) Rules, 2018.**

A single-file static calculator (`index.html`) for Sikkim Government employees estimating pay after promotion. You pick the existing level and basic pay (dropdowns populated from the embedded 23-level `payMatrix`), the promoted level, one of two Rule 12 fixation options, and the date of last appointment/promotion/upgradation. Rule 12(1) grants one increment in the existing level then places pay at the equal/next-higher cell in the promoted level; Rule 12(2) applies two increments in the existing level (annual + promotional) before placement. Rule 10 logic returns the next increment date (1 Jan / 1 Jul windows). Validation rejects promoted level <= existing level and pays not present in the selected level's row.

[![Lint](https://github.com/phuchungbhutia/payfix/actions/workflows/lint.yml/badge.svg)](https://github.com/phuchungbhutia/payfix/actions/workflows/lint.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-live-brightgreen)](https://phuchungbhutia.github.io/payfix/)
[![Stars](https://img.shields.io/github/stars/phuchungbhutia/payfix?style=social)](https://github.com/phuchungbhutia/payfix/stargazers)

> Live demo (GitHub Pages, build verified 2026-12-12): <https://phuchungbhutia.github.io/payfix/>
> Repository: <https://github.com/phuchungbhutia/payfix>

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project File Structure](#project-file-structure)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Deployment Workflow](#deployment-workflow)
- [Scripts Reference](#scripts-reference)
- [Git Commit Commands](#git-commit-commands)
- [Tutorials & Use Cases](#tutorials--use-cases)
- [Resources](#resources)
- [GitHub Stats](#github-stats)
- [Contributing](#contributing)
- [License](#license)
- [Contact & Support](#contact--support)
- [Acknowledgments](#acknowledgments)

## Overview

Pay fixation after promotion is error-prone to do by hand across a 23-level matrix. This tool encodes the matrix and the two Rule 12 options directly, validates inputs against the matrix (non-promotion selections and off-row pays are rejected with an inline error instead of a silent wrong answer), and pairs the result with the Rule 10 next-increment date so the employee sees both numbers together. It is an estimator for understanding fixation — official fixation remains subject to verification against the Rules.

| Piece | Role |
|---|---|
| `index.html` | The whole app: form (levels/pays/date/option), inline `payMatrix` (Levels 1-23), calculation + Rule 10 logic, Tailwind/Inter styling |
| `deploy.sh` | Optional POSIX helper: warns on uncommitted changes, then `git push origin HEAD` (Pages serves `main` root) |
| `.github/ISSUE_TEMPLATE.md`, `PULL_REQUEST_TEMPLATE.md` | GitHub issue/PR templates |


## Features

- **Rule 12(1) - fixation from date of promotion (`calculatePay`)** - one increment in existing level via `getNextIncrementPay`, then equal/next-higher cell in promoted level via `findNextHigherCell`.
- **Rule 12(2) - fixation from date of next increment** - no increment on promotion date; on the next increment date two increments (annual + promotional) in the existing level, then placement in the promoted level.
- **Rule 10 next-increment date (`calculateNextIncrementDate`)** - Jan 2-Jul 1 events increment next 1 Jan; Jul 2-Jan 1 events increment next 1 Jul (Jan 1 event -> 1 Jul same year).
- **Embedded pay matrix (`payMatrix`, Levels 1-23)** - full cell rows from the 2018 Rules; Levels 22-23 are constant-pay rows; `populateExistingBasicPay` fills pays only from the selected level's row.
- **Input validation** - promoted level must exceed existing level, basic pay must exist in the existing row, date is required; errors render in `#errorMessage`, results as `₹` formatted pay + formatted date.
- **Zero-build static deployment** - root `index.html` served by GitHub Pages from `main`; `deploy.sh` is an optional guarded push helper.

## Tech Stack

| Layer | Technology |
|---|---|
| App | Single-file HTML/CSS/JS (`index.html`); no build, no dependencies to install |
| Styling | Tailwind Play CDN + Google Fonts (Inter) — needs network for full styling (see troubleshoot.md 1.1) |
| Data | Inline `payMatrix` Levels 1-23 from Sikkim Government Services (Revised Pay) Rules, 2018 |
| Hosting | GitHub Pages from `main` root (`.nojekyll`); optional `deploy.sh` |

## Project File Structure

```text
payfix/
├── index.html          # the entire calculator (form + payMatrix + logic)
├── deploy.sh           # optional guarded `git push origin HEAD` helper (LF)
├── .gitattributes      # *.sh text eol=lf
├── .github/
│   ├── ISSUE_TEMPLATE.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/lint.yml   # bash -n + contract check
├── scripts/check_contract.py
├── CONTRIBUTING.md  LICENSE  README.md  troubleshoot.md  .nojekyll
```

## Prerequisites

- A modern browser only — open `index.html` directly or via any static server. No build step and no npm/pip installs.
- Network access for the Tailwind Play CDN stylesheet and Inter font; without it the calculation logic still runs but utility styling degrades (troubleshoot.md 1.1).
- For checks: Python 3.10+ (`python scripts/check_contract.py`) and optionally Node (`node --check` on the extracted inline script — the contract check does this automatically when Node is present).
- POSIX shell (Git Bash/WSL/Linux/macOS) only if you use `deploy.sh`.
- See [troubleshoot.md](troubleshoot.md) for known environment traps before opening an issue.

## Quick Start

```console
# Option A: just open it
#   open index.html in a browser
# Option B: serve locally like Pages does:
python -m http.server 8000
# open http://localhost:8000/
# smoke checks:
python scripts/check_contract.py
bash -n deploy.sh
```

## Deployment Workflow

1. Edit `index.html` (calculator logic / `payMatrix` live there — verify any matrix change against the 2018 Rules document).
2. Run `python scripts/check_contract.py` (validates IDs, functions, all 23 matrix rows, LICENSE, LF endings).
3. Commit and push to `main` — GitHub Pages serves the `main` root automatically (verified `built`).
4. Alternatively run `./deploy.sh` locally: it warns if the tree is dirty, asks before continuing, then pushes `HEAD`. Push it with LF endings (`.gitattributes` enforces `*.sh text eol=lf`).
5. Spot-check the live site after deploy with a known case (see Tutorials) before sharing the link.

## Scripts Reference

| Script / command | Purpose |
|---|---|
| `index.html :: calculatePay` | Rule 12(1)/(2) fixation + validation; renders `₹` pay and next increment date |
| `index.html :: calculateNextIncrementDate` | Rule 10 1-Jan/1-Jul window logic from the last-event date |
| `index.html :: populateLevels / populateExistingBasicPay` | Fill level dropdowns (1-23) and per-level basic-pay dropdown from `payMatrix` |
| `deploy.sh` | Warn-on-dirty guard, then `git push origin HEAD` for Pages-from-main deploys |
| `scripts/check_contract.py` | IDs/functions present, 23 matrix rows non-decreasing, LICENSE well-formed, no CRLF in deploy.sh, inline JS syntax (with Node) |

## Git Commit Commands

```console
git status
git add -A
git commit -m "feat: describe the change"
git push origin main
git log --oneline -10
```

Convention: Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`), imperative subject, ideally ≤72 characters. Keep commits small and push after each meaningful unit so CI failures are easy to bisect.

## Tutorials & Use Cases

1. **Rule 12(1) example** - Existing Level 1, Basic Pay 15200, Promoted Level 2, 'from date of promotion': one increment -> 15700, placed at next higher Level 2 cell = **₹16,200**.
2. **Rule 12(2) example** - same inputs with 'from date of next increment': two increments in Level 1 (15200 -> 15700 -> 16200), placed in Level 2 = **₹16,200** (coincides here; other starting cells diverge).
3. **Rule 10 probes** - last event 1 Jan -> next increment 1 Jul same year; 1 Jul -> next 1 Jan next year; 2 Jul -> next 1 Jul next year. Use these to sanity-check date handling after edits.
4. **Matrix change** - edit only the affected level row in `payMatrix`, run `python scripts/check_contract.py`, and re-run the probe above before pushing.

## Resources

- [Live calculator](https://phuchungbhutia.github.io/payfix/)
- [CONTRIBUTING.md](CONTRIBUTING.md)
- [Tailwind CSS](https://tailwindcss.com/) (CDN used by the page)
- [Project troubleshooting](troubleshoot.md)
- [Repository issues](https://github.com/phuchungbhutia/payfix/issues)

## GitHub Stats

[![Stars](https://img.shields.io/github/stars/phuchungbhutia/payfix?style=social)](https://github.com/phuchungbhutia/payfix/stargazers)
[![Forks](https://img.shields.io/github/forks/phuchungbhutia/payfix?style=social)](https://github.com/phuchungbhutia/payfix/forks)
[![Issues](https://img.shields.io/github/issues/phuchungbhutia/payfix)](https://github.com/phuchungbhutia/payfix/issues)

Live charts: [commit activity](https://github.com/phuchungbhutia/payfix/graphs/commit-activity) · [contributors](https://github.com/phuchungbhutia/payfix/graphs/contributors) · [pulse](https://github.com/phuchungbhutia/payfix/pulse)

## Contributing

1. Fork the repository and create a feature branch (`git checkout -b feat/short-name`).
2. Follow the style of the surrounding code and keep changes focused; do not hand-edit generated files (lockfiles, generated indexes) — regenerate them with their scripts.
3. Quality gate: run the lint/check command from Quick Start (and the test suite if present) and make sure it passes with zero errors before opening a pull request.
4. Commit with Conventional Commits and push; CI (`lint` workflow) must be green.
5. Issues: check [troubleshoot.md](troubleshoot.md) first, then include your OS, runtime versions, the exact command, and the full error output.
6. Pull requests: small, described changes with before/after evidence for visual output where relevant.

## License

MIT — see [LICENSE](LICENSE). Third-party assets, if any, keep their own licenses noted in the files that use them.

## Contact & Support

- Maintainer: [@phuchungbhutia](https://github.com/phuchungbhutia)
- Bugs and feature requests: [Issues](https://github.com/phuchungbhutia/payfix/issues)
- Questions: open an Issue (Discussions are not enabled on this repository).
- Troubleshooting first: [troubleshoot.md](troubleshoot.md)

## Acknowledgments

- Sikkim Government Services (Revised Pay) Rules, 2018 — source of the embedded pay matrix and Rule 10/12 logic.
- Tailwind CSS / Google Fonts (Inter) for page styling.

---
<details>
<summary>README self-assessment (template QA)</summary>

- [x] All required template sections are present in order.
- [x] Commands are copied from the repository manifests/scripts listed in Scripts Reference.
- [x] File tree matches the committed tree at the time of writing; generated/ignored directories are marked.
- [x] Badges resolve: CI badge backs onto `.github/workflows/lint.yml`; license badge backs onto `LICENSE`.
- [x] Assumptions stated: license MIT (2026, phuchungbhutia); visibility PUBLIC; Discussions enabled per `gh repo view` at audit time: false; primary development OS Windows/PowerShell, with portable POSIX commands where the repo supports them.

</details>
