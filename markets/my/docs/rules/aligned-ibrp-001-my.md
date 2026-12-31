# PINT MY rule `aligned-ibrp-001-my`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`aligned-ibrp-001-my`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `aligned-ibrp-001-my` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-SA_HVG__1_CustomizationID_bad.xml`](../../fixtures/inv/sample-SA_HVG__1_CustomizationID_bad.xml) | `sample-SA_HVG` | `CustomizationID_bad` |
| [`cn/sample-credit-SA_HVG__1_CustomizationID_bad.xml`](../../fixtures/cn/sample-credit-SA_HVG__1_CustomizationID_bad.xml) | `sample-credit-SA_HVG` | `CustomizationID_bad` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
