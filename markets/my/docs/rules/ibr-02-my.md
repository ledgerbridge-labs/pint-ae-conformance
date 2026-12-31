# PINT MY rule `ibr-02-my`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-02-my`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-02-my` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-SA_HVG__27_CompanyID_del.xml`](../../fixtures/inv/sample-SA_HVG__27_CompanyID_del.xml) | `sample-SA_HVG` | `CompanyID_del` |
| [`cn/sample-credit-SA_HVG__32_CompanyID_del.xml`](../../fixtures/cn/sample-credit-SA_HVG__32_CompanyID_del.xml) | `sample-credit-SA_HVG` | `CompanyID_del` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
