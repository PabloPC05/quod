"""Solo cláusulas fuera de las plantillas. Sin acceso a pruebas ni herramientas."""
import json
import subprocess
import time
from pathlib import Path
from draft import JS
from generate import digest

PUBLIC = Path("docs/fifty/public.json")
PLAN = Path("docs/fifty/plan.json")


def contracts():
    if digest(PUBLIC.read_bytes()) != "ed604c0816e8592578aac6f03bcd931258d226b454e0bcba46753977e168a605":
        raise ValueError("manifiesto")
    if digest(PLAN.read_bytes()) != "9606cf880cb2e060b21d64c63d52737dd73d80b9a6d614c2d25f853d996a7f86":
        raise ValueError("plan")
    manifest = json.loads(Path("sources/MANIFEST.json").read_text())["norms"]
    for u, p in zip(json.loads(PUBLIC.read_text())["units"], json.loads(PLAN.read_text()), strict=True):
        norm, = [n for n in manifest if n["id"] == u["norm"] and n["tax_year"] == 2026]
        data = Path(norm["local_path"]).read_bytes()
        if (u["id"] != p["id"] or digest(data) != norm["sha256"] or norm["sha256"] != u["source_sha256"]
                or u["source"] != norm["local_path"] or not p["edge_classes_strict"]
                or digest(p["catala_metadata"].encode()) != p["catala_metadata_sha256"]):
            raise ValueError(u["id"])
        first, last = u["lines"]
        yield u, p, "\n".join(data.decode().splitlines()[first-1:last]).rstrip()


if __name__ == "__main__":
    for u, p, text in contracts():
        if u["id"] not in {"F50-02", "F50-23", "F50-49", "F50-50"}:
            continue
        prompt = """Responde solo JSON con claves condition, exclusion y waiver. condition es una
expresión booleana positiva de Catala usando solo inputs, and, or, paréntesis, > y literales
decimales con punto. exclusion es el nombre del input booleano de la excepción que anula el
beneficio o null. waiver es el nombre del input que dispensa del requisito de permanencia o null.
No uses not. Para la dispensa incluye el requisito de permanencia en condition, sin la dispensa.
Sin Markdown, sin cálculo de importes.\n""" + p["catala_metadata"] + "\n" + p["notes"] + "\n" + text
        start = time.perf_counter()
        try:
            response = json.loads(subprocess.check_output(
                ["node", "--input-type=module", "-e", JS], input=prompt, text=True,
                cwd=Path.home() / "quod-loop", timeout=145))
            response["answer"] = json.loads(response["answer"])
        except (ValueError, subprocess.SubprocessError) as e:
            response = {"error": type(e).__name__}
        print(json.dumps(dict(id=u["id"], seconds=round(time.perf_counter()-start, 3), **response)), flush=True)
