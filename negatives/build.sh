#!/usr/bin/env bash
# Negatives engine v0. Generates valid PINT AE XML from OUR generator (prototype/*.csv),
# applies one-element mutations (negatives/mutate.py), validates every mutant with the
# official Schematron (Saxon), keeps only mutants that fail EXACTLY ONE rule, and writes
# a manifest (fixture -> rule id -> mutation). Official files are downloaded at run time
# and never stored. Usage: [MARKET=ae|my|jp|sg] negatives/build.sh OUTDIR   (OUTDIR gets fixtures/ + manifest.tsv)
set -euo pipefail
MARKET=${MARKET:-ae}
OUT=$(mkdir -p "${1:?outdir}" && cd "$1" && pwd); HERE=$(cd "$(dirname "$0")" && pwd)
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT; M=https://repo1.maven.org/maven2
get() { for i in 1 2 3 4 5; do curl -sSfL -o "$2" "$1" && return 0; sleep $((i*i*3)); done; echo "download failed: $1" >&2; return 1; }
get $M/net/sf/saxon/Saxon-HE/12.5/Saxon-HE-12.5.jar "$W/saxon.jar"; get $M/net/sf/saxon/Saxon-HE/12.5/Saxon-HE-12.5.jar.sha1 "$W/s.sha1"
echo "$(cat "$W/s.sha1")  $W/saxon.jar" | sha1sum -c - >/dev/null
get $M/org/xmlresolver/xmlresolver/5.2.2/xmlresolver-5.2.2.jar "$W/xr.jar"; get $M/org/xmlresolver/xmlresolver/5.2.2/xmlresolver-5.2.2.jar.sha1 "$W/x.sha1"
echo "$(cat "$W/x.sha1")  $W/xr.jar" | sha1sum -c - >/dev/null
get https://docs.peppol.eu/poac/$MARKET/pint-$MARKET/resources.zip "$W/r.zip"; unzip -q "$W/r.zip" -d "$W/res"
CP="$W/saxon.jar:$W/xr.jar"
mkdir -p "$W/base/inv" "$W/base/cn"
for c in "$HERE"/../prototype/sample*.csv; do
  b=$(basename "$c" .csv); python3 -I "$HERE/../prototype/csv2pint.py" "$c" > "$W/base/$b.xml"
  if [ "$MARKET" != ae ]; then cp "$W/base/$b.xml" "$W/base/$b.ae"; python3 -I "$HERE/../prototype/market.py" "$MARKET" "$W/base/$b.ae" > "$W/base/$b.xml"
    # tax-category variants of the adapted base: kept only if the official rules accept them (valid bases only)
    for v in ${VARIANTS:-}; do
      python3 -I "$HERE/../prototype/market.py" "$MARKET" "$W/base/$b.ae" "$v" > "$W/vt.xml"; okv=1
      R=trn-invoice; grep -q '<CreditNote' "$W/vt.xml" && R=trn-creditnote
      for x in PINT-UBL-validation-preprocessed PINT-jurisdiction-aligned-rules; do
        java -cp "$W/saxon.jar:$W/xr.jar" net.sf.saxon.Transform -s:"$W/vt.xml" -xsl:"$W/res/$R/schematron/$x.xslt" -o:"$W/vt.svrl" 2>/dev/null || okv=0
        grep -q '<svrl:failed-assert' "$W/vt.svrl" && okv=0
      done
      if [ "$okv" = 1 ] && ! cmp -s "$W/vt.xml" "$W/base/$b.xml"; then cp "$W/vt.xml" "$W/base/$b-${v/=/_}.xml"; fi
    done
  fi
  for f in "$W"/base/$b.xml "$W"/base/$b-*.xml; do [ -f "$f" ] || continue
    if grep -q '<CreditNote' "$f"; then mv "$f" "$W/base/cn/"; else mv "$f" "$W/base/inv/"; fi; done
done
rm -rf "$OUT/fixtures"; mkdir -p "$OUT/fixtures"
for kind in inv:trn-invoice cn:trn-creditnote; do
  d=${kind%:*}; R="$W/res/${kind#*:}/schematron"
  python3 -I "$HERE/mutate.py" "$W/base/$d" "$W/m/$d" v1
  for x in PINT-UBL-validation-preprocessed:a PINT-jurisdiction-aligned-rules:b; do
    mkdir -p "$W/o/$d/${x#*:}"
    java -cp "$CP" net.sf.saxon.Transform -s:"$W/m/$d" -o:"$W/o/$d/${x#*:}" -xsl:"$R/${x%:*}.xslt" 2>/dev/null || true
  done
done
python3 -I - "$W" "$OUT" <<'PY'
import sys,glob,re,os,shutil,collections
W,OUT=sys.argv[1:3]; rows=[]; stats={}
for d in ("inv","cn"):
    per=collections.defaultdict(list)
    for sub in ("a","b"):
        for f in sorted(glob.glob(f"{W}/o/{d}/{sub}/*")):
            per[os.path.basename(f)] += re.findall(r'<svrl:failed-assert[^>]*\bid="([^"]*)"',open(f,encoding="utf-8").read())
    names=sorted(os.listdir(f"{W}/m/{d}"))
    n_valid=sum(1 for n in names if not per.get(n)); iso={}
    for n in names:
        ids=per.get(n,[])
        if len(ids)==1 and ids[0] not in iso: iso[ids[0]]=n   # first (sorted) isolated fixture per rule
    for rid,n in sorted(iso.items()):
        os.makedirs(f"{OUT}/fixtures/{d}",exist_ok=True); shutil.copy(f"{W}/m/{d}/{n}",f"{OUT}/fixtures/{d}/{n}")
        m=re.match(r"(.+?)__(\d+)_(.+)\.xml$",n); rows.append((f"{d}/{n}",rid,m.group(1),m.group(3)))
    stats[d]=(len(names),n_valid,len(iso))
with open(f"{OUT}/manifest.tsv","w") as f:
    f.write("fixture\texpected_rule\tbase\tmutation\n"); [f.write("\t".join(r)+"\n") for r in rows]
print("per type (mutants, still-valid, isolated rules):",stats)
print("distinct rules with isolated fixture (inv+cn):",len({r[1] for r in rows}))
PY
# independent self-check: re-validate every kept fixture; each must fail exactly its manifest rule
python3 -I - "$W" "$OUT" "$CP" <<'PY'
import sys,subprocess,re,csv,os
W,OUT,CP=sys.argv[1:4]; bad=0; rows=list(csv.DictReader(open(OUT+"/manifest.tsv"),delimiter="\t"))
for r in rows:
    d=r["fixture"].split("/")[0]; R=f"{W}/res/{'trn-invoice' if d=='inv' else 'trn-creditnote'}/schematron"; ids=[]
    for x in ("PINT-UBL-validation-preprocessed","PINT-jurisdiction-aligned-rules"):
        subprocess.run(["java","-cp",CP,"net.sf.saxon.Transform",f"-s:{OUT}/fixtures/{r['fixture']}",f"-xsl:{R}/{x}.xslt",f"-o:{W}/v.svrl"],stderr=subprocess.DEVNULL)
        ids+=re.findall(r'<svrl:failed-assert[^>]*\bid="([^"]*)"',open(W+"/v.svrl",encoding="utf-8").read())
    if ids!=[r["expected_rule"]]: bad+=1; print("MISMATCH",r["fixture"],ids)
print(f"verified {len(rows)} fixtures, mismatches: {bad}"); sys.exit(1 if bad else 0)
PY
