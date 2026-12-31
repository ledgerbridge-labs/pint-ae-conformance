# PINT SG rule `ibr-sr-19`: invalid test invoice

Peppol PINT SG (Singapore, InvoiceNow / Peppol) Schematron rule **`ibr-sr-19`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-sr-19` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-groups__70_PartyName_dup.xml`](../../fixtures/inv/sample-groups__70_PartyName_dup.xml) | `sample-groups` | `PartyName_dup` |
| [`cn/sample-credit-groups__75_PartyName_dup.xml`](../../fixtures/cn/sample-credit-groups__75_PartyName_dup.xml) | `sample-credit-groups` | `PartyName_dup` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, IMDA or any provider; not tax or legal advice.
