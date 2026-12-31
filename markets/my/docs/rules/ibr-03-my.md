# PINT MY (Malaysia) rule `ibr-03-my`: invalid test invoice

Peppol PINT MY (Malaysia e-invoicing, MyInvois / Peppol) Schematron rule **`ibr-03-my`**. The fixtures below fail **only** this rule when validated against the official PINT MY rules, so you can check that your ERP, plugin or validator reports `ibr-03-my` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__43_CompanyID_del.xml`](../../fixtures/inv/sample-card-2lines__43_CompanyID_del.xml) | `sample-card-2lines` | `CompanyID_del` |
| [`cn/sample-credit-groups__64_CompanyID_del.xml`](../../fixtures/cn/sample-credit-groups__64_CompanyID_del.xml) | `sample-credit-groups` | `CompanyID_del` |

Each file differs from its valid base by one change. Rule text is in the official PINT MY documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any service provider; not tax or legal advice.
