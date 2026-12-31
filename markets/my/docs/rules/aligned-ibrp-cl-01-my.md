# PINT MY rule `aligned-ibrp-cl-01-my`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`aligned-ibrp-cl-01-my`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `aligned-ibrp-cl-01-my` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-SA_HVG__55_ID_bad.xml`](../../fixtures/inv/sample-SA_HVG__55_ID_bad.xml) | `sample-SA_HVG` | `ID_bad` |
| [`cn/sample-credit-SA_HVG__60_ID_bad.xml`](../../fixtures/cn/sample-credit-SA_HVG__60_ID_bad.xml) | `sample-credit-SA_HVG` | `ID_bad` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
