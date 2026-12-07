# CSV → PINT AE field map (DRAFT, private, session 3)

Derived by reading the official example "Standard invoice Mandatory fields.xml"
(resources.zip from docs.peppol.eu, fetched 2026-12-02, not committed here).
Covers only what that example contains. **Not** the full 51-field list: that list
was not cross-checked this session (unverified). Not validated against the
official Schematron (blocked, see requests/005).

| CSV column | UBL path | Note |
|---|---|---|
| invoice_id | cbc:ID | |
| uuid | cbc:UUID | BTAE-07 per example comment |
| issue_date, due_date | cbc:IssueDate, cbc:DueDate | YYYY-MM-DD |
| currency | cbc:DocumentCurrencyCode + currencyID attrs | |
| seller_/buyer_name | Party/PartyLegalEntity/RegistrationName | |
| *_endpoint | Party/EndpointID schemeID="0235" | scheme 0235 as in example |
| *_trn | Party/PartyTaxScheme/CompanyID | IBT-031 / IBT-048 |
| *_licence | PartyLegalEntity/CompanyID schemeAgencyID="TL" | BTAE-15/16, 12/11 |
| *_street, _city, _emirate | PostalAddress (country fixed AE) | emirate codes DXB, AUH… |
| payment_means_code/name | PaymentMeans/PaymentMeansCode | code 30 needs payee_account_id (rule ibr-192-ae); code 55 needs card_number_masked, card_network, card_holder; other codes need nothing extra (not yet tested) |
| payee_account_id | PaymentMeans/PayeeFinancialAccount/ID | required for code 30 |
| card_number_masked, card_network, card_holder | PaymentMeans/CardAccount/* | required for code 55 |
| line_* , qty, unit_code, unit_price, vat_rate | InvoiceLine… | line totals computed |
| commodity_code, hs_code | Item/CommodityClassification | example values "G", "aaa" |
| (computed) | TaxTotal, LegalMonetaryTotal, ItemPriceExtension | BTAE-08/10; Decimal arithmetic |

Optional column `tax_category` (S default, Z, E, O) and `exemption_code` (E; line level). Z/E/O need vat_rate 0.
Z: Percent 0. E/O: no Percent. E: no line TaxTotal (ibr-163-ae), needs exemption code (ibr-167-ae).
Type 380 for S/Z; 480 for E/O (as the official E/O examples; 380 fails ibr-151-ae).
Fixed by prototype: scheme VAT, one tax category and one VAT rate per invoice.
Check done: output is well-formed and has the same element-path set as the
official example (xmllint + path diff) and passes the official Schematron on 3 inputs (reports/2026-12-02-prototype-validation.md).

Credit note: `doc_type=credit` -> CreditNote root, type 381, CreditNoteLine/CreditedQuantity, no DueDate. Requires `billing_invoice_id`, `billing_invoice_date` (BillingReference, ibr-055-ae) and `credit_reason_code` (DiscrepancyResponse/ResponseCode, BTAE-03, ibr-158-ae; codes in official CreditReason list e.g. DL8.61.1.E). Validated with the official trn-creditnote Schematron (S6). Not covered: type 81, VD reason without reference, allowances/charges.
