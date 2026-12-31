#!/usr/bin/env python3
"""Adapt one of our generated PINT AE documents to another PINT market (my, jp). Text-level
edits on OUR generator's output; the result is only trusted after the official rules accept it.
Usage: market.py MARKET in.xml > out.xml"""
import re, sys
m, src = sys.argv[1], open(sys.argv[2], encoding="utf-8").read()
VAR = sys.argv[3] if len(sys.argv) > 3 else ""   # optional tax-category variant, e.g. SA=SE (applied after the market adaptation)
AE = "urn:peppol:pint:billing-1@ae-1"
if m not in ("my", "jp", "sg"): raise SystemExit("market must be my or jp")
x = src.replace(AE, f"urn:peppol:pint:billing-1@{m}-1")
if m == "my":
    # Malaysian tax category codes (SA SE HVG LVG E O TTX); S->SA, Z->E (zero-rated has no Malaysian code)
    # E (exempt) needs a rate in MY (aligned-ibrp-048); AE E blocks carry none, so add 0 (before Z->E)
    x = re.sub(r"(<cbc:ID>E</cbc:ID>)(?!\s*<cbc:Percent>)", r"\1\n\t\t\t\t<cbc:Percent>0</cbc:Percent>", x)
    x = re.sub(r"(<cbc:ID>)S(</cbc:ID>)", r"\1SA\2", x)
    x = re.sub(r"(<cbc:ID>)Z(</cbc:ID>)", r"\1E\2", x)
    # Supplier TIN: PartyIdentification without schemeID (rule ibr-04-my)
    x = re.sub(r"(<cac:AccountingSupplierParty>\s*<cac:Party>)", r'\1\n\t\t\t<cac:PartyIdentification>\n\t\t\t\t<cbc:ID>C1234567890</cbc:ID>\n\t\t\t</cac:PartyIdentification>', x, count=1)
if m == "jp":
    # JP: tax codes AA E S G O (no Z; E must carry rate 0), doc type 380 only, card number 4-6 digits,
    # supplier registration number T+13 digits in the VAT PartyTaxScheme (aligned-ibr-jp-01)
    x = re.sub(r"(<cbc:ID>E</cbc:ID>)(?!\s*<cbc:Percent>)", r"\1\n\t\t\t\t<cbc:Percent>0</cbc:Percent>", x)
    x = re.sub(r"(<cbc:ID>)Z(</cbc:ID>)", r"\1E\2", x)
    x = x.replace("<cbc:InvoiceTypeCode>480</cbc:InvoiceTypeCode>", "<cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>")
    x = re.sub(r"(<cbc:PrimaryAccountNumberID>)[^<]*(\d{4})(</cbc:PrimaryAccountNumberID>)", r"\1\2\3", x)
    x = re.sub(r"(<cac:AccountingSupplierParty>.*?<cac:PartyTaxScheme>\s*<cbc:CompanyID>)[^<]*(</cbc:CompanyID>)", r"\1T1000000000001\2", x, count=1, flags=re.S)
    # JP requires an invoice or line period (aligned-ibrp-052); add one if absent
    if "<cac:InvoicePeriod>" not in x and "<cac:InvoiceLine>" in x and "<cac:CreditNoteLine>" not in x or "<cac:InvoicePeriod>" not in x:
        d = re.search(r"<cbc:IssueDate>([^<]+)</cbc:IssueDate>", x).group(1)
        blk = f"\t<cac:InvoicePeriod>\n\t\t<cbc:StartDate>{d}</cbc:StartDate>\n\t\t<cbc:EndDate>{d}</cbc:EndDate>\n\t</cac:InvoicePeriod>\n"
        x = re.sub(r"(\t<cac:AccountingSupplierParty>)", blk + r"\1", x, count=1)
