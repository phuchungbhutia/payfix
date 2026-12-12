import pathlib, re, sys, subprocess, shutil, tempfile
root = pathlib.Path(__file__).resolve().parent.parent
errors = []
for must in ["index.html", "LICENSE", "CONTRIBUTING.md", "README.md", "troubleshoot.md",
             "deploy.sh", "scripts/check_contract.py", ".github/workflows/lint.yml"]:
    if not (root / must).exists():
        errors.append(f"missing {must}")
if (root / "CONTIBUTING.md").exists():
    errors.append("misspelled CONTIBUTING.md still present (rename to CONTRIBUTING.md)")
html = (root / "index.html").read_text(encoding="utf-8", errors="ignore") if (root / "index.html").exists() else ""
for token in ['id="existingLevel"', 'id="existingBasicPay"', 'id="promotedLevel"', 'id="lastEventDate"',
              'id="errorMessage"', 'id="calculatedPay"', 'id="nextIncrementDate"', 'fixationOption',
              "function populateLevels", "function populateExistingBasicPay", "function findNextHigherCell",
              "function getNextIncrementPay", "function calculateNextIncrementDate", "function calculatePay",
              "const payMatrix"]:
    if token not in html:
        errors.append(f"index.html missing {token}")
# payMatrix: levels 1..23, each a non-decreasing list of positive ints
m = re.search(r"const payMatrix = \{(.*?)\n        \};", html, re.S)
levels = {}
if not m:
    errors.append("payMatrix object not found")
else:
    for km in re.finditer(r'"(\d+)": \[([0-9,\s]+)\]', m.group(1)):
        vals = [int(x) for x in km.group(2).replace("\n", " ").split(",") if x.strip()]
        levels[int(km.group(1))] = vals
if sorted(levels) != list(range(1, 24)):
    errors.append(f"payMatrix levels should be 1..23, got {sorted(levels)}")
for lv, vals in levels.items():
    if len(vals) < 19 or any(v <= 0 for v in vals) or any(vals[i] > vals[i + 1] for i in range(len(vals) - 1)):
        errors.append(f"level {lv} pay row invalid (len={len(vals)})")
lic = (root / "LICENSE").read_text(encoding="utf-8", errors="ignore") if (root / "LICENSE").exists() else ""
if "Copyright (c) 2026 phuchungbhutia" not in lic or "\nPermission is hereby granted" not in lic:
    errors.append("LICENSE malformed (collapsed newlines / missing copyright)")
sh = (root / "deploy.sh").read_bytes() if (root / "deploy.sh").exists() else b""
if b"\r\n" in sh:
    errors.append("deploy.sh has CRLF line endings (run on POSIX shells fails)")
if shutil.which("node") and html:
    sm = re.search(r"<script>\n(.*?)</script>", html, re.S)
    if sm:
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write(sm.group(1)); tmp = tf.name
        r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
        if r.returncode != 0:
            errors.append(f"inline script syntax error: {r.stderr.strip()[:200]}")
if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print(f"OK: payfix contract check passed (23 levels, level 1 starts at {levels.get(1, [0])[0]})")
