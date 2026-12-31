# PINT MY (Malaysia) rule `ibr-sr-30`: invalid test invoice

Peppol PINT MY (Malaysia e-invoicing, MyInvois / Peppol) Schematron rule **`ibr-sr-30`**. The fixtures below fail **only** this rule when validated against the official PINT MY rules, so you can check that your ERP, plugin or validator reports `ibr-sr-30` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-groups__77_AllowanceChargeReason_dup.xml`](../../fixtures/inv/sample-groups__77_AllowanceChargeReason_dup.xml) | `sample-groups` | `AllowanceChargeReason_dup` |
| [`cn/sample-credit-groups__82_AllowanceChargeReason_dup.xml`](../../fixtures/cn/sample-credit-groups__82_AllowanceChargeReason_dup.xml) | `sample-credit-groups` | `AllowanceChargeReason_dup` |

Each file differs from its valid base by one change. Rule text is in the official PINT MY documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any service provider; not tax or legal advice.
