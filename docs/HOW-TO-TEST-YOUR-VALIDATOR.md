# How to test your e-invoice validator or ERP against PINT AE, MY, SG and JP rules

Use case: you build an ERP, plugin, middleware or validator that must reject invalid Peppol PINT
invoices (UAE PINT AE, Malaysia PINT MY, Singapore PINT SG, Japan JP PINT) and report the right rule.
This repo has invalid documents that each break exactly one official rule, plus a manifest that says
which rule each file must trigger.

## 1. Pick a market
`fixtures/` (UAE) or `markets/my`, `markets/sg`, `markets/jp`. Each has `fixtures/manifest.tsv`:
`fixture`, `expected_rule`, `base`, `mutation`.

## 2. Run your validator over every fixture
```bash
python3 tools/conformance_check.py \
  --manifest markets/my/fixtures/manifest.tsv \
  --cmd 'your-validator --input {file}'
```
`{file}` is replaced with each fixture path. A fixture passes when your validator's output mentions the
expected rule ID. You get a summary, the list of misses, and `conformance_report.tsv` (also lists other
manifest rule IDs your validator reported for the same file).

## 3. Read the result
- **MISS**: your validator accepted a document that the official rules reject, or reported it under a
  different ID. Open the matching page under `docs/` (or `markets/<cc>/docs/`) for the fixture and the
  one-line change that makes it invalid.
- **Extra rules reported**: some validators report overlapping rules; that is not a failure.
- If every file passes, you cover the listed rules, not all rules: see the coverage table in the README.

## Notes
Rule IDs follow the official Schematron (e.g. `aligned-ibrp-001-ae`, `ibr-04-my`, `BR-CL-17-GST-SG`).
Fixtures use fictional data. Unofficial test material, not certified by Peppol or any authority.
