"""Read only pinned public data, independent of candidates and tests."""
from pathlib import Path
import json,hashlib
folder=Path(__file__).parent
manifest=json.loads(Path("sources/MANIFEST.json").read_text())["norms"]
public=(folder/"public.json").read_bytes()
sha=lambda data:hashlib.sha256(data).hexdigest()
assert sha(public)=="27c36a116c87f2769f22665d09802d489df524773da08191f0c986f90fc6ac21"
cohort=json.loads((folder/"preflight.json").read_text())["checks"]
assert len(set(u["unit"] for u in cohort))==20
for i,(u,p) in enumerate(zip(json.loads(public)["units"],cohort,strict=True),1):
    assert u["id"]==f"A20-{i:02}" and all(u[k]==v for k,v in p.items())
    n,=[n for n in manifest if n["local_path"]==u["source"]]
    data=Path(u["source"]).read_bytes()
    assert n["tax_year"]==u["tax_year"]==2026 and n["commit"]==u["version"]
    assert sha(data)==n["sha256"]==u["source_sha256"]
    a,b=u["lines"]
    block="\n".join(data.decode().splitlines()[a-1:b]).strip()
    assert block==u["text"].strip()
    if n["id"]=="CCAA_CATALUNA":
        snap,=[m for m in manifest if m["id"]=="CCAA_CATALUNA_PRE2027_A"]
        alt=Path(snap["local_path"]).read_bytes()
        assert sha(alt)==snap["sha256"] and block in alt.decode()
print("20 public source ranges verified")
