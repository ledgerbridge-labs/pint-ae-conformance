# PINT MY rule `ibr-sr-19`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-sr-19`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-sr-19` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-groups-SA_HVG__61_PartyName_dup.xml`](../../fixtures/inv/sample-groups-SA_HVG__61_PartyName_dup.xml) | `sample-groups-SA_HVG` | `PartyName_dup` |
| [`cn/sample-credit-groups-SA_HVG__66_PartyName_dup.xml`](../../fixtures/cn/sample-credit-groups-SA_HVG__66_PartyName_dup.xml) | `sample-credit-groups-SA_HVG` | `PartyName_dup` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
