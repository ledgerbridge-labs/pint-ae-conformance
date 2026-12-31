# PINT SG rule `BR-53-GST-SG`: invalid test invoice

Peppol PINT SG (Singapore, InvoiceNow / Peppol) Schematron rule **`BR-53-GST-SG`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `BR-53-GST-SG` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__12_AdditionalDocumentReference_del.xml`](../../fixtures/inv/sample-card-2lines__12_AdditionalDocumentReference_del.xml) | `sample-card-2lines` | `AdditionalDocumentReference_del` |
| [`cn/sample-credit-groups__30_AdditionalDocumentReference_del.xml`](../../fixtures/cn/sample-credit-groups__30_AdditionalDocumentReference_del.xml) | `sample-credit-groups` | `AdditionalDocumentReference_del` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, IMDA or any provider; not tax or legal advice.
