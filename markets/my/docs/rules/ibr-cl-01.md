# PINT MY rule `ibr-cl-01`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-cl-01`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-cl-01` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-SA_HVG__8_InvoiceTypeCode_bad.xml`](../../fixtures/inv/sample-SA_HVG__8_InvoiceTypeCode_bad.xml) | `sample-SA_HVG` | `InvoiceTypeCode_bad` |
| [`cn/sample-credit-SA_HVG__7_CreditNoteTypeCode_bad.xml`](../../fixtures/cn/sample-credit-SA_HVG__7_CreditNoteTypeCode_bad.xml) | `sample-credit-SA_HVG` | `CreditNoteTypeCode_bad` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
