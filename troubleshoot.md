# Troubleshooting — Sikkim Pay Fixation Calculator

Every problem hit while building/running Sikkim Pay Fixation Calculator, with cause and the fix that shipped. Read this before debugging — most traps are environment-specific and repeat.

---

## 1. Setup & environment

### 1.1 Page styling degrades offline / Tailwind Play CDN is deprecated upstream
- **Problem:** Without network the layout loses Tailwind utility styling (core layout CSS is inline, logic is unaffected); the Play CDN (`cdn.tailwindcss.com`) is a deprecated development build.
- **Cause:** `index.html` loads Tailwind + Inter from CDNs; there is no local CSS build.
- **Fix:** Calculator logic (inline script) works offline; for production hardening, replace the Play CDN with a pinned Tailwind build or local stylesheet in a future change. Left as-is in this audit pass.

## 2. Dependencies

### 2.1 LICENSE was a single collapsed line with no copyright holder/year
- **Problem:** The file read `MIT LicenseCopyright (c) ` followed immediately by the permission text merged into one line — newlines stripped and the holder line lost.
- **Cause:** License text was pasted/saved through a tool that stripped line breaks, truncating `Copyright (c) <year> <name>`.
- **Fix:** Restored the standard MIT text with `Copyright (c) 2026 phuchungbhutia`; contract check asserts the copyright line and proper line breaks.

### 2.2 `CONTIBUTING.md` (misspelled) was not recognised by GitHub
- **Problem:** The contributing guide existed but GitHub did not surface it (it only auto-links the exact `CONTRIBUTING.md` name).
- **Cause:** Filename typo (`CONTIBUTING`) since the first commit.
- **Fix:** Renamed to `CONTRIBUTING.md` via `git mv`; contract check fails if the misspelling reappears.

## 4. Runtime

### 4.1 `deploy.sh` had CRLF endings - `$'\r': command not found` on POSIX shells
- **Problem:** `bash deploy.sh` on Linux/WSL/Git-Bash could fail with carriage-return errors (the file had 59 CRLF line endings).
- **Cause:** Script saved/edited on Windows with CRLF; no `.gitattributes` protected it.
- **Fix:** Converted to LF and added `.gitattributes` (`*.sh text eol=lf`); CI runs `bash -n` and the contract check rejects CRLF in `deploy.sh`.

### 4.2 Levels 22-23 show the same pay repeated, and top-cell increments return the same pay
- **Problem:** Level 22/23 rows are constant (e.g. 120500 repeated) and `getNextIncrementPay` returns current pay at the last cell; `findNextHigherCell` caps at the highest cell.
- **Cause:** Those levels are single fixed-pay grades in the matrix (comments: 'Max 19 entries for this level'), and there is no cell above the top one.
- **Fix:** Expected behaviour, documented here: fixation at the top of a level simply stays at the top cell. If the official matrix changes, update the row in `payMatrix` only.

## 7. Publishing & repo

### 7.1 Old README had placeholder/broken links
- **Problem:** Clone URL was `your-username/sikkim-payfix-calculator.git`, every TOC link pointed at `"null"`, and the License link went to a Google search URL.
- **Cause:** README was generated from a generic template and never filled in with this repo's real name/URL.
- **Fix:** README rewritten from the actual tree (live Pages URL verified `built`); License links to the local `LICENSE`.

---
*Last updated 2026-12-12 alongside the githubfixer audit pass. Add an entry whenever a problem costs more than 15 minutes to diagnose.*
