#!/usr/bin/env bash
# Validate generated invoices against the OFFICIAL PINT AE Schematron (compiled XSLT).
# Downloads at run time into a temp dir; nothing official is stored in this repo
# (the licence for redistribution is unconfirmed). Needs: java, curl, unzip, python3.
# Usage: prototype/validate.sh input.csv [more.csv ...]
set -euo pipefail
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
M=https://repo1.maven.org/maven2
get() { # url dest  (retry with backoff; Maven Central rate-limits with 429)
  for i in 1 2 3 4 5; do curl -sSfL -o "$2" "$1" && return 0; sleep $((i*i*3)); done
  echo "download failed: $1" >&2; return 1; }
get $M/net/sf/saxon/Saxon-HE/12.5/Saxon-HE-12.5.jar "$W/saxon.jar"
get $M/net/sf/saxon/Saxon-HE/12.5/Saxon-HE-12.5.jar.sha1 "$W/saxon.sha1"
echo "$(cat "$W/saxon.sha1")  $W/saxon.jar" | sha1sum -c - >/dev/null
get $M/org/xmlresolver/xmlresolver/5.2.2/xmlresolver-5.2.2.jar "$W/xr.jar"
get $M/org/xmlresolver/xmlresolver/5.2.2/xmlresolver-5.2.2.jar.sha1 "$W/xr.sha1"
echo "$(cat "$W/xr.sha1")  $W/xr.jar" | sha1sum -c - >/dev/null
get https://docs.peppol.eu/poac/ae/pint-ae/resources.zip "$W/r.zip"
unzip -q "$W/r.zip" -d "$W/res"
HERE=$(cd "$(dirname "$0")" && pwd); rc=0
for f in "$@"; do
  python3 -I "$HERE/csv2pint.py" "$f" > "$W/inv.xml"
  fails=0
  R=trn-invoice; grep -q '<CreditNote' "$W/inv.xml" && R=trn-creditnote
  for x in PINT-UBL-validation-preprocessed PINT-jurisdiction-aligned-rules; do
    java -cp "$W/saxon.jar:$W/xr.jar" net.sf.saxon.Transform -s:"$W/inv.xml" \
      -xsl:"$W/res/$R/schematron/$x.xslt" -o:"$W/$x.svrl" 2>/dev/null
    n=$(grep -c '<svrl:failed-assert' "$W/$x.svrl" || true); fails=$((fails+n))
    python3 -I -c 'import re,sys;[print("  FAIL",re.sub(r"\s+"," ",m)[:300]) for m in re.findall(r"<svrl:failed-assert.*?<svrl:text>(.*?)</svrl:text>",open(sys.argv[1]).read(),re.S)]' "$W/$x.svrl"
  done
  echo "$f: $fails failed assertions"; [ "$fails" -eq 0 ] || rc=1
done
exit $rc
