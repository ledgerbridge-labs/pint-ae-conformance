# PINT SG rule `PEPPOL-EN16931-R120-SG`: invalid test invoice

Peppol PINT SG (Singapore, InvoiceNow / Peppol) Schematron rule **`PEPPOL-EN16931-R120-SG`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `PEPPOL-EN16931-R120-SG` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__104_InvoicedQuantity_swap_0.xml`](../../fixtures/inv/sample-card-2lines__104_InvoicedQuantity_swap_0.xml) | `sample-card-2lines` | `InvoicedQuantity_swap_0` |
| [`cn/sample-credit-groups__131_CreditedQuantity_swap_0.xml`](../../fixtures/cn/sample-credit-groups__131_CreditedQuantity_swap_0.xml) | `sample-credit-groups` | `CreditedQuantity_swap_0` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, IMDA or any provider; not tax or legal advice.
