"""Borrador aislado. Solo escribe texto para revisión, nunca lo ejecuta."""
import argparse
import json
import subprocess
import time
from pathlib import Path
from generate import REGISTRY, validate, digest

INSTRUCTION = """Escribe solo el cuerpo de este scope Catala 1.3.2 en inglés, sin Markdown.
Empieza con scope Nombre: y usa definition campo equals expresión. Define todos los internal y output.
Sintaxis Money.max of ($0, valor), Decimal.min of (1.0, decimal of valor), $1.00 * (base * 10%).
Usa decimal para operaciones compuestas y redondea una vez al final. Respeta las notas del planificador.
Los hechos que la interfaz no admite ya vienen depurados. No añadas inputs, tests ni declaraciones.
"""
JS = """import {requestIsolatedLuna} from './src/luna_transport.ts';
import {readFileSync} from 'node:fs';
let usage;
const answer=await requestIsolatedLuna(readFileSync(0,'utf8'),{onTurn:u=>usage=u});
console.log(JSON.stringify({answer,usage}));"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--loop", type=Path, default=Path.home() / "quod-loop")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=False)
    for item in json.loads(REGISTRY.read_text()):
        if item["ticket"] == "W5-IP-05":
            continue
        t, passages, _ = validate(item)
        prompt = "\n".join([INSTRUCTION, t["catala_metadata"], *t["notes"], *passages])
        start = time.perf_counter()
        data = json.loads(subprocess.check_output(["node", "--input-type=module", "-e", JS],
                                                  cwd=args.loop, input=prompt, text=True))
        answer = data.pop("answer")
        (args.out / (t["id"]+".txt")).write_text(answer)
        print(json.dumps(dict(**data, ticket=t["id"], seconds=time.perf_counter()-start,
                              sha256=digest(answer.encode()))), flush=True)


if __name__ == "__main__":
    main()
