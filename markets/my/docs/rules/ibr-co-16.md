# PINT MY rule `ibr-co-16`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-co-16`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-co-16` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-SA_HVG__63_PayableAmount_swap_0.xml`](../../fixtures/inv/sample-SA_HVG__63_PayableAmount_swap_0.xml) | `sample-SA_HVG` | `PayableAmount_swap_0` |
| [`cn/sample-credit-SA_HVG__68_PayableAmount_swap_0.xml`](../../fixtures/cn/sample-credit-SA_HVG__68_PayableAmount_swap_0.xml) | `sample-credit-SA_HVG` | `PayableAmount_swap_0` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
