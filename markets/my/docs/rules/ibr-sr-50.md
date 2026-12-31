# PINT MY (Malaysia) rule `ibr-sr-50`: invalid test invoice

Peppol PINT MY (Malaysia e-invoicing, MyInvois / Peppol) Schematron rule **`ibr-sr-50`**. The fixtures below fail **only** this rule when validated against the official PINT MY rules, so you can check that your ERP, plugin or validator reports `ibr-sr-50` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__71_Description_dup.xml`](../../fixtures/inv/sample-card-2lines__71_Description_dup.xml) | `sample-card-2lines` | `Description_dup` |
| [`cn/sample-credit-groups__122_Description_dup.xml`](../../fixtures/cn/sample-credit-groups__122_Description_dup.xml) | `sample-credit-groups` | `Description_dup` |

Each file differs from its valid base by one change. Rule text is in the official PINT MY documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any service provider; not tax or legal advice.
