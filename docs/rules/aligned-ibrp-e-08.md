# PINT AE rule `aligned-ibrp-e-08`: invalid test invoice

Peppol PINT AE (UAE e-invoicing, Billing 1.0.4) Schematron rule **`aligned-ibrp-e-08`**. The fixtures below are UAE e-invoices / credit notes that fail **only** this rule when validated against the official PINT AE rules, so you can check that your ERP, plugin or validator reports `aligned-ibrp-e-08` for the right reason.

1 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-exempt__50_TaxableAmount_swap_0.xml`](../../fixtures/negative/inv/sample-exempt__50_TaxableAmount_swap_0.xml) | `sample-exempt` | `TaxableAmount_swap_0` |

Each file differs from its valid base by one change (the last column). The rule text itself is in the official PINT AE documentation, which is not redistributed here.

Verify yourself: `negatives/build.sh out/` (see the main [README](../../README.md)). Unofficial test material, not certified or endorsed by Peppol or the UAE Ministry of Finance; not tax or legal advice.
