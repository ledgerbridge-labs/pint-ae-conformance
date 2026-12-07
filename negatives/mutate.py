# Private spike. One-element mutations (delete / empty / "XXX" / drop attribute) of the official valid
# invoice examples. Output is never committed (derived from official files; licence unconfirmed).
import sys, os, glob, copy, re
import xml.etree.ElementTree as ET
src, out = sys.argv[1], sys.argv[2]
V2 = len(sys.argv) > 3 and sys.argv[3] == "v1"   # v1 adds value-swap, attribute-swap and duplicate families
SWAPS = ["0", "-1", "1", "1000000000", "0.001", "2020-01-01", "2999-12-31", "ZZ", "USD", "AE", "S", "Z", "E", "O", "false", "1.5"]
ASWAPS = ["USD", "XXX", "ZZ", "0", "1", "S", "Z"]
os.makedirs(out, exist_ok=True)
for ev in ("start-ns",):
    pass
# keep prefixes
ns = {}
for f in glob.glob(src+"/*.xml"):
    for _, (p,u) in ET.iterparse(f, events=("start-ns",)): ns[p]=u
for p,u in ns.items(): ET.register_namespace(p,u)
n=0; meta=[]
for f in sorted(glob.glob(src+"/*.xml")):
    base=os.path.basename(f).replace(" ","_")[:-4]
    tree=ET.parse(f); root=tree.getroot()
    els=list(root.iter())
    for idx,el in enumerate(els):
        if idx==0: continue
        tag=el.tag.split('}')[1]
        ops=[("del",None)]
        if (el.text or "").strip(): ops += [("empty",None),("bad","XXX")]
        for a in list(el.attrib): ops.append(("delattr",a))
        if V2:
            if (el.text or "").strip(): ops += [("swap",v) for v in SWAPS if v != el.text.strip()]
            for a in list(el.attrib): ops += [("aswap",(a,v)) for v in ASWAPS if v != el.attrib[a]]
            ops.append(("dup",None))
        for op,arg in ops:
            t=copy.deepcopy(tree); r=t.getroot(); e=list(r.iter())[idx]
            if op=="del":
                parent=None
                for p in r.iter():
                    if e in list(p): parent=p;break
                parent.remove(e)
            elif op=="empty": e.text=""
            elif op=="bad": e.text=arg
            elif op=="delattr": del e.attrib[arg]
            elif op=="swap": e.text=arg
            elif op=="aswap": e.attrib[arg[0]]=arg[1]
            elif op=="dup":
                for p in r.iter():
                    if e in list(p): p.insert(list(p).index(e)+1,copy.deepcopy(e));break
            suf={"delattr":"_"+str(arg),"swap":"_"+re.sub(r"[^A-Za-z0-9]","x",str(arg)),"aswap":"_"+arg[0]+"_"+arg[1] if op=="aswap" else ""}.get(op,"")
            name=f"{base}__{idx}_{tag}_{op}{suf}.xml"
            t.write(os.path.join(out,name),encoding="utf-8",xml_declaration=True); n+=1
print(n,"mutants")
