# PINT MY rule `ibr-sr-31`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-sr-31`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-sr-31` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-groups-SA_HVG__87_AllowanceChargeReason_dup.xml`](../../fixtures/inv/sample-groups-SA_HVG__87_AllowanceChargeReason_dup.xml) | `sample-groups-SA_HVG` | `AllowanceChargeReason_dup` |
| [`cn/sample-credit-groups-SA_HVG__92_AllowanceChargeReason_dup.xml`](../../fixtures/cn/sample-credit-groups-SA_HVG__92_AllowanceChargeReason_dup.xml) | `sample-credit-groups-SA_HVG` | `AllowanceChargeReason_dup` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
