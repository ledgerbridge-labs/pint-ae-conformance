#!/usr/bin/env python3
"""PRIVATE PROTOTYPE (not published). CSV -> PINT AE invoice XML, standard-rated
(category S) tax invoices only. Mirrors the structure of the official
"Standard invoice Mandatory fields" example. Validated against the official PINT AE 1.0.4
Schematron with Saxon-HE (see reports/2026-12-02-prototype-validation.md). Not tax advice; not an accredited provider;
transmits nothing.

CSV: header columns (first row's values used) + one row per line. See FIELDMAP.md.
"""
import csv, sys
from decimal import Decimal as D
from xml.sax.saxutils import escape as e

HDR = ["invoice_id","uuid","issue_date","due_date","currency",
 "seller_name","seller_endpoint","seller_trn","seller_licence","seller_street","seller_city","seller_emirate",
 "buyer_name","buyer_endpoint","buyer_trn","buyer_licence","buyer_street","buyer_city","buyer_emirate",
 "payment_means_code","payment_means_name","payee_account_id","card_number_masked","card_network","card_holder"]
# Optional header columns: doc_type (invoice default | credit), billing_invoice_id +
# billing_invoice_date (BillingReference to the invoice being credited) + credit_reason_code
# (BTAE-03, e.g. DL8.61.1.E; DiscrepancyResponse). Credit only; all three required.
# Optional header columns (S/Z categories, one rate per invoice): doc_allowance, doc_charge (amounts, net of
# tax; same category/rate as the lines), prepaid_amount, period_start+period_end, buyer_reference,
# order_id, contract_id, project_id, additional_doc_id (+additional_doc_uri), payee_name, delivery_date,
# delivery_city, note. Each is omitted when blank. These exist so negative fixtures can reach rules
# inside otherwise-absent groups.
# Optional per-line columns: tax_category (S default; S/Z/E/O), exemption_code (E only).
LINE = ["line_name","line_description","qty","unit_code","unit_price","vat_rate","commodity_code","hs_code"]

def cat_xml(cat, rate, code, ind):
    """ClassifiedTaxCategory/TaxCategory body. S and Z carry a Percent (Z = 0);
    E and O carry none (as in the official Doc-level E/O examples). An optional
    exemption code is written only on the line category (as in the E example)."""
    pct = f"\n{ind}<cbc:Percent>{rate}</cbc:Percent>" if cat in ("S", "Z") else ""
    ex = f"\n{ind}<cbc:TaxExemptionReasonCode>{e(code)}</cbc:TaxExemptionReasonCode>" if code else ""
    return f"<cbc:ID>{cat}</cbc:ID>{ex}{pct}"

def q(x): return str(x.quantize(D("0.01")))

def pm_extra(row):
    """Account details required by the official rules for some means codes:
    30 (credit transfer) -> payee account ID (rule ibr-192-ae);
    55 (debit card) -> CardAccount block as in the official example."""
    code = row["payment_means_code"]
    if code == "30":
        a = row.get("payee_account_id", "")
        if not a: raise SystemExit("payment_means_code 30 requires payee_account_id")
        return f"\n\t\t<cac:PayeeFinancialAccount>\n\t\t\t<cbc:ID>{e(a)}</cbc:ID>\n\t\t</cac:PayeeFinancialAccount>"
    if code == "55":
        n, k, h = (row.get(c, "") for c in ("card_number_masked", "card_network", "card_holder"))
        if not (n and k and h): raise SystemExit("payment_means_code 55 requires card_number_masked, card_network, card_holder")
        return (f"\n\t\t<cac:CardAccount>\n\t\t\t<cbc:PrimaryAccountNumberID>{e(n)}</cbc:PrimaryAccountNumberID>"
                f"\n\t\t\t<cbc:NetworkID>{e(k)}</cbc:NetworkID>\n\t\t\t<cbc:HolderName>{e(h)}</cbc:HolderName>\n\t\t</cac:CardAccount>")
    return ""

