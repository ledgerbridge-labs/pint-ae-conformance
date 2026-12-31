# PINT JP (Japan, JP PINT / Peppol): conformance corpus v0.1

Invalid Japan e-invoices, each failing exactly one official rule, with a manifest (`fixtures/manifest.tsv`: fixture, expected rule, base, mutation).

- 74 fixtures covering 74 rule IDs (the official bundle contains about 213 distinct rule IDs); per-rule pages: [docs/INDEX.md](docs/INDEX.md).
- Verified at build time with the official rules (Saxon-HE); every fixture fails exactly its listed rule and no other.
- Valid bases come from our own generator (fictional data), adapted for Japan (`prototype/market.py`).
- Rebuild: `MARKET=jp negatives/build.sh out/` (downloads the official rules at run time; they are not redistributed here).

The official Japan bundle ships invoice rules only (no separate credit-note rule set), so this corpus contains invoices only.

Early release, partial coverage. Unofficial; not certified or endorsed by Peppol, Digital Agency of Japan or any provider; not tax or legal advice. Apache-2.0.
