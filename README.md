# pint-ae-conformance (v0.1, early)

Free, open test material for **UAE PINT AE** e-invoices (Peppol PINT AE Billing 1.0.4 (2026-06-02)).

Most free tools in this space *validate* an invoice or *generate* one. This project
gives you the opposite side: **invalid invoices that each break exactly one official
rule**, plus a manifest that says which rule each file must trigger, so you can test
that your ERP, plugin or validator rejects the right things for the right reason.

## What is in it
| | |
|---|---|
| `fixtures/negative/` | 170 invalid invoices / credit notes. Each fails exactly one official Schematron rule. |
| `fixtures/positive/` | 8 valid base documents they were derived from. |
| `fixtures/manifest.tsv` | `fixture`, `expected_rule`, `base`, `mutation` for every negative fixture. |
| `prototype/` | `csv2pint.py` (CSV → PINT AE XML generator, our own), sample CSVs, `validate.sh`. |
| `negatives/` | `build.sh` (regenerates and re-verifies everything), `mutate.py`, `coverage.sh`. |

## Coverage — stated plainly
**98 of 302 official rules** (170 in the UBL rule set + 132 in the AE-aligned rule set)
have a verified isolated fixture. The other 204 do not yet. This is a v0.1; coverage is
the headline number and it will move. Valid bases cover standard-rated, zero-rated, exempt and
out-of-scope invoices, credit notes, and common optional groups (allowance/charge,
prepayment, period, references, delivery).

Test your own validator in one command: [docs/HOW-TO-TEST-YOUR-VALIDATOR.md](docs/HOW-TO-TEST-YOUR-VALIDATOR.md) (`tools/conformance_check.py`).

Per-rule pages (rule ID → failing fixtures): [docs/INDEX.md](docs/INDEX.md).

Other markets: [Malaysia](markets/my/README.md) (143 fixtures, 78 rules), [Japan](markets/jp/README.md) (74, 74), [Singapore](markets/sg/README.md) (147, 78).

## How it was verified
Every fixture was run through the **official** PINT AE Schematron (compiled XSLT from the
Peppol documentation site) with Saxon-HE, and must fail exactly its expected rule and no
other. Re-run it yourself:

```bash
negatives/build.sh out/      # takes ~10 min; needs java, curl, unzip, python3; downloads Saxon-HE and the
                             # official rule bundle at run time; checks Saxon's checksums
```

The official rule files are **not** redistributed here; the scripts download them from
docs.peppol.eu each time.

## Use it
Feed each `fixtures/negative/*.xml` to your system. It should reject it and report the rule in
`fixtures/manifest.tsv`. Feed `fixtures/positive/*.xml`; it should accept them. Your system's
rule IDs may differ; the manifest names the official PINT AE rule.

## Limits (read these)
- **Passing these tests does not mean an accredited provider or the UAE platform will accept
  your invoices.** Coverage is partial, and conformance to the Schematron is only one layer.
- Not tax or legal advice. Not an Accredited Service Provider; transmits nothing.
- Not affiliated with, endorsed by, or approved by OpenPeppol, the UAE Ministry of Finance or
  the Federal Tax Authority. "Peppol" and "PINT" belong to their owners.
- Pinned to PINT AE Billing 1.0.4 (2026-06-02). Rules change between releases; check before relying on it.
- All names, tax numbers and account numbers in fixtures are fictional.

## Contributing
Issues and pull requests welcome, especially: rules we do not cover (see the list below), other
document families (exports, reverse charge, free-zone, self-billing), and bugs. If a fixture
fails a different rule than the manifest says, that is a bug; please open an issue.

## Licence
Apache-2.0 (see `LICENSE`).

