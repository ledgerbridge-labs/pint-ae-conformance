# PINT AE rule `ibr-055-ae`: invalid test invoice

Peppol PINT AE (UAE e-invoicing, Billing 1.0.4) Schematron rule **`ibr-055-ae`**. The fixtures below are UAE e-invoices / credit notes that fail **only** this rule when validated against the official PINT AE rules, so you can check that your ERP, plugin or validator reports `ibr-055-ae` for the right reason.

1 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`cn/sample-credit-groups__18_BillingReference_del.xml`](../../fixtures/negative/cn/sample-credit-groups__18_BillingReference_del.xml) | `sample-credit-groups` | `BillingReference_del` |

Each file differs from its valid base by one change (the last column). The rule text itself is in the official PINT AE documentation, which is not redistributed here.

Verify yourself: `negatives/build.sh out/` (see the main [README](../../README.md)). Unofficial test material, not certified or endorsed by Peppol or the UAE Ministry of Finance; not tax or legal advice.