if m == "sg":
    # SG: tax scheme GST; codes SR ZR ES33 OS (E needs rate 0); buyer reference or order reference required
    x = re.sub(r"(<cbc:ID>E</cbc:ID>)(?!\s*<cbc:Percent>)", r"\1\n\t\t\t\t<cbc:Percent>0</cbc:Percent>", x)
    x = x.replace("<cbc:ID>VAT</cbc:ID>", "<cbc:ID>GST</cbc:ID>")
    for a, b in (("S", "SR"), ("Z", "ZR"), ("E", "ES33"), ("O", "OS")):
        x = x.replace(f"<cbc:ID>{a}</cbc:ID>", f"<cbc:ID>{b}</cbc:ID>")
    x = x.replace("AED", "USD").replace("<cbc:IdentificationCode>AE</cbc:IdentificationCode>", "<cbc:IdentificationCode>SG</cbc:IdentificationCode>")
    x = re.sub(r"(<cbc:CityName>[^<]*</cbc:CityName>)", r"\1\n\t\t\t\t<cbc:PostalZone>123456</cbc:PostalZone>", x)
    x = re.sub(r"(</cbc:DocumentCurrencyCode>)", r"\1\n\t<cbc:TaxCurrencyCode>SGD</cbc:TaxCurrencyCode>", x, count=1)
    x = re.sub(r"(<cbc:PrimaryAccountNumberID>)[^<]*(\d{4})(</cbc:PrimaryAccountNumberID>)", r"\1\2\3", x)
    # accounting currency SGD differs from document currency USD: add a second TaxTotal (amount only) in SGD
    t = re.search(r"<cac:TaxTotal>\s*<cbc:TaxAmount currencyID=\"USD\">(-?[0-9.]+)</cbc:TaxAmount>.*?</cac:TaxTotal>", x, re.S)
    sgd = "{:.2f}".format(round(float(t.group(1)) * 1.35, 2)) if t else "0.00"
    x = re.sub(r"(<cac:TaxTotal>.*?</cac:TaxTotal>)", lambda mm: mm.group(1) + f'\n\t<cac:TaxTotal>\n\t\t<cbc:TaxAmount currencyID="SGD">{sgd}</cbc:TaxAmount>\n\t</cac:TaxTotal>', x, count=1, flags=re.S)
    # SG counts every TaxTotal in the document (BR-CO-15-GST-SG): drop the AE line-level TaxTotal blocks
    x = re.sub(r"[ \t]*<cac:TaxTotal><cbc:TaxAmount [^>]*>[^<]*</cbc:TaxAmount></cac:TaxTotal>\n", "", x)
    # SGD totals documented as AdditionalDocumentReference (BR-53-GST-SG)
    ex = re.search(r"<cbc:TaxExclusiveAmount currencyID=\"USD\">(-?[0-9.]+)<", x); inc = re.search(r"<cbc:TaxInclusiveAmount currencyID=\"USD\">(-?[0-9.]+)<", x)
    refs = "".join(f"\t<cac:AdditionalDocumentReference>\n\t\t<cbc:ID>{i}</cbc:ID>\n\t\t<cbc:DocumentTypeCode>{c}</cbc:DocumentTypeCode>\n\t\t<cbc:DocumentDescription>{v:.2f}</cbc:DocumentDescription>\n\t</cac:AdditionalDocumentReference>\n"
                   for i, c, v in (("SGD", "sgdtotal-incl-gst", float(inc.group(1)) * 1.35), ("SGD", "sgdtotal-excl-gst", float(ex.group(1)) * 1.35)))
    x = re.sub(r"(\t<cac:ProjectReference>|\t<cac:AccountingSupplierParty>)", lambda mm: refs + mm.group(1), x, count=1)
    if "<cbc:BuyerReference>" not in x and "<cac:OrderReference>" not in x:
        x = re.sub(r"(</cbc:TaxCurrencyCode>)", r"\1\n\t<cbc:BuyerReference>BR-0001</cbc:BuyerReference>", x, count=1)
if VAR:
    old, new = VAR.split("=")
    x = x.replace(f"<cbc:ID>{old}</cbc:ID>", f"<cbc:ID>{new}</cbc:ID>")
    if new in ("TTX", "O"):   # categories that carry no rate
        x = re.sub(rf"(<cbc:ID>{new}</cbc:ID>)\s*<cbc:Percent>[^<]*</cbc:Percent>", r"\1", x)
sys.stdout.write(x)
