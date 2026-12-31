#!/usr/bin/env python3
"""Adapt one of our generated PINT AE documents to another PINT market (my, jp). Text-level
edits on OUR generator's output; the result is only trusted after the official rules accept it.
Usage: market.py MARKET in.xml > out.xml"""
import re, sys
m, src = sys.argv[1], open(sys.argv[2], encoding="utf-8").read()
AE = "urn:peppol:pint:billing-1@ae-1"
if m not in ("my", "jp"): raise SystemExit("market must be my or jp")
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
    # JP requires an invoice or line period (aligned-ibrp-052); add one if absent
    if "<cac:InvoicePeriod>" not in x and "<cac:InvoiceLine>" in x and "<cac:CreditNoteLine>" not in x or "<cac:InvoicePeriod>" not in x:
        d = re.search(r"<cbc:IssueDate>([^<]+)</cbc:IssueDate>", x).group(1)
        blk = f"\t<cac:InvoicePeriod>\n\t\t<cbc:StartDate>{d}</cbc:StartDate>\n\t\t<cbc:EndDate>{d}</cbc:EndDate>\n\t</cac:InvoicePeriod>\n"
        x = re.sub(r"(\t<cac:AccountingSupplierParty>)", blk + r"\1", x, count=1)
sys.stdout.write(x)
