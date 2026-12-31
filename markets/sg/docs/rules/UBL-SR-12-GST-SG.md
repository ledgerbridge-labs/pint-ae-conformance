# PINT SG rule `UBL-SR-12-GST-SG`: invalid test invoice

Peppol PINT SG (Singapore, InvoiceNow / Peppol) Schematron rule **`UBL-SR-12-GST-SG`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `UBL-SR-12-GST-SG` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__20_AccountingSupplierParty_dup.xml`](../../fixtures/inv/sample-card-2lines__20_AccountingSupplierParty_dup.xml) | `sample-card-2lines` | `AccountingSupplierParty_dup` |
| [`cn/sample-credit-groups__40_AccountingSupplierParty_dup.xml`](../../fixtures/cn/sample-credit-groups__40_AccountingSupplierParty_dup.xml) | `sample-credit-groups` | `AccountingSupplierParty_dup` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, IMDA or any provider; not tax or legal advice.
