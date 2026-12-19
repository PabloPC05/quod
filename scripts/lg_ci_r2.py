#!/usr/bin/env python3
"""Alcance de la línea LG19: qué ficheros puede tocar un cambio de la línea en la CI.

La CI aislada de la línea (`.github/workflows/legalize.yml`) corre sin Nix, sin Catala, sin red y
sin permisos de escritura, y su promesa es que la línea **solo toca lo suyo**: `scripts/lg_*.py`,
sus tests, su documentación y su propio workflow. Hasta la ronda 2 esa promesa se sostenía con un
`grep -vE` escrito a mano dentro del YAML, y la lista de patrones se quedaba corta: rechazaba los
propios ficheros de la ronda (`scripts/check_repo.py`, `tests/normative/test_lg_ci_r2.py`,
`docs/lg_ci_r2.md`) y cualquier nombre con dígitos o guion bajo (`lg_ci_r2.py`). Aquí la lista es
**una sola** y el YAML la consume: un patrón que falte se corrige en este fichero, y su test lo
cubre, en vez de en dos sitios a la vez.

La lista blanca
---------------
| Patrón | Qué cubre |
| :--- | :--- |
| `scripts/lg_<nombre>.py` | módulos y herramientas de la línea (`lg_monitor.py` … `lg_ci_r2.py`) |
| `tests/normative/test_lg_<nombre>.py` | tests de la línea, uno por módulo |
| `docs/lg_<nombre>.md` | documentación de la línea, una por módulo |
| `docs/ADR/056-linea-lg19-grafo-de-citas-y-remisiones.md` | el ADR de la línea (ruta exacta) |
| `scripts/check_repo.py` | la puerta compartida que engancha los controles LG19 (ruta exacta) |
| `tests/normative/test_normative_impact.py` | la suite normativa que ejecuta esta CI (ruta exacta) |
| `.github/workflows/legalize.yml` | este workflow (ruta exacta) |

`<nombre>` admite letras, dígitos y guion bajo (`[a-z0-9_]+`): `lg_ci_r2.py` es de la línea y
`lg_Monitor.py` no. Las tres rutas exactas son las únicas que no siguen el patrón de familia, y
están aquí porque la ronda 2 las necesita y porque esta CI las ejecuta. Cualquier otra cosa de
`scripts/` (`clerk_slot.sh`, `normative_impact.py`, `wire_wave2.py`), de `docs/`, de `tests/` o de
`.github/` sigue siendo ajena.

Lo que **no** es de la línea
----------------------------
- `sources/` y `src/`: la línea no escribe en las fuentes fijadas ni en los módulos Catala. Se
  rechaza con ese motivo explícito, no con un «inesperado» genérico.
- `clerk.toml`, `docs/COVERAGE.md`, `docs/WAVE*_BACKLOG.json`, `docs/ticket_reports/`,
  `scripts/normative_impact.py` y `.github/workflows/ci.yml`: son compartidos con el resto del
  repositorio y su puerta es `ci.yml`, no esta.
- Rutas absolutas, con un tramo `..`, con barra invertida o con `:`: no salen de
  `git diff --name-only`, así que si aparecen el paso que alimenta esto está mal y se rechazan.

Uso
---
```bash
# Lo que hace la CI: el diff contra la base, una ruta por línea.
git diff --name-only "origin/main...HEAD" | python3 scripts/lg_ci_r2.py scope

# Con un fichero ya volcado, y el informe en JSON.
python3 scripts/lg_ci_r2.py scope --from-file /tmp/lg19-alcance.txt --json

# El veredicto sobre la simulación del flujo (reforma → impacto → tickets).
python3 scripts/lg_ci_r2.py gate --report _target/lg19/simulacion.json [--strict]
```

Códigos de salida: `0` todo en regla; `1` algún fichero ajeno (o el flujo no acredita nada);
`2` error de uso. Sin rutas (un diff vacío) `scope` sale `0` y lo dice: el filtro `paths:` del
workflow ya garantiza que la línea se dispare solo por sus ficheros, así que un diff vacío no
acredita nada y tampoco rompe nada.

Por qué el veredicto del flujo vive aquí y no en `--strict` del integrador
----------------------------------------------------------------------
`lg_integracion.py simulate --strict` sale `1` si hay **cualquier** hallazgo de evidencia, y la
simulación corre en modo `estructural`: por construcción ninguna evidencia puede verificar contra
`sources/MANIFEST.json` (`ok` siempre vale `0`), así que `--strict` sale rojo siempre y no distingue
«el flujo no dejó traza» de «la traza es una nota en prosa». `gate` mira lo que la simulación sí
puede acreditar y con la severidad que el contrato de la línea ya declara: estado (`completo`),
etapas ejecutadas, tareas de verdad en la cola temporal y que el informe **traiga** su validación de
evidencias. Un evento sin ninguna evidencia se avisa —el contrato del evento admite `evidence: []`
y lo avisa—, y sigue siendo un pendiente que se ve en el informe, no un rojo que tape los demás.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Iterable, Sequence

SCHEMA = "quod.lg19.alcance/1"
GATE_SCHEMA = "quod.lg19.veredicto/1"

#: El nombre de familia de la línea: letras minúsculas, dígitos y guion bajo.
NAME = r"[a-z0-9_]+"

#: Ficheros de la línea, con el motivo por el que se aceptan. Es la lista única: el workflow no
#: repite patrones y `tests/normative/test_lg_ci_r2.py` la prueba familia por familia.
ALLOWED: tuple[tuple[str, str], ...] = (
    (rf"scripts/lg_{NAME}\.py", "módulo o herramienta de la línea"),
    (rf"tests/normative/test_lg_{NAME}\.py", "tests de la línea"),
    (rf"docs/lg_{NAME}\.md", "documentación de la línea"),
    (
        r"docs/ADR/056-linea-lg19-grafo-de-citas-y-remisiones\.md",
        "ADR de la línea",
    ),
    (
        r"scripts/check_repo\.py",
        "puerta compartida que engancha los controles LG19",
    ),
    (
        r"tests/normative/test_normative_impact\.py",
        "suite normativa que ejecuta esta CI",
    ),
    (r"\.github/workflows/legalize\.yml", "este workflow"),
)

ALLOWED_RE: tuple[tuple[re.Pattern[str], str], ...] = tuple(
    (re.compile(rf"^{pattern}$"), motivo) for pattern, motivo in ALLOWED
)

#: Familias que la línea tiene prohibidas por mandato, con su motivo. Se miran antes que la lista
#: blanca para que el mensaje diga lo que de verdad ha pasado.
FORBIDDEN: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"^sources/"), "la línea LG19 no escribe en sources/ (fuentes fijadas)"),
    (re.compile(r"^src/"), "la línea LG19 no escribe en src/ (módulos Catala)"),
    (re.compile(r"^_target/"), "es salida derivada y ya está ignorada por git"),
    (
        re.compile(rf"^scripts/lg_inv_{NAME}\.py$"),
        "es de la línea INV19 (inventario): su alcance se decide con `--line inv19`",
    ),
    (
        re.compile(rf"^tests/normative/test_lg_inv_{NAME}\.py$"),
        "es de la línea INV19 (inventario): su alcance se decide con `--line inv19`",
    ),
    (
        re.compile(rf"^docs/lg_inv_{NAME}\.md$"),
        "es de la línea INV19 (inventario): su alcance se decide con `--line inv19`",
    ),
)

#: La ronda INV19 (inventario por precepto y apartado) usa la misma puerta con su propia lista: el
#: decisor es uno, las familias de cada línea no se mezclan. Se mide contra la base de la ronda
#: (`feat/lg19-r2-revision`), así que la herencia de LG19 no aparece como cambio ajeno.
ALLOWED_INV19: tuple[tuple[str, str], ...] = (
    (rf"scripts/lg_inv_{NAME}\.py", "integrador de la línea INV19"),
    (rf"scripts/inv_{NAME}\.py", "componente de la línea INV19"),
    (rf"tests/normative/test_lg_inv_{NAME}\.py", "tests de la línea INV19"),
    (rf"tests/normative/test_inv_{NAME}\.py", "tests de la línea INV19"),
    (rf"docs/lg_inv_{NAME}\.md", "documentación de la línea INV19"),
    (rf"docs/inv19_{NAME}\.md", "documentación de la línea INV19"),
    (r"docs/ADR/\d{3}-linea-inv19-[a-z0-9-]+\.md", "ADR de la línea INV19"),
    (r"scripts/lg_ci_r2\.py", "alcance compartido de la CI de la línea"),
    (
        r"scripts/normative_impact\.py",
        "núcleo normativo compartido: identificador de artículos compuestos (art-684-2) y calificativos",
    ),
    (
        r"scripts/check_repo\.py",
        "puerta estática compartida: excluye los `lg_inv_*` de las etapas de LG19; el resto sigue igual",
    ),
    (r"\.github/workflows/inv19\.yml", "este workflow"),
)

ALLOWED_RE_INV19: tuple[tuple[re.Pattern[str], str], ...] = tuple(
    (re.compile(rf"^{pattern}$"), motivo) for pattern, motivo in ALLOWED_INV19
)

FORBIDDEN_INV19: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"^sources/"), "la línea INV19 no escribe en sources/ (fuentes fijadas)"),
    (re.compile(r"^src/"), "la línea INV19 no escribe en src/ (módulos Catala)"),
    (re.compile(r"^_target/"), "es salida derivada y ya está ignorada por git"),
)

#: Las dos líneas, con lo que cada una acepta, lo que prohíbe y cómo se llama en los mensajes.
LINES: dict[str, dict[str, object]] = {
    "lg19": {
        "allowed": ALLOWED_RE,
        "forbidden": FORBIDDEN,
        "label": "LG19",
        "families": ("scripts/lg_*.py", "tests/normative/test_lg_*.py", "docs/lg_*.md"),
    },
    "inv19": {
        "allowed": ALLOWED_RE_INV19,
        "forbidden": FORBIDDEN_INV19,
        "label": "INV19",
        "families": (
            "scripts/lg_inv_*.py o scripts/inv_*.py",
            "tests/normative/test_lg_inv_*.py o test_inv_*.py",
            "docs/lg_inv_*.md o docs/inv19_*.md",
        ),
    },
}
DEFAULT_LINE = "lg19"


def line_config(line: str) -> dict[str, object]:
    """La configuración de una línea; un nombre desconocido es un error de uso."""

    if line not in LINES:
        raise UsageError(f"línea desconocida `{line}`: las hay {', '.join(sorted(LINES))}")
    return LINES[line]

EXIT_OK = 0
EXIT_AJENO = 1
EXIT_FALLO = 1
EXIT_USO = 2

#: Lo que un informe de flujo tiene que traer para poder acreditar algo.
FLOW_REQUIRED: tuple[str, ...] = (
    "estado",
    "etapas",
    "resumen",
    "evidencia",
    "cola_artefactos",
    "pendientes",
)
#: Lo que la validación de evidencias tiene que traer para que el veredicto no sea a ciegas.
EVIDENCE_REQUIRED: tuple[str, ...] = ("modo", "totales", "findings", "eventos_sin_evidencia")
#: El único estado de etapa que acredita que la etapa se ejecutó.
STAGE_EJECUTADA = "ejecutada"


class UsageError(Exception):
    """Error de uso de la CLI: se informa y se sale con 2."""


def normalize(path: str) -> str:
    """La ruta tal y como la compara la lista: sin espacios y sin el `./` de delante."""
    candidate = path.strip()
    while candidate.startswith("./"):
        candidate = candidate[2:]
    return candidate


def suspicious(path: str) -> str | None:
    """Una ruta que `git diff --name-only` no puede producir, con el motivo."""
    if path.startswith("/"):
        return "ruta absoluta: el diff de git es relativo a la raíz del repo"
    if "\\" in path:
        return "ruta con barra invertida"
    if ":" in path:
        return "ruta con `:`"
    if ".." in path.split("/"):
        return "ruta con un tramo `..`"
    return None


def allowed(path: str, line: str = DEFAULT_LINE) -> bool:
    """¿La ruta es de la línea pedida?

    Las familias prohibidas se miran **antes** que la lista blanca: si no, un patrón blanco ancho
    (`docs/lg_*.md`) ampararía un fichero de la otra línea (`docs/lg_inv_*.md`) y el recibo diría
    «dentro» sin pasar nunca por el motivo del rechazo.
    """

    config = line_config(line)
    candidate = normalize(path)
    if suspicious(candidate) is not None:
        return False
    if any(pattern.match(candidate) for pattern, _motivo in config["forbidden"]):  # type: ignore[union-attr]
        return False
    return any(
        pattern.match(candidate) for pattern, _motivo in config["allowed"]  # type: ignore[union-attr]
    )


def motif(path: str, line: str = DEFAULT_LINE) -> str:
    """Por qué se rechaza una ruta. Cadena vacía si la ruta sí es de la línea pedida."""
    config = line_config(line)
    candidate = normalize(path)
    if not candidate:
        return "ruta vacía"
    odd = suspicious(candidate)
    if odd is not None:
        return odd
    for pattern, motivo in config["forbidden"]:  # type: ignore[union-attr]
        if pattern.match(candidate):
            return motivo
    if allowed(candidate, line):
        return ""
    label = config["label"]
    scripts, tests, docs = config["families"]  # type: ignore[misc]
    if candidate.startswith("scripts/"):
        if line == DEFAULT_LINE:
            return "no es un `scripts/lg_*.py` de la línea (los scripts compartidos son de `ci.yml`)"
        return f"no es un {scripts} de la línea (los scripts compartidos son de `ci.yml`)"
    if candidate.startswith("tests/"):
        return f"no es un `{tests}` de la línea"
    if candidate.startswith("docs/"):
        return f"no es un {docs} de la línea"
    if candidate.startswith(".github/"):
        return "no es el workflow de la línea"
    return f"no es un fichero de la línea {label}"


def receipt(paths: Iterable[str], line: str = DEFAULT_LINE) -> dict[str, object]:
    """Informe del alcance: cuántos ficheros pasan y cuáles no, con su motivo."""
    config = line_config(line)
    seen: list[str] = []
    for raw in paths:
        candidate = normalize(raw)
        if not candidate or candidate in seen:
            continue
        seen.append(candidate)
    inside = [path for path in seen if allowed(path, line)]
    outside = [
        {"ruta": path, "motivo": motif(path, line)} for path in seen if not allowed(path, line)
    ]
    return {
        "schema": SCHEMA,
        "linea": config["label"],
        "aceptados": len(inside),
        "ficheros": inside,
        "inesperados": outside,
        "total": len(seen),
        "ok": not outside,
    }


def read_paths(source: Path | None) -> list[str]:
    """Lee las rutas de un fichero, o de la entrada estándar. Una por línea."""
    if source is None or str(source) == "-":
        return sys.stdin.read().splitlines()
    return source.read_text(encoding="utf-8").splitlines()


def render(report: dict[str, object]) -> str:
    """El informe en texto: una línea por fichero ajeno, y el recuento al final."""
    outside = report["inesperados"]
    label = report.get("linea") or "LG19"
    lines = [f"AJENO - {row['ruta']}: {row['motivo']}" for row in outside]
    if report["ok"]:
        lines.append(
            f"alcance {label} OK: los {report['aceptados']} fichero(s) del cambio son de la línea"
        )
    else:
        lines.append(
            f"alcance {label} rechazado: {len(outside)} de {report['total']} fichero(s) del cambio"
            " no son de la línea"
        )
    return "\n".join(lines)


def cmd_scope(args: argparse.Namespace) -> int:
    if args.from_file is not None and not Path(args.from_file).exists():
        raise UsageError(f"{args.from_file}: no existe")
    report = receipt(read_paths(args.from_file), args.line)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render(report))
    return EXIT_OK if report["ok"] else EXIT_AJENO


def flow_tasks(report: dict[str, object]) -> int:
    """Tareas que el informe dice tener en la cola temporal, contadas en disco."""
    total = 0
    for row in report.get("cola_artefactos") or []:
        if isinstance(row, dict) and isinstance(row.get("tareas"), int):
            total += row["tareas"]
    return total


def flow_problems(report: object, *, strict: bool) -> tuple[list[str], list[str]]:
    """Errores y avisos del informe del flujo: (errores, avisos).

    `strict` es el contexto de la integración final y de las PR: un flujo que no cierra —`incompleto`,
    `sin_reforma` o `sin_trazabilidad`— deja de ser un aviso y pasa a ser un fallo. Un flujo
    `fallido`, un flujo `completo` sin tareas en la cola y un informe sin validación de evidencias son
    fallo siempre: en esos casos el informe no acredita que la línea funcione ni que haya traza que
    revisar. `estado` ya resume lo de las etapas —una etapa `ausente`, `fallo`, `salida_invalida` o
    `no_ejecutada` deja el flujo en `incompleto` o `fallido`—, así que la severidad se decide una sola
    vez y no dos.

    `sin_reforma` y `sin_trazabilidad` los publica `lg_integracion.py` desde la segunda ronda: el
    primero dice que el corpus no declara ningún cambio entre instantáneas y el segundo que hay
    reforma pero la cadena no llega a una tarea en la cola. No son un estado sin clasificar —eso es lo
    que este módulo castiga— sino un flujo que **no cierra**, y por eso se juzgan como `incompleto`:
    aviso fuera del contexto estricto y fallo dentro.
    """
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(report, dict):
        return ["el informe del flujo no es un objeto JSON: no acredita nada"], warnings
    missing = [key for key in FLOW_REQUIRED if key not in report]
    if missing:
        return [
            f"el informe del flujo no trae {', '.join(missing)}: sin eso no acredita nada"
        ], warnings

    estado = report["estado"]
    if estado == "fallido":
        errors.append("el flujo LG19 está fallido: una etapa reventó o devolvió eventos inválidos")
    elif estado == "incompleto":
        pendientes = ", ".join(str(item) for item in report["pendientes"]) or "—"
        message = f"el flujo LG19 está incompleto: faltan {pendientes}"
        (errors if strict else warnings).append(message)
    elif estado in ("sin_reforma", "sin_trazabilidad"):
        if estado == "sin_reforma":
            message = (
                "el flujo LG19 no tiene reforma que trazar: el corpus no declara ningún cambio"
                " entre las dos instantáneas"
            )
        else:
            message = (
                "el flujo LG19 no cierra la traza: hay reforma, pero no llega a una tarea en la"
                " cola (falta el ticket o la tarea que la corrige)"
            )
        (errors if strict else warnings).append(message)
    elif estado != "completo":
        errors.append(f"el flujo LG19 declara un estado desconocido: {estado!r}")

    if estado == "completo" and flow_tasks(report) == 0:
        errors.append(
            "el flujo terminó completo pero no dejó ni una tarea en la cola temporal: "
            "no hay nada que encolar ni que revisar"
        )

    evidencia = report["evidencia"]
    if not isinstance(evidencia, dict):
        errors.append(
            "el informe no trae la validación de evidencias: un flujo sin traza no se declara verde"
        )
        return errors, warnings
    faltan = [key for key in EVIDENCE_REQUIRED if key not in evidencia]
    if faltan:
        errors.append(
            f"la validación de evidencias no trae {', '.join(faltan)}: "
            "un flujo sin traza no se declara verde"
        )
        return errors, warnings
    sin_evidencia = evidencia["eventos_sin_evidencia"]
    if isinstance(sin_evidencia, list) and sin_evidencia:
        first = ", ".join(str(index) for index in sin_evidencia[:10])
        suffix = " …" if len(sin_evidencia) > 10 else ""
        warnings.append(
            f"{len(sin_evidencia)} evento(s) del flujo sin ninguna evidencia: {first}{suffix} "
            "(el contrato del evento admite `evidence: []` y lo avisa; queda como pendiente)"
        )
    return errors, warnings


class _Defaults(dict):
    """`str.format_map` que no revienta cuando falta una cifra del resumen."""

    def __missing__(self, key: str) -> str:
        return "—"


def render_flow(report: dict[str, object]) -> str:
    """Resumen legible del informe del flujo: estado, cifras, evidencia, cola y etapas."""
    resumen = report.get("resumen") or {}
    evidencia = report.get("evidencia") or {}
    totales = ", ".join(
        f"{status}={count}" for status, count in (evidencia.get("totales") or {}).items() if count
    )
    sin_evidencia = evidencia.get("eventos_sin_evidencia") or []
    lines = [
        f"estado: {report.get('estado')}",
        "reforma: {reforma} · impacto: {impacto} · tickets: {tickets} · revisión: {revision} · "
        "eventos: {eventos}".format_map(_Defaults(resumen)),
        f"evidencia: modo={evidencia.get('modo')} · {totales or '—'} · "
        f"sin evidencia={len(sin_evidencia)}",
        f"cola del flujo: {report.get('queue_dir')} "
        f"({len(report.get('cola_ficheros') or [])} fichero(s), {flow_tasks(report)} tarea(s))",
    ]
    for stage in report.get("etapas") or []:
        if not isinstance(stage, dict):
            continue
        lines.append(
            f"  {str(stage.get('kind')):>9}  {stage.get('status')}  "
            f"in={stage.get('entrada')} out={stage.get('salida')}"
        )
    stages = [stage for stage in report.get("etapas") or [] if isinstance(stage, dict)]
    missing = [str(stage.get("kind")) for stage in stages if stage.get("status") != STAGE_EJECUTADA]
    if missing:
        lines.append(f"etapas sin ejecutar: {', '.join(missing)}")
    return "\n".join(lines)


def cmd_gate(args: argparse.Namespace) -> int:
    path = Path(args.report)
    if not path.is_file():
        raise UsageError(f"{path}: no existe el informe del flujo")
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise UsageError(f"{path}: {exc}")
    errors, warnings = flow_problems(report, strict=args.strict)
    if args.json:
        print(
            json.dumps(
                {
                    "schema": GATE_SCHEMA,
                    "estricto": args.strict,
                    "ok": not errors,
                    "errores": errors,
                    "avisos": warnings,
                    "flujo": report if isinstance(report, dict) else None,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        if isinstance(report, dict):
            print(render_flow(report))
        for warning in warnings:
            print(f"AVISO - {warning}")
        for error in errors:
            print(f"ERROR - {error}", file=sys.stderr)
    return EXIT_OK if not errors else EXIT_FALLO


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_ci_r2.py",
        description="Alcance de los cambios de la línea LG19 en su CI aislada.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    scope = subparsers.add_parser("scope", help="¿son de la línea todos estos ficheros?")
    scope.add_argument(
        "--from-file",
        type=Path,
        default=None,
        help="fichero con una ruta por línea (por defecto, la entrada estándar; `-` es stdin)",
    )
    scope.add_argument(
        "--line",
        choices=tuple(sorted(LINES)),
        default=DEFAULT_LINE,
        help="línea cuyo alcance se comprueba: lg19 (por defecto) o inv19",
    )
    scope.add_argument("--json", action="store_true", help="informe en JSON")
    scope.set_defaults(func=cmd_scope)

    gate = subparsers.add_parser(
        "gate", help="veredicto sobre el informe de `lg_integracion.py simulate` o `pipeline`"
    )
    gate.add_argument("--report", type=Path, required=True, help="informe JSON del flujo")
    gate.add_argument(
        "--strict",
        action="store_true",
        help="un flujo incompleto es un fallo (integración final y PR), no un aviso",
    )
    gate.add_argument("--json", action="store_true", help="veredicto en JSON")
    gate.set_defaults(func=cmd_gate)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except UsageError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USO


if __name__ == "__main__":
    raise SystemExit(main())
