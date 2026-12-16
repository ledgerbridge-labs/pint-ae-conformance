# PINT AE rule `ibr-sr-19`: invalid test invoice

Peppol PINT AE (UAE e-invoicing, Billing 1.0.4) Schematron rule **`ibr-sr-19`**. The fixtures below are UAE e-invoices / credit notes that fail **only** this rule when validated against the official PINT AE rules, so you can check that your ERP, plugin or validator reports `ibr-sr-19` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-groups__59_PartyName_dup.xml`](../../fixtures/negative/inv/sample-groups__59_PartyName_dup.xml) | `sample-groups` | `PartyName_dup` |
| [`cn/sample-credit-groups__64_PartyName_dup.xml`](../../fixtures/negative/cn/sample-credit-groups__64_PartyName_dup.xml) | `sample-credit-groups` | `PartyName_dup` |

Each file differs from its valid base by one change (the last column). The rule text itself is in the official PINT AE documentation, which is not redistributed here.

Verify yourself: `negatives/build.sh out/` (see the main [README](../../README.md)). Unofficial test material, not certified or endorsed by Peppol or the UAE Ministry of Finance; not tax or legal advice.
