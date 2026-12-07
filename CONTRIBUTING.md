# Contributing

Issues are the best contribution: tell us which rule you need covered (use the "Request a fixture"
template) or report a fixture that does not behave as the manifest says. Requests from people who
actually test with these files are prioritised; the number of requests per rule is tracked.

Pull requests are welcome for new fixtures or generator options. Every fixture must fail exactly one
official rule when run through the official Schematron (see `negatives/build.sh`); PRs are checked
that way before merging. Please do not include real invoices, company names, tax numbers or any
personal data, and do not add official Peppol/MoF files (licence unstated).

This is independent, unofficial test material. It is not certified, accredited or endorsed by
Peppol, the UAE Ministry of Finance or any accredited service provider, and is not tax or legal advice.