def ac_xml(allow, chg, cur, cat, rate):
    out = ""
    for amt, ind, code, why in ((allow, "false", "95", "Discount"), (chg, "true", "AAC", "Technical Modification")):
        if amt:
            out += (f"\t<cac:AllowanceCharge>\n\t\t<cbc:ChargeIndicator>{ind}</cbc:ChargeIndicator>\n\t\t<cbc:AllowanceChargeReasonCode>{code}</cbc:AllowanceChargeReasonCode>\n"
                    f"\t\t<cbc:AllowanceChargeReason>{why}</cbc:AllowanceChargeReason>\n\t\t<cbc:Amount currencyID=\"{cur}\">{q(amt)}</cbc:Amount>\n"
                    f"\t\t<cac:TaxCategory>\n\t\t\t{cat_xml(cat, rate, '', chr(9)*3)}\n\t\t\t<cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme>\n\t\t</cac:TaxCategory>\n\t</cac:AllowanceCharge>\n")
    return out

def totals_extra(allow, chg, prep, cur):
    s = ""
    if allow: s += f'\n\t\t<cbc:AllowanceTotalAmount currencyID="{cur}">{q(allow)}</cbc:AllowanceTotalAmount>'
    if chg: s += f'\n\t\t<cbc:ChargeTotalAmount currencyID="{cur}">{q(chg)}</cbc:ChargeTotalAmount>'
    if prep: s += f'\n\t\t<cbc:PrepaidAmount currencyID="{cur}">{q(prep)}</cbc:PrepaidAmount>'
    return s

def party(p, tag):
    r = lambda k: e(row[p+"_"+k])
    return f"""	<cac:{tag}>
		<cac:Party>
			<cbc:EndpointID schemeID="0235">{r('endpoint')}</cbc:EndpointID>
			<cac:PostalAddress>
				<cbc:StreetName>{r('street')}</cbc:StreetName>
				<cbc:CityName>{r('city')}</cbc:CityName>
				<cbc:CountrySubentity>{r('emirate')}</cbc:CountrySubentity>
				<cac:Country><cbc:IdentificationCode>AE</cbc:IdentificationCode></cac:Country>
			</cac:PostalAddress>
			<cac:PartyTaxScheme>
				<cbc:CompanyID>{r('trn')}</cbc:CompanyID>
				<cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme>
			</cac:PartyTaxScheme>
			<cac:PartyLegalEntity>
				<cbc:RegistrationName>{r('name')}</cbc:RegistrationName>
				<cbc:CompanyID schemeAgencyID="TL" schemeAgencyName="Trade License issuing Authority">{r('licence')}</cbc:CompanyID>
			</cac:PartyLegalEntity>
		</cac:Party>
	</cac:{tag}>
"""

