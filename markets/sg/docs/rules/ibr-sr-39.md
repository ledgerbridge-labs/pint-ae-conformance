# PINT SG rule `ibr-sr-39`: invalid test invoice

Peppol PINT SG (Singapore, InvoiceNow / Peppol) Schematron rule **`ibr-sr-39`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-sr-39` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-groups__34_ID_dup.xml`](../../fixtures/inv/sample-groups__34_ID_dup.xml) | `sample-groups` | `ID_dup` |
| [`cn/sample-credit-groups__39_ID_dup.xml`](../../fixtures/cn/sample-credit-groups__39_ID_dup.xml) | `sample-credit-groups` | `ID_dup` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, IMDA or any provider; not tax or legal advice.
