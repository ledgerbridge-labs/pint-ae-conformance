# PINT MY (Malaysia) rule `ibr-cl-13`: invalid test invoice

Peppol PINT MY (Malaysia e-invoicing, MyInvois / Peppol) Schematron rule **`ibr-cl-13`**. The fixtures below fail **only** this rule when validated against the official PINT MY rules, so you can check that your ERP, plugin or validator reports `ibr-cl-13` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__101_ItemClassificationCode_aswap_listID_0.xml`](../../fixtures/inv/sample-card-2lines__101_ItemClassificationCode_aswap_listID_0.xml) | `sample-card-2lines` | `ItemClassificationCode_aswap_listID_0` |
| [`cn/sample-credit-groups__126_ItemClassificationCode_aswap_listID_0.xml`](../../fixtures/cn/sample-credit-groups__126_ItemClassificationCode_aswap_listID_0.xml) | `sample-credit-groups` | `ItemClassificationCode_aswap_listID_0` |

Each file differs from its valid base by one change. Rule text is in the official PINT MY documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any service provider; not tax or legal advice.
