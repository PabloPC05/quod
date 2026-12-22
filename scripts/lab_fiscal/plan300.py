"""Freeze quantitative clauses after legal selection, before candidate generation."""
import json,sys,hashlib
from pathlib import Path

root=Path("docs/f300")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def read(path):
    return json.loads(Path(path).read_text())
def save(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
def field(name,t,unit):
    return dict(name=name,type=t,unit=unit)

def freeze(batch,rows):
    norms=read("sources/MANIFEST.json")["norms"]
    units=[]
    plans=[]
    for i,p in enumerate(read(root/f"{batch}.json"),1):
        r=rows[str(p["index"])]
        n,=[n for n in norms if n["local_path"]==r["source"] and n["id"]==r["norm"]]
        data=Path(r["source"]).read_bytes()
        assert sha(data)==n["sha256"] and n["tax_year"]==2026
        a,b=r["line"],r["end"]
        lines=data.decode().splitlines()
        body=" ".join(s for s in lines[a:b] if s and not s.startswith((">","#")))
        pos=body.index(p["quote"])
        at=a+1
        for line in lines[a:b]:
            if line and not line.startswith((">","#")):
                if pos<len(line):break
                pos-=len(line)+1
            at+=1
        k=p["kind"]
        m=p["unit"]
        comp=k in ("gt","ge","lt","le")
        t={"EUR":"money","percent_points":"decimal"}.get(m,"integer")
        inputs=[] if k=="fixed" else [field("measure" if comp else "eligible_amount",t,m)]
        inputs.append(field("conditions_met","boolean","bool"))
        outputs=[field("meets_threshold","boolean","bool") if comp else field("amount","money","EUR")]
        tag=batch.upper()+p["name"]
        u=dict(id=f"F300-{50*'abcdef'.index(batch)+i:03d}",unit=r["unit"],norm=r["norm"],article=r["article"],
               tax_year=2026,territory=n.get("ccaa") or (r["source"].split("/")[3] if r["norm"].startswith("CCAA_") else "estatal"),
               source=r["source"],source_sha256=n["sha256"],version=n["commit"],lines=[a,b],clause_line=at,title=r["title"],
               module="Batch_"+tag.lower(),scope="Batch"+tag,inputs=inputs,outputs=outputs,scope_es=p["scope_es"],
               rounding="none" if comp else "EUR 0.01 half up once")
        units.append(u)
        meta="declaration scope "+u["scope"]+":\n"+"".join(f"  {role} {f['name']} content {f['type']}\n" for role,fields in (("input",inputs),("output",outputs)) for f in fields)
        plans.append(dict(id=u["id"],catala_metadata=meta,catala_metadata_sha256=sha(meta.encode()),
                          boundary_thresholds=[p["value"]] if comp or k=="cap" else [],
                          edge_classes_strict=True,edge_classes=["zero","outside","boundary" if comp or k=="cap" else "positive"]))
    assert len(set(u["unit"] for u in units))==len(set(u["module"] for u in units))==50
    path=root/f"public_{batch}.json"
    save(path,dict(year=2026,base="b59d3332",contract="Una cláusula por artículo. conditions_met acredita todos los demás presupuestos del supuesto seleccionado. Si es falso devolver cero o false. Magnitudes no negativas. measure en unidades indicadas, puntos porcentuales sobre 100. eligible_amount es el importe al que aplicar el porcentaje o límite descrito, sin otros topes, ajustes ni liquidación. Prestaciones por su unidad de devengo. No se resuelven vigencia individual ni excepciones ajenas a la cláusula.",units=units))
    save(root/f"freeze_{batch}.json",dict(public_sha256=sha(path.read_bytes()),planner_sha256=sha((root/f"{batch}.json").read_bytes()),tickets=plans))
    print(batch,sha(path.read_bytes()))
if __name__=="__main__":
    index=root/"index.json"
    rows=read(index) if index.exists() else {}
    for batch in sys.argv[1:]:
        for p in read(root/f"{batch}.json"):
            key=str(p["index"])
            if key not in rows:
                r=read("/tmp/q300/rows.json")[int(key)]
                rows[key]={k:v for k,v in r.items() if k not in ("body","family")}
        freeze(batch,rows)
    save(index,rows)
