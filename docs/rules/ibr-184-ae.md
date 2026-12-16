# PINT AE rule `ibr-184-ae`: invalid test invoice

Peppol PINT AE (UAE e-invoicing, Billing 1.0.4) Schematron rule **`ibr-184-ae`**. The fixtures below are UAE e-invoices / credit notes that fail **only** this rule when validated against the official PINT AE rules, so you can check that your ERP, plugin or validator reports `ibr-184-ae` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__73_ItemClassificationCode_del.xml`](../../fixtures/negative/inv/sample-card-2lines__73_ItemClassificationCode_del.xml) | `sample-card-2lines` | `ItemClassificationCode_del` |
| [`cn/sample-credit-groups__124_ItemClassificationCode_del.xml`](../../fixtures/negative/cn/sample-credit-groups__124_ItemClassificationCode_del.xml) | `sample-credit-groups` | `ItemClassificationCode_del` |

Each file differs from its valid base by one change (the last column). The rule text itself is in the official PINT AE documentation, which is not redistributed here.

Verify yourself: `negatives/build.sh out/` (see the main [README](../../README.md)). Unofficial test material, not certified or endorsed by Peppol or the UAE Ministry of Finance; not tax or legal advice.
