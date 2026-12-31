# PINT MY rule `ibr-cl-19`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-cl-19`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-cl-19` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-groups-SA_HVG__76_AllowanceChargeReasonCode_bad.xml`](../../fixtures/inv/sample-groups-SA_HVG__76_AllowanceChargeReasonCode_bad.xml) | `sample-groups-SA_HVG` | `AllowanceChargeReasonCode_bad` |
| [`cn/sample-credit-groups-SA_HVG__81_AllowanceChargeReasonCode_bad.xml`](../../fixtures/cn/sample-credit-groups-SA_HVG__81_AllowanceChargeReasonCode_bad.xml) | `sample-credit-groups-SA_HVG` | `AllowanceChargeReasonCode_bad` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
