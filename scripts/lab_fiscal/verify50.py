"""Verifica los candidatos contra los informes públicos sin abrir ni ejecutar la reserva."""
import argparse
import json
from pathlib import Path
import subprocess
from fifty import code, tests
from fifty_luna import contracts, digest

REVISION = "c9d71cb"


def report(root, name):
    return json.loads(subprocess.check_output(
        ["git","-C",str(root),"show",f"{REVISION}:reports/fifty-{name}.json"]))


def verify(root):
    dev = report(root, "development")
    final = report(root, "final")
    if dev["tree"] != final["tree"] or final["evidence"] != "mathematical":
        raise ValueError("La reserva no corresponde al árbol de desarrollo")
    rows = []
    for u,p,source in contracts():
        key = u["id"]
        path = Path("src/fifty/2026") / (u["module"].lower()+".catala_en.md")
        sha = digest(code(u,p,source).encode())
        if dev["source_sha256"][key] != sha:
            raise ValueError(f"{key} difiere de Bench")
        if path.exists() and digest(path.read_bytes()) != sha:
            raise ValueError(f"{key} difiere del fichero instalado")
        article = dev["articles"][key]
        blocked = p["blocked"] or key == "F50-30"
        if article["amount_only_temporal_review"] != blocked:
            raise ValueError(f"Vigencia distinta en {key}")
        if article["cases"] != article["exact"] or not article["cases"]:
            raise ValueError(key)
        rows.append(dict(id=key,unit=u["unit"],module=u["module"],sha256=sha,
                         method="luna_reviewed" if key in {"F50-02","F50-23","F50-49","F50-50"} else "template",
                         coder_cases=sum("#[test]" in line for line in tests(u,p)),
                         development_exact=article["exact"],temporal_review=blocked))
    if len(rows) != len(dev["articles"]) or sum(x["development_exact"] for x in rows) != dev["cases"]:
        raise ValueError("cohorte incompleta")
    if any(b["cases"] != b["exact"] or not b["cases"] for b in final["batches"].values()):
        raise ValueError("reserva")
    return dict(bench_revision=REVISION,tree=final["tree"],development=dev["cases"],
                blind_batches=final["batches"],negative_controls=dev["negative_controls"],articles=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--bench", type=Path, default=Path.home()/"quod-bench")
    print(json.dumps(verify(parser.parse_args().bench),indent=2,ensure_ascii=False))