def build(rows):
    global row
    row = rows[0]; cur = row["currency"]
    credit = (row.get("doc_type") or "invoice") == "credit"
    if (row.get("doc_type") or "invoice") not in ("invoice", "credit"): raise SystemExit("doc_type must be invoice or credit")
    LN, QN = ("CreditNoteLine", "CreditedQuantity") if credit else ("InvoiceLine", "InvoicedQuantity")
    lines, net, vat = [], D(0), D(0)
    for i, l in enumerate(rows, 1):
        cat = l.get("tax_category") or "S"
        if cat not in ("S","Z","E","O"): raise SystemExit("tax_category must be S, Z, E or O")
        if cat != "S" and D(l["vat_rate"]) != 0: raise SystemExit("Z/E/O lines need vat_rate 0")
        qty, price, rate = D(l["qty"]), D(l["unit_price"]), D(l["vat_rate"])
        ext = qty*price; tax = ext*rate/100
        net += ext; vat += tax
        ipx_tax = "" if cat == "E" else f"\n\t\t\t<cac:TaxTotal><cbc:TaxAmount currencyID=\"{cur}\">{q(tax)}</cbc:TaxAmount></cac:TaxTotal>"
        lines.append(f"""	<cac:{LN}>
		<cbc:ID>{i}</cbc:ID>
		<cbc:{QN} unitCode="{e(l['unit_code'])}">{qty}</cbc:{QN}>
		<cbc:LineExtensionAmount currencyID="{cur}">{q(ext)}</cbc:LineExtensionAmount>
		<cac:Item>
			<cbc:Description>{e(l['line_description'])}</cbc:Description>
			<cbc:Name>{e(l['line_name'])}</cbc:Name>
			<cac:CommodityClassification>
				<cbc:CommodityCode>{e(l['commodity_code'])}</cbc:CommodityCode>
				<cbc:ItemClassificationCode listID="HS">{e(l['hs_code'])}</cbc:ItemClassificationCode>
			</cac:CommodityClassification>
			<cac:ClassifiedTaxCategory>
				{cat_xml(cat, rate, l.get('exemption_code',''), chr(9)*4)}
				<cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme>
			</cac:ClassifiedTaxCategory>
		</cac:Item>
		<cac:Price>
			<cbc:PriceAmount currencyID="{cur}">{price}</cbc:PriceAmount>
			<cbc:BaseQuantity unitCode="{e(l['unit_code'])}">1</cbc:BaseQuantity>
			<cac:AllowanceCharge>
				<cbc:ChargeIndicator>false</cbc:ChargeIndicator>
				<cbc:Amount currencyID="{cur}">0</cbc:Amount>
				<cbc:BaseAmount currencyID="{cur}">{price}</cbc:BaseAmount>
			</cac:AllowanceCharge>
		</cac:Price>
		<cac:ItemPriceExtension>
			<cbc:Amount currencyID="{cur}">{q(ext+tax)}</cbc:Amount>{ipx_tax}
		</cac:ItemPriceExtension>
	</cac:{LN}>
""")
    g = lambda k: (row.get(k) or "").strip()
    allow, chg, prep = D(g("doc_allowance") or 0), D(g("doc_charge") or 0), D(g("prepaid_amount") or 0)
    rates = {l["vat_rate"] for l in rows}; cats = {l.get("tax_category") or "S" for l in rows}
    if len(rates) != 1 or len(cats) != 1: raise SystemExit("prototype: one tax category and VAT rate per invoice only")
    cat = cats.pop()
    rate = D(rows[0]["vat_rate"])
    if (allow or chg) and cat not in ("S", "Z"): raise SystemExit("doc_allowance/doc_charge: S or Z invoices only")
    base = net - allow + chg; vat = base*rate/100
    ROOT, NS = ("CreditNote", "CreditNote-2") if credit else ("Invoice", "Invoice-2")
    TC, TV = ("CreditNoteTypeCode", "381") if credit else ("InvoiceTypeCode", "480" if cat in "EO" else "380")
    h = f"""<?xml version="1.0" encoding="UTF-8"?>
<{ROOT} xmlns="urn:oasis:names:specification:ubl:schema:xsd:{NS}"
	xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"
	xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
	<cbc:CustomizationID>urn:peppol:pint:billing-1@ae-1</cbc:CustomizationID>
	<cbc:ProfileID>urn:peppol:bis:billing</cbc:ProfileID>
	<cbc:ProfileExecutionID>00000000</cbc:ProfileExecutionID>
	<cbc:ID>{e(row['invoice_id'])}</cbc:ID>
	<cbc:UUID>{e(row['uuid'])}</cbc:UUID>
	<cbc:IssueDate>{row['issue_date']}</cbc:IssueDate>
	{"" if credit else "<cbc:DueDate>"+row['due_date']+"</cbc:DueDate>"+chr(10)+chr(9)}<cbc:{TC}>{TV}</cbc:{TC}>
	<cbc:DocumentCurrencyCode>{cur}</cbc:DocumentCurrencyCode>
"""
    if g("note"): h = h.replace("\t<cbc:DocumentCurrencyCode>", f"\t<cbc:Note>{e(g('note'))}</cbc:Note>\n\t<cbc:DocumentCurrencyCode>")
    if g("buyer_reference"): h += f"\t<cbc:BuyerReference>{e(g('buyer_reference'))}</cbc:BuyerReference>\n"
    if g("period_start") and g("period_end"):
        h += f"\t<cac:InvoicePeriod>\n\t\t<cbc:StartDate>{g('period_start')}</cbc:StartDate>\n\t\t<cbc:EndDate>{g('period_end')}</cbc:EndDate>\n\t</cac:InvoicePeriod>\n"
    if g("order_id"): h += f"\t<cac:OrderReference>\n\t\t<cbc:ID>{e(g('order_id'))}</cbc:ID>\n\t</cac:OrderReference>\n"
    if credit:
        if not (row.get("billing_invoice_id") and row.get("billing_invoice_date") and row.get("credit_reason_code")):
            raise SystemExit("doc_type credit requires billing_invoice_id, billing_invoice_date and credit_reason_code")
        h += f"""	<cac:DiscrepancyResponse>
		<cbc:ResponseCode>{e(row['credit_reason_code'])}</cbc:ResponseCode>
	</cac:DiscrepancyResponse>
	<cac:BillingReference>
		<cac:InvoiceDocumentReference>
			<cbc:ID>{e(row['billing_invoice_id'])}</cbc:ID>
			<cbc:IssueDate>{row['billing_invoice_date']}</cbc:IssueDate>
		</cac:InvoiceDocumentReference>
	</cac:BillingReference>
"""
    if g("contract_id"): h += f"\t<cac:ContractDocumentReference>\n\t\t<cbc:ID>{e(g('contract_id'))}</cbc:ID>\n\t</cac:ContractDocumentReference>\n"
    if g("additional_doc_id"):
        att = (f"\n\t\t<cac:Attachment>\n\t\t\t<cac:ExternalReference>\n\t\t\t\t<cbc:URI>{e(g('additional_doc_uri'))}</cbc:URI>\n\t\t\t</cac:ExternalReference>\n\t\t</cac:Attachment>" if g("additional_doc_uri") else "")
        h += f"\t<cac:AdditionalDocumentReference>\n\t\t<cbc:ID>{e(g('additional_doc_id'))}</cbc:ID>{att}\n\t</cac:AdditionalDocumentReference>\n"
    if g("project_id"): h += f"\t<cac:ProjectReference>\n\t\t<cbc:ID>{e(g('project_id'))}</cbc:ID>\n\t</cac:ProjectReference>\n"
    h += party("seller","AccountingSupplierParty") + party("buyer","AccountingCustomerParty")
    if g("payee_name"): h += f"\t<cac:PayeeParty>\n\t\t<cac:PartyName>\n\t\t\t<cbc:Name>{e(g('payee_name'))}</cbc:Name>\n\t\t</cac:PartyName>\n\t</cac:PayeeParty>\n"
    if g("delivery_date") or g("delivery_city"):
        d = f"\t\t<cbc:ActualDeliveryDate>{g('delivery_date')}</cbc:ActualDeliveryDate>\n" if g("delivery_date") else ""
        if g("delivery_city"):
            d += f"\t\t<cac:DeliveryLocation>\n\t\t\t<cac:Address>\n\t\t\t\t<cbc:CityName>{e(g('delivery_city'))}</cbc:CityName>\n\t\t\t\t<cac:Country><cbc:IdentificationCode>AE</cbc:IdentificationCode></cac:Country>\n\t\t\t</cac:Address>\n\t\t</cac:DeliveryLocation>\n"
        h += f"\t<cac:Delivery>\n{d}\t</cac:Delivery>\n"
    h += f"""	<cac:PaymentMeans>
		<cbc:PaymentMeansCode name="{e(row['payment_means_name'])}">{row['payment_means_code']}</cbc:PaymentMeansCode>{pm_extra(row)}
	</cac:PaymentMeans>
{ac_xml(allow, chg, cur, cat, rate)}	<cac:TaxTotal>
		<cbc:TaxAmount currencyID="{cur}">{q(vat)}</cbc:TaxAmount>
		<cbc:TaxIncludedIndicator>false</cbc:TaxIncludedIndicator>
		<cac:TaxSubtotal>
			<cbc:TaxableAmount currencyID="{cur}">{q(base)}</cbc:TaxableAmount>
			<cbc:TaxAmount currencyID="{cur}">{q(vat)}</cbc:TaxAmount>
			<cac:TaxCategory>
				{cat_xml(cat, rate, '', chr(9)*4)}
				<cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme>
			</cac:TaxCategory>
		</cac:TaxSubtotal>
	</cac:TaxTotal>
	<cac:LegalMonetaryTotal>
		<cbc:LineExtensionAmount currencyID="{cur}">{q(net)}</cbc:LineExtensionAmount>
		<cbc:TaxExclusiveAmount currencyID="{cur}">{q(base)}</cbc:TaxExclusiveAmount>
		<cbc:TaxInclusiveAmount currencyID="{cur}">{q(base+vat)}</cbc:TaxInclusiveAmount>{totals_extra(allow, chg, prep, cur)}
		<cbc:PayableAmount currencyID="{cur}">{q(base+vat-prep)}</cbc:PayableAmount>
	</cac:LegalMonetaryTotal>
"""
    return h + "".join(lines) + f"</{ROOT}>\n"

if __name__ == "__main__":
    rows = list(csv.DictReader(open(sys.argv[1], newline="", encoding="utf-8")))
    sys.stdout.write(build(rows))
