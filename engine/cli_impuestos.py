"""CLI local para los borradores parciales de docs/OTROS_IMPUESTOS_CLI.md."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from engine import modelos_otros_export as export


def _unique(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"Campo repetido: {key}")
        data[key] = value
    return data


def _compact(report):
    boxes, values = report["boxes"], report["values"]
    model = report["model"]
    if model == "303":
        summary = f'{report["quarter"]}T 27={boxes["27"]} 45={boxes["45"]} 71={boxes["71"]}'
    elif model == "714":
        summary = (f'25={boxes["25"]} 27={boxes["27"]} 55={boxes["55"]} '
                   f'presentar={int(values["ip_filing_obligation"])} ITSGF={values["itsgf_tax_due_cents"]}')
    elif model == "130":
        summary = (f'neto={values["irpf_activity_net_income"]} obligado={int(values["mod130_obliged"])} '
                   f'ingreso={values["mod130_payment"]} 19={boxes["19"] or "-"}')
    else:
        last = {"madrid": "26", "galicia": "32", "andalucia": "152", "state": "44"}[report["region"]]
        summary = (f'{report["region"]} íntegra={values["gross_tax_cents"]} '
                   f'bonif={values["bonification_cents"]} {last}={boxes[last]}')
    return f'{model}/{report["year"]} borrador parcial cént. {summary}'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("command", choices=export.MODELS)
    parser.add_argument("--input", type=Path, required=True, help="Hechos en JSON UTF-8")
    parser.add_argument("--format", choices=("compact", "json"), default="compact")
    parser.add_argument("--out", type=Path, help="Crear un fichero nuevo con el JSON completo")
    parser.add_argument("--confirmar", action="store_true", help="Autorizar la escritura local")
    args = parser.parse_args(argv)
    if args.out and not args.confirmar:
        parser.error("--out requiere --confirmar")
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=_unique)
        report = export.draft(args.command, data)
        if args.out:
            export.write_draft(args.out, report, confirmed=args.confirmar)
    except (OSError, ValueError, RuntimeError, OverflowError) as error:
        parser.error(str(error))
    print(export.canonical_json(report) if args.format == "json" else _compact(report))


if __name__ == "__main__":
    main()
