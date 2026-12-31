# PINT MY rule `ibr-04-my`: invalid test invoice

Peppol PINT MY (Malaysia) Schematron rule **`ibr-04-my`**. The fixtures below fail **only** this rule when validated against the official rules, so you can check that your ERP, plugin or validator reports `ibr-04-my` for the right reason.

2 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-SA_HVG__12_PartyIdentification_del.xml`](../../fixtures/inv/sample-SA_HVG__12_PartyIdentification_del.xml) | `sample-SA_HVG` | `PartyIdentification_del` |
| [`cn/sample-credit-SA_HVG__17_PartyIdentification_del.xml`](../../fixtures/cn/sample-credit-SA_HVG__17_PartyIdentification_del.xml) | `sample-credit-SA_HVG` | `PartyIdentification_del` |

Each file differs from its valid base by one change. Rule text is in the official documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any provider; not tax or legal advice.
