# PINT MY (Malaysia) conformance corpus: v0.1

Invalid Malaysian Peppol PINT MY e-invoices and credit notes, each failing exactly one official rule, with a manifest (`fixtures/manifest.tsv`: fixture, expected rule, base, mutation).

- 134 fixtures covering 72 rule IDs (the official bundle contains about 198 distinct rule IDs); per-rule pages: [docs/INDEX.md](docs/INDEX.md).
- Verified at build time with the official PINT MY Schematron (Saxon-HE); every fixture fails exactly its listed rule and no other.
- Valid bases come from our own generator (fictional data), adapted for Malaysia (`prototype/market.py`).
- Rebuild: `MARKET=my negatives/build.sh out/` (downloads the official rules at run time; they are not redistributed here).

Early release, partial coverage. Unofficial; not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice. Apache-2.0.
