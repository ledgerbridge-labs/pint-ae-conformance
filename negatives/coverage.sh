#!/usr/bin/env bash
# Rule-coverage spike: mutate the official valid PINT AE invoice examples and report how
# many official Schematron rules can be triggered, and how many have an ISOLATED fixture
# (a mutant that fails exactly that one rule). Downloads official files at run time; nothing
# official or derived is written into the repo. Needs: java, curl, unzip, python3. ~2 min.
set -euo pipefail
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT; HERE=$(cd "$(dirname "$0")" && pwd)
M=https://repo1.maven.org/maven2
get() { for i in 1 2 3 4 5; do curl -sSfL -o "$2" "$1" && return 0; sleep $((i*i*3)); done; echo "download failed: $1" >&2; return 1; }
get $M/net/sf/saxon/Saxon-HE/12.5/Saxon-HE-12.5.jar "$W/saxon.jar"; get $M/net/sf/saxon/Saxon-HE/12.5/Saxon-HE-12.5.jar.sha1 "$W/s.sha1"
echo "$(cat "$W/s.sha1")  $W/saxon.jar" | sha1sum -c - >/dev/null
get $M/org/xmlresolver/xmlresolver/5.2.2/xmlresolver-5.2.2.jar "$W/xr.jar"; get $M/org/xmlresolver/xmlresolver/5.2.2/xmlresolver-5.2.2.jar.sha1 "$W/x.sha1"
echo "$(cat "$W/x.sha1")  $W/xr.jar" | sha1sum -c - >/dev/null
get https://docs.peppol.eu/poac/ae/pint-ae/resources.zip "$W/r.zip"; unzip -q "$W/r.zip" -d "$W/res"
mkdir -p "$W/src"; cp "$W"/res/trn-invoice/example/*.xml "$W/src/"
python3 -I "$HERE/mutate.py" "$W/src" "$W/in"
CP="$W/saxon.jar:$W/xr.jar"; R="$W/res/trn-invoice/schematron"
for x in PINT-UBL-validation-preprocessed:o1 PINT-jurisdiction-aligned-rules:o2; do
  mkdir -p "$W/${x#*:}"; java -cp "$CP" net.sf.saxon.Transform -s:"$W/in" -o:"$W/${x#*:}" -xsl:"$R/${x%:*}.xslt" 2>/dev/null || true
done
python3 -I - "$W" <<'PY'
import sys,glob,re,os,collections
W=sys.argv[1]; per=collections.defaultdict(set)
for d in ("o1","o2"):
    for f in glob.glob(f"{W}/{d}/*"):
        per[os.path.basename(f)] |= set(re.findall(r'<svrl:failed-assert[^>]*\bid="([^"]*)"',open(f,encoding="utf-8").read()))
allids=set()
for s in ("PINT-UBL-validation-preprocessed","PINT-jurisdiction-aligned-rules"):
    allids|=set(re.findall(r'<assert[^>]*\bid="([^"]*)"',open(f"{W}/res/trn-invoice/schematron/{s}.sch",encoding="utf-8").read()))
hit=set().union(*per.values())&allids
iso={next(iter(i)) for i in per.values() if len(i)==1}&allids
print(f"mutants: {len(per)}  still valid: {sum(1 for i in per.values() if not i)}")
print(f"official rule ids: {len(allids)}  triggered: {len(hit)} ({100*len(hit)/len(allids):.0f}%)  with isolated fixture: {len(iso)}")
print("not triggered:", " ".join(sorted(allids-hit)))
PY
