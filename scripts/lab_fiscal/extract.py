"""Comparación de extracción literal. Ejecutar desde la raíz."""
import argparse
import hashlib
import json
import re
import subprocess
import time
import urllib.request
from pathlib import Path

# Referencias fijadas antes de consultar los modelos. Dos conjuntos de enteros por pasaje.
CASES = {
    "NA62.6": ("NAVARRA", 2310, 2314, [15], [600]),
    "NA62.8": ("NAVARRA", 2318, 2322, [15], [600]),
    "NA62.9c": ("NAVARRA", 2392, 2402, [65, 75], []),
    "NA64.1": ("NAVARRA", 2620, 2624, [25], []),
    "BI77": ("BIZKAIA", 2209, 2211, [], [1615]),
    "BI78": ("BIZKAIA", 2215, 2219, [], []),
    "BI93": ("BIZKAIA", 2838, 2846, [20], []),
}
PROMPT = """Extrae todos los porcentajes explícitos (incluye «por 100») y todos los importes explícitos en euros del texto. No infieras cifras. Ignora años, edades, artículos y referencias. Responde solo un objeto JSON con claves "porcentajes" y "euros", ambas listas de enteros distintos en orden creciente, sin separadores de miles. Usa [] si no hay valores.

"""


def source(region):
    norms = json.loads(Path("sources/MANIFEST.json").read_text())["norms"]
    norm, = [n for n in norms if n["id"] == (region if region == "IP_19_1991" else "CCAA_" + region) and n["tax_year"] == 2026]
    data = Path(norm["local_path"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != norm["sha256"]:
        raise ValueError(norm["id"])
    return norm, data.decode().splitlines()


def regex(text):
    def numbers(unit):
        values = re.findall(r"(?<![\d.,])(\d+(?:\.\d{3})*)\s*" + unit, text)
        return sorted({int(x.replace(".", "")) for x in values})
    return dict(porcentajes=numbers(r"(?:por\s+100\b|%)"), euros=numbers(r"euros?\b"))


def ask(model, passage, port, loop, constrained=False, grammar=False):
    prompt = PROMPT + passage
    if model == "regex":
        return regex(passage), {}
    if model == "luna":
        js = """import {requestIsolatedLuna} from './src/luna_transport.ts';
        import {readFileSync} from 'node:fs';
        let usage;
        const answer=await requestIsolatedLuna(readFileSync(0,'utf8'),{onTurn:u=>usage=u});
        console.log(JSON.stringify({answer,usage}));"""
        data = json.loads(subprocess.check_output(["node", "--input-type=module", "-e", js],
                                                  cwd=loop, input=prompt, text=True))
        return json.loads(data["answer"]), data.get("usage")
    payload = dict(messages=[dict(role="user", content=prompt)], temperature=0,
                   seed=13, max_tokens=192)
    if constrained:
        payload["json_schema"] = {
            "type": "object", "additionalProperties": False,
            "required": ["porcentajes", "euros"],
            "properties": {name: {"type": "array", "items": {"type": "integer"}}
                           for name in ("porcentajes", "euros")}}
    endpoint = "v1/chat/completions"
    if grammar:
        endpoint = "completion"
        payload = dict(prompt=prompt+"\nJSON:\n", temperature=0, seed=13, n_predict=192,
                       grammar=r'''root ::= "{\"porcentajes\":" nums ",\"euros\":" nums "}"
nums ::= "[" (number ("," number){0,7})? "]"
number ::= "0" | [1-9] [0-9]{0,8}''')
    request = urllib.request.Request(
        f"http://127.0.0.1:{port}/{endpoint}",
        json.dumps(payload).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as response:
        data = json.load(response)
    if grammar:
        return json.loads(data["content"]), dict(prompt_tokens=data["tokens_evaluated"],
                                                 completion_tokens=data["tokens_predicted"])
    answer = data["choices"][0]["message"]["content"]
    return json.loads(answer), data["usage"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model", choices=["regex", "luna", "ty", "ex"])
    parser.add_argument("--loop", type=Path, default=Path.home() / "quod-loop")
    parser.add_argument("--port", type=int, default=18572)
    parser.add_argument("--schema", action="store_true")
    parser.add_argument("--grammar", action="store_true")
    args = parser.parse_args()
    for key, (region, first, last, rates, amounts) in CASES.items():
        passage = "\n".join(source(region)[1][first-1:last])
        start = time.perf_counter()
        row = dict(model=args.model, case=key, ok=False)
        if args.grammar:
            row["grammar"] = True
        if args.schema:
            row["schema"] = True
        try:
            answer, usage = ask(args.model, passage, args.port, args.loop, args.schema, args.grammar)
            expected = dict(porcentajes=rates, euros=amounts)
            row.update(usage=usage, ok=json.dumps(answer, sort_keys=True) ==
                       json.dumps(expected, sort_keys=True))
        except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
            row["error"] = type(error).__name__
        row["seconds"] = round(time.perf_counter() - start, 7)
        print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
