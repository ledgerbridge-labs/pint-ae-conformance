# PINT MY (Malaysia) rule `ibr-co-14`: invalid test invoice

Peppol PINT MY (Malaysia e-invoicing, MyInvois / Peppol) Schematron rule **`ibr-co-14`**. The fixtures below fail **only** this rule when validated against the official PINT MY rules, so you can check that your ERP, plugin or validator reports `ibr-co-14` for the right reason.

1 fixture(s):

| Fixture | Derived from | Change made |
|---|---|---|
| [`inv/sample-card-2lines__53_TaxSubtotal_dup.xml`](../../fixtures/inv/sample-card-2lines__53_TaxSubtotal_dup.xml) | `sample-card-2lines` | `TaxSubtotal_dup` |

Each file differs from its valid base by one change. Rule text is in the official PINT MY documentation (not redistributed).

Unofficial test material, not certified or endorsed by Peppol, LHDN/IRBM or any service provider; not tax or legal advice.
