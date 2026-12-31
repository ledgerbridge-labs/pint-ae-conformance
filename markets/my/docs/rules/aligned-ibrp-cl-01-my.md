# PINT MY (Malaysia) rule `aligned-ibrp-cl-01-my`: invalid test invoice

Peppol PINT MY (Malaysia e-invoicing, MyInvois / Peppol) Schematron rule **`aligned-ibrp-cl-01-my`**. The fixtures below fail **only** this rule when validated against the official PINT MY rules, so you can check that your ERP, plugin or validator reports `aligned-ibrp-cl-01-my` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__57_ID_bad.xml`](../../fixtures/inv/sample-card-2lines__57_ID_bad.xml) | `sample-card-2lines` | `ID_bad` |
| [`cn/sample-credit-groups__106_ID_bad.xml`](../../fixtures/cn/sample-credit-groups__106_ID_bad.xml) | `sample-credit-groups` | `ID_bad` |

Each file differs from its valid base by one change. Rule text is in the official PINT MY documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any service provider; not tax or legal advice.