## Rules without a fixture yet
aligned-ibrp-045, aligned-ibrp-046, aligned-ibrp-047, aligned-ibrp-048, aligned-ibrp-057, aligned-ibrp-058, aligned-ibrp-ae-01-ae, aligned-ibrp-ae-05-ae, aligned-ibrp-ae-06, aligned-ibrp-ae-07, aligned-ibrp-ae-08-ae, aligned-ibrp-ae-09-ae, aligned-ibrp-e-05, aligned-ibrp-e-06, aligned-ibrp-e-07, aligned-ibrp-o-05, aligned-ibrp-o-06, aligned-ibrp-o-07, aligned-ibrp-o-11-ae, aligned-ibrp-s-05, aligned-ibrp-s-06, aligned-ibrp-s-07, aligned-ibrp-s-10, aligned-ibrp-z-06, aligned-ibrp-z-07, ibr-001, ibr-002-ae, ibr-005, ibr-005-ae, ibr-006-ae, ibr-007-ae, ibr-010-ae, ibr-011-ae, ibr-012, ibr-012-ae, ibr-013, ibr-013-ae, ibr-014, ibr-015, ibr-016, ibr-018, ibr-019, ibr-020, ibr-022, ibr-023, ibr-024, ibr-026, ibr-027, ibr-028, ibr-030, ibr-031, ibr-033, ibr-036, ibr-038, ibr-041, ibr-042, ibr-043, ibr-044, ibr-053, ibr-054, ibr-055, ibr-056, ibr-064, ibr-065, ibr-067, ibr-068, ibr-069, ibr-070, ibr-071, ibr-072, ibr-074, ibr-075, ibr-076, ibr-077, ibr-078, ibr-082, ibr-084, ibr-085, ibr-086, ibr-087, ibr-089, ibr-090, ibr-091, ibr-092, ibr-093, ibr-095, ibr-096, ibr-098, ibr-099, ibr-101, ibr-102, ibr-102-ae, ibr-103-ae, ibr-104, ibr-105, ibr-105-ae, ibr-106, ibr-108, ibr-108-ae, ibr-109, ibr-110, ibr-111-ae, ibr-112, ibr-113, ibr-114, ibr-114-ae, ibr-115, ibr-115-ae, ibr-116, ibr-116-ae, ibr-119, ibr-119-ae, ibr-120, ibr-121, ibr-121-ae, ibr-122, ibr-122-ae, ibr-123, ibr-124, ibr-124-ae, ibr-125, ibr-127, ibr-128-ae, ibr-131-ae, ibr-135-ae, ibr-137-ae, ibr-138-ae, ibr-139-ae, ibr-140-ae, ibr-141-ae, ibr-142-ae, ibr-145-ae, ibr-146-ae, ibr-148-ae, ibr-149-ae, ibr-151-ae, ibr-152-ae, ibr-153-ae, ibr-157-ae, ibr-158-ae, ibr-159-ae, ibr-160-ae, ibr-162-ae, ibr-163-ae, ibr-166-ae, ibr-168-ae, ibr-169-ae, ibr-174-ae, ibr-175-ae, ibr-176-ae, ibr-177-ae, ibr-178-ae, ibr-179-ae, ibr-181-ae, ibr-183-ae, ibr-186-ae, ibr-187-ae, ibr-188-ae, ibr-189-ae, ibr-190-ae, ibr-196-ae, ibr-cl-04, ibr-cl-05, ibr-cl-07, ibr-cl-10, ibr-cl-11, ibr-cl-13, ibr-cl-15, ibr-cl-21, ibr-cl-23, ibr-cl-24, ibr-cl-26, ibr-co-10, ibr-co-11, ibr-co-12, ibr-co-13, ibr-co-19, ibr-co-20, ibr-co-26, ibr-sr-05, ibr-sr-07, ibr-sr-16, ibr-sr-22, ibr-sr-23, ibr-sr-27, ibr-sr-28, ibr-sr-32, ibr-sr-33, ibr-sr-34, ibr-sr-38, ibr-sr-42, ibr-sr-46, ibr-sr-49, ibr-sr-52, ibr-sr-53, ibr-sr-54, ibr-sr-55, ibr-sr-56, ibr-sr-58, ibr-sr-59, ibr-sr-60, ibr-sr-61, ibr-sr-62, ibr-sr-63
