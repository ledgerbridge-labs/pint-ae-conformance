# PINT MY (Malaysia) rule `ibr-co-15`: invalid test invoice

Peppol PINT MY (Malaysia e-invoicing, MyInvois / Peppol) Schematron rule **`ibr-co-15`**. The fixtures below fail **only** this rule when validated against the official PINT MY rules, so you can check that your ERP, plugin or validator reports `ibr-co-15` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__50_TaxTotal_del.xml`](../../fixtures/inv/sample-card-2lines__50_TaxTotal_del.xml) | `sample-card-2lines` | `TaxTotal_del` |
| [`cn/sample-credit-groups__100_TaxAmount_aswap_currencyID_USD.xml`](../../fixtures/cn/sample-credit-groups__100_TaxAmount_aswap_currencyID_USD.xml) | `sample-credit-groups` | `TaxAmount_aswap_currencyID_USD` |

Each file differs from its valid base by one change. Rule text is in the official PINT MY documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any service provider; not tax or legal advice.
