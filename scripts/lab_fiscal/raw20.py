"""Generate once per full-text record, without examples or preset legal parameters."""
import json,sys,time,subprocess
from pathlib import Path
from hashlib import sha256
from draft import JS
root=Path("docs/full20")
def digest(data):
    return sha256(data).hexdigest()
def read(p):
    return json.loads(p.read_text())
def text(u):
    data=Path(u["source"]).read_bytes()
    if digest(data)!=u["source_sha256"]:raise ValueError(u["unit"])
    a,b=u["lines"]
    return "\n".join(data.decode().splitlines()[a-1:b]).rstrip()
def metadata(u):
    return "declaration scope "+u["scope"]+":\n"+"".join(
        f"  {k} {f['name']} content {f['type']}\n" for k in ("input","output") for f in u[k+"s"])
def contracts():
    rows=read(root/"articles.json")
    for record,u in zip(rows,read(root/"public.json")["units"],strict=True):
        if any(u[k]!=v for k,v in record.items()):raise ValueError(record["unit"])
        deps=read(root/"deps.json").get(u["id"],[])
        yield u,text(u)+"".join("\n\nDependencia íntegra "+dep["source"]+"\n"+text(dep) for dep in deps)
prompt="""Formaliza el artículo íntegro vigente en el ejercicio indicado. Devuelve exclusivamente el bloque de implementación Catala 1.3.2 en inglés, sin Markdown. Empieza por scope Nombre: y usa definition nombre equals expresión. Define todas las salidas. No introduzcas inputs o variables internas ni supongas resueltos los requisitos. Usa label y exception para las excepciones. Extrae del texto todas las magnitudes y respeta las unidades. Usa decimal para las operaciones compuestas, con una sola conversión final a money. Catala usa $ para dinero, punto decimal, decimal of para conversiones y = para igualdad. Si una remisión no está disponible no la inventes. Indica omisiones como comentarios #. Sin pruebas ni explicaciones adicionales.
"""
def run(u,article):
    body=prompt+json.dumps({k:v for k,v in u.items() if k not in ("source_sha256","version","lines")},ensure_ascii=False)+"\n"+metadata(u)+"\n"+article
    start=time.perf_counter()
    try:
        r=json.loads(subprocess.check_output(["node","--input-type=module","-e",JS],cwd=Path.home()/"quod-loop",input=body,text=True,timeout=145))
    except (ValueError,subprocess.SubprocessError) as err:
        r=dict(error=type(err).__name__)
    return dict(id=u["id"],prompt_sha256=digest(body.encode()),seconds=round(time.perf_counter()-start,3),**r)
if __name__=="__main__":
    path=root/"first.jsonl"
    with path.open("x") as f:
        for u,article in contracts():
            r=run(u,article)
            print(json.dumps(r,ensure_ascii=False),file=f,flush=True)
            print(u["id"],r["seconds"],r.get("usage"),r.get("error"),flush=True)
