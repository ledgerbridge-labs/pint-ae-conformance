# PINT MY (Malaysia) rule `ibr-cl-14`: invalid test invoice

Peppol PINT MY (Malaysia e-invoicing, MyInvois / Peppol) Schematron rule **`ibr-cl-14`**. The fixtures below fail **only** this rule when validated against the official PINT MY rules, so you can check that your ERP, plugin or validator reports `ibr-cl-14` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__20_IdentificationCode_bad.xml`](../../fixtures/inv/sample-card-2lines__20_IdentificationCode_bad.xml) | `sample-card-2lines` | `IdentificationCode_bad` |
| [`cn/sample-credit-groups__41_IdentificationCode_bad.xml`](../../fixtures/cn/sample-credit-groups__41_IdentificationCode_bad.xml) | `sample-credit-groups` | `IdentificationCode_bad` |

Each file differs from its valid base by one change. Rule text is in the official PINT MY documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any service provider; not tax or legal advice.
