# PINT MY rule `ibr-cl-03`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-cl-03`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-cl-03` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-SA_HVG__87_Amount_aswap_currencyID_0.xml`](../../fixtures/inv/sample-SA_HVG__87_Amount_aswap_currencyID_0.xml) | `sample-SA_HVG` | `Amount_aswap_currencyID_0` |
| [`cn/sample-credit-SA_HVG__92_Amount_aswap_currencyID_0.xml`](../../fixtures/cn/sample-credit-SA_HVG__92_Amount_aswap_currencyID_0.xml) | `sample-credit-SA_HVG` | `Amount_aswap_currencyID_0` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
