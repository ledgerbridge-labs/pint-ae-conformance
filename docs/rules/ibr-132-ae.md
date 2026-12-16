# PINT AE rule `ibr-132-ae`: invalid test invoice

Peppol PINT AE (UAE e-invoicing, Billing 1.0.4) Schematron rule **`ibr-132-ae`**. The fixtures below are UAE e-invoices / credit notes that fail **only** this rule when validated against the official PINT AE rules, so you can check that your ERP, plugin or validator reports `ibr-132-ae` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__20_CompanyID_bad.xml`](../../fixtures/negative/inv/sample-card-2lines__20_CompanyID_bad.xml) | `sample-card-2lines` | `CompanyID_bad` |
| [`cn/sample-credit-groups__41_CompanyID_bad.xml`](../../fixtures/negative/cn/sample-credit-groups__41_CompanyID_bad.xml) | `sample-credit-groups` | `CompanyID_bad` |

Each file differs from its valid base by one change (the last column). The rule text itself is in the official PINT AE documentation, which is not redistributed here.

Verify yourself: `negatives/build.sh out/` (see the main [README](../../README.md)). Unofficial test material, not certified or endorsed by Peppol or the UAE Ministry of Finance; not tax or legal advice.
