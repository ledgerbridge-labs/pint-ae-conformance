# PINT SG (Singapore, InvoiceNow / Peppol): conformance corpus v0.1

Invalid Singapore e-invoices, each failing exactly one official rule, with a manifest (`fixtures/manifest.tsv`: fixture, expected rule, base, mutation).

- 147 fixtures covering 78 rule IDs (the official bundle contains about 228 distinct rule IDs); per-rule pages: [docs/INDEX.md](docs/INDEX.md).
- Verified at build time with the official rules (Saxon-HE); every fixture fails exactly its listed rule and no other.
- Valid bases come from our own generator (fictional data), adapted for Singapore (`prototype/market.py`).
- Rebuild: `MARKET=sg negatives/build.sh out/` (downloads the official rules at run time; they are not redistributed here).

Early release, partial coverage. Unofficial; not certified or endorsed by Peppol, IMDA or any provider; not tax or legal advice. Apache-2.0.
