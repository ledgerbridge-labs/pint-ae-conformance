# PINT MY rule `ibr-sr-50`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-sr-50`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-sr-50` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-SA_HVG__69_Description_dup.xml`](../../fixtures/inv/sample-SA_HVG__69_Description_dup.xml) | `sample-SA_HVG` | `Description_dup` |
| [`cn/sample-credit-SA_HVG__74_Description_dup.xml`](../../fixtures/cn/sample-credit-SA_HVG__74_Description_dup.xml) | `sample-credit-SA_HVG` | `Description_dup` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
