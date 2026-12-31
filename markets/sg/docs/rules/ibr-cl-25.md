# PINT SG rule `ibr-cl-25`: invalid test invoice

Peppol PINT SG (Singapore, InvoiceNow / Peppol) Schematron rule **`ibr-cl-25`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-cl-25` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__22_EndpointID_aswap_schemeID_0.xml`](../../fixtures/inv/sample-card-2lines__22_EndpointID_aswap_schemeID_0.xml) | `sample-card-2lines` | `EndpointID_aswap_schemeID_0` |
| [`cn/sample-credit-groups__42_EndpointID_aswap_schemeID_0.xml`](../../fixtures/cn/sample-credit-groups__42_EndpointID_aswap_schemeID_0.xml) | `sample-credit-groups` | `EndpointID_aswap_schemeID_0` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, IMDA or any provider; not tax or legal advice.
