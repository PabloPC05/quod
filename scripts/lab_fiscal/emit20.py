"""Reproduce the initial hybrid and reviewed variants without rerunning Luna."""
import sys
from raw20 import read
from grammar20 import *
def render(u,impl):
    name=u["scope"]
    if isinstance(impl,str):
        # Untrusted output can only be plain scope code inside a single Catala block.
        if "`" in impl or re.search(r"^\s*>\s*[A-Za-z]",impl,re.M):raise ValueError(u["id"])
        return impl.strip()
    if set(impl)!={f["name"] for f in u["outputs"]}:raise ValueError(name)
    lines=["scope "+name+":"]
    for key,val in impl.items():
        if isinstance(val,str):lines.append(f"  definition {key} equals {val}")
        else:
            base,guard,result=val
            lines.extend([f"  label ordinary_{key}",f"  definition {key} equals {base}",
                          f"  exception ordinary_{key}",f"  definition {key} under condition {guard}",f"  consequence equals {result}"])
    return "\n".join(lines)
def emit(mode):
    rows=[json.loads(line) for line in (root/"first.jsonl").read_text().splitlines()]
    frozen=read(root/"freeze.json")
    if digest((root/"public.json").read_bytes())!=frozen["public_sha256"]:raise ValueError("contracts")
    paths=[]
    target=Path("src/full20/2026")
    target.mkdir(exist_ok=True,parents=True)
    for (u,t),r,f in zip(contracts(),rows,frozen["tickets"],strict=True):
        if r["id"]!=u["id"] or f["id"]!=u["id"] or digest(t.encode())!=f["article_and_dependencies_sha256"]:raise ValueError(r["id"])
        raw=text(u)
        try:
            if mode=="luna":raise ValueError("luna")
            impl=grammar(raw,t)
            method="regex"
        except ValueError:
            impl=r.get("answer","")
            method="luna"
        if mode=="review":
            from reviewed20 import review
            impl=review(u,raw,t,impl)
        name=u["module"]
        code=render(u,impl)
        legal=re.sub("^> ","    > ",raw,flags=re.M)
        source=f"> Module {name}\n\n# {u['id']}\n\n{legal}\n\n```catala-metadata\n{metadata(u)}\n```\n\n```catala\n{code}\n```\n"
        path=target/(name.lower()+".catala_en.md")
        path.write_text(source)
        paths.append(f"{u['id']} {digest(path.read_bytes())} {path}")
        print(u["id"],method)
    (root/f"{mode}.txt").write_text("\n".join(paths)+"\n")
if __name__=="__main__":emit(sys.argv[1])
