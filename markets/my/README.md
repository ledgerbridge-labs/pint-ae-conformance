# PINT MY (Malaysia) conformance corpus: v0.2

Invalid Malaysian Peppol PINT MY e-invoices and credit notes, each failing exactly one official rule, with a manifest (`fixtures/manifest.tsv`: fixture, expected rule, base, mutation).

- 143 fixtures covering 78 rule IDs (the official bundle contains about 198 distinct rule IDs); per-rule pages: [docs/INDEX.md](docs/INDEX.md).
- Verified at build time with the official PINT MY Schematron (Saxon-HE); every fixture fails exactly its listed rule and no other.
- Valid bases come from our own generator (fictional data), adapted for Malaysia (`prototype/market.py`), including variants with the other Malaysian tax categories.
- Rebuild: `VARIANTS="SA=SE SA=HVG SA=LVG SA=TTX" MARKET=my negatives/build.sh out/` (downloads the official rules at run time; not redistributed).

Early release, partial coverage. Unofficial; not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice. Apache-2.0.
