#!/usr/bin/env python3
"""Run YOUR validator over the fixtures and see which expected rules it reports.

  python3 tools/conformance_check.py --manifest markets/my/fixtures/manifest.tsv \
      --cmd 'my-validator {file}' [--limit 20]

For every fixture in the manifest the command is run ({file} is replaced by the fixture path; stdout and
stderr are searched). A fixture PASSES if the command's output mentions the expected rule ID. The output
also lists any other rule IDs from the manifest that appeared (extra reports are not failures, but may
show your validator is stricter or reports differently). Writes conformance_report.tsv and prints a
summary. No network access; nothing is uploaded.
"""
import argparse, csv, os, re, shlex, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("--manifest", required=True)
ap.add_argument("--cmd", required=True, help="validator command containing {file}")
ap.add_argument("--limit", type=int, default=0)
ap.add_argument("--timeout", type=int, default=60)
a = ap.parse_args()
root = os.path.dirname(os.path.abspath(a.manifest))
rows = list(csv.DictReader(open(a.manifest, encoding="utf-8"), delimiter="\t"))
if a.limit: rows = rows[: a.limit]
known = {r["expected_rule"] for r in rows}
res, passed = [], 0
for r in rows:
    f = os.path.join(root, r["fixture"])
    try:
        p = subprocess.run(shlex.split(a.cmd.replace("{file}", shlex.quote(f))), capture_output=True, text=True, timeout=a.timeout)
        out = p.stdout + "\n" + p.stderr
    except Exception as e:
        out = f"ERROR {e}"
    low = out.lower()
    hit = r["expected_rule"].lower() in low
    extra = sorted(k for k in known if k != r["expected_rule"] and re.search(r"(?<![\w-])" + re.escape(k.lower()) + r"(?![\w-])", low))
    passed += hit
    res.append((r["fixture"], r["expected_rule"], "PASS" if hit else "MISS", ",".join(extra)))
with open("conformance_report.tsv", "w", encoding="utf-8") as fh:
    fh.write("fixture\texpected_rule\tresult\textra_rules_reported\n")
    for x in res: fh.write("\t".join(x) + "\n")
print(f"{passed}/{len(res)} fixtures: your validator reported the expected rule ID")
for x in res:
    if x[2] == "MISS": print("MISS", x[0], x[1])
print("details: conformance_report.tsv")
sys.exit(0 if passed == len(res) else 1)
