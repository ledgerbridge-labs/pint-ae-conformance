# PINT SG rule `ibr-cl-20`: invalid test invoice

Peppol PINT SG (Singapore, InvoiceNow / Peppol) Schematron rule **`ibr-cl-20`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-cl-20` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-groups__96_AllowanceChargeReasonCode_bad.xml`](../../fixtures/inv/sample-groups__96_AllowanceChargeReasonCode_bad.xml) | `sample-groups` | `AllowanceChargeReasonCode_bad` |
| [`cn/sample-credit-groups__101_AllowanceChargeReasonCode_bad.xml`](../../fixtures/cn/sample-credit-groups__101_AllowanceChargeReasonCode_bad.xml) | `sample-credit-groups` | `AllowanceChargeReasonCode_bad` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, IMDA or any provider; not tax or legal advice.
