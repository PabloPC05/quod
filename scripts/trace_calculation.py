#!/usr/bin/env python3
"""Piloto ejecutable de trazabilidad de un cálculo Catala 1.3.2 (`docs/TRACE_CONTRACT.md`).

Produce, para **un** cálculo ya declarado en el repo (un `#[test]` o un *scope* con entradas), un
registro JSON con lo que el compilador y el intérprete de Catala 1.3.2 declaran de verdad, y con
una separación explícita entre eso y lo que este script deduce por su cuenta.

Capacidades reales del *runtime* que se usan (comprobadas contra el binario, no supuestas):

- ``catala interpret --trace-format=json -t FILE``: traza del intérprete. Cada nodo lleva su
  ``pos`` con ``file``, líneas y **``law_headings``**, que es la referencia legal que el propio
  compilador arrastra desde la prosa del módulo.
- Nodos ``exception`` con ``label`` y ``value``: las reglas y excepciones que el intérprete
  **evaluó**, y si la excepción se activó (``true``) o no (``false``).
- ``catala interpret -F json``: las salidas reales del *scope* ejecutado.
- ``catala exceptions -s S -v V --output-format=json``: el árbol estático de definiciones
  (``label``, regla base y excepciones encadenadas, ``condition_text``) de una variable.

Lo que **no** es traza se marca como tal: cada afirmación del registro lleva ``evidence`` con uno
de ``catala_trace``, ``catala_output``, ``catala_exceptions``, ``repository``, ``backlog``
(hechos leídos de disco o del compilador) o ``inferred`` (deducción de este script, con su
``basis``). Nada de lo inferido se presenta como ejecutado.

Privacidad por defecto: el registro **no** copia importes intermedios, valores de funciones ni
las entradas del caso; solo salidas, identificadores de regla, posiciones y encabezados legales.
Con ``--include-inputs`` las entradas se incluyen enmascaradas por nombre de campo
(`PII_FIELD_PATTERNS`) y con ``--include-pii``, que es una decisión explícita y queda registrada,
se incluyen en claro.

Uso:
    python3 scripts/trace_calculation.py --probe
    python3 scripts/trace_calculation.py \\
        --file src/lirpf/tests/test_minimo_personal.catala_en.md \\
        --scope Test_Art57_Age_0 --out _target/trace/art57_age0.json

Códigos de salida: ``0`` registro escrito y válido; ``1`` error de entorno o de argumentos (falta
``_build/libcatala``, fichero o *scope* inexistente); ``2`` el intérprete falló; ``3`` el registro
no cumple su propio contrato.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Código de salida propio: el intérprete agotó el tiempo y no hay traza que atribuir.
EXIT_TIMEOUT = 4

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (hermano del script, no un paquete)

SCHEMA_ID = "quod.trace_calculation/1"

# Valores de `evidence`: los cuatro primeros son hechos del compilador, el *runtime* o el disco;
# `inferred` es lo único que este script deduce.
EVIDENCE_TRACE = "catala_trace"
EVIDENCE_OUTPUT = "catala_output"
EVIDENCE_EXCEPTIONS = "catala_exceptions"
EVIDENCE_REPOSITORY = "repository"
EVIDENCE_BACKLOG = "backlog"
EVIDENCE_INFERRED = "inferred"
EVIDENCE_VALUES = (
    EVIDENCE_TRACE,
    EVIDENCE_OUTPUT,
    EVIDENCE_EXCEPTIONS,
    EVIDENCE_REPOSITORY,
    EVIDENCE_BACKLOG,
    EVIDENCE_INFERRED,
)

# Nombres de campo que se enmascaran cuando se incluyen entradas. La lista es por subcadena y en
# minúsculas: un campo que case se sustituye por un digest, no por su valor.
PII_FIELD_PATTERNS = (
    "nif",
    "nie",
    "dni",
    "cif",
    "nombre",
    "apellido",
    "name",
    "surname",
    "iban",
    "cuenta",
    "account",
    "domicilio",
    "direccion",
    "address",
    "email",
    "correo",
    "telefono",
    "phone",
    "movil",
    "mobile",
    "birth",
    "nacimiento",
    "sexo",
    "gender",
    "pasaporte",
    "passport",
    "tarjeta",
    "card",
    "matricula",
    "plate",
)

# Nodos de la traza cuyo `value` es un dato del contribuyente o un intermedio de cálculo. En modo
# estricto (el de por defecto) su valor se retiene y solo queda el nombre y la posición. Las
# condiciones no están aquí: un booleano de decisión es lo que hace auditable el cálculo y no
# identifica a nadie.
WITHHELD_VALUE_KINDS = ("local_var", "function_call", "if_branching")

STDLIB_PATH_PREFIXES = ("_build/", "/nix/store/")

ARTICLE_RE = re.compile(r"^Art[íi]culo\s+(\d+)(?!\s*(?:,|a|y|al)\s*\d)")


def digest(text: str) -> str:
    """SHA-256 en hexadecimal de un texto."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def digest_file(path: Path) -> str | None:
    """SHA-256 de un fichero, o `None` si no se puede leer."""
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def relative(path: str | Path, root: Path) -> str:
    """Ruta relativa a `root` en forma POSIX; si está fuera, se deja como absoluta."""
    path = Path(path)
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except (ValueError, OSError):
        return path.as_posix()


def is_stdlib_path(rel_path: str) -> bool:
    """Un nodo de la traza pertenece a la biblioteca estándar, no al repo."""
    return rel_path.startswith(STDLIB_PATH_PREFIXES)


@dataclass
class Options:
    """Decisiones del piloto que no lee de la traza sino del contrato."""

    root: Path = ROOT
    include_intermediate_values: bool = False
    include_inputs: bool = False
    include_pii: bool = False
    include_stdlib: bool = False
    include_stderr: bool = False
    max_static_queries: int = 12


@dataclass
class Case:
    """Caso trazado: fichero, *scope* y procedencia de sus entradas."""

    file: str
    scope: str
    mode: str
    inputs: dict | None = None
    inputs_sha256: str | None = None
    command: list[str] = field(default_factory=list)
    inputs_sha256_command: str | None = None
    exit_code: int = 0
    stderr: str = ""
    raw_trace: str = "deleted"
    has_outputs: bool = True


# --------------------------------------------------------------------------------------------
# Entorno: binario, versión, capacidades y directorios de inclusión.
# --------------------------------------------------------------------------------------------


def find_catala(explicit: str | None) -> str | None:
    """Binario de `catala`: el que se pase, el del entorno o el del PATH."""
    for candidate in (explicit, os.environ.get("CATALA_BIN"), shutil.which("catala")):
        if candidate and Path(candidate).exists():
            return str(candidate)
    return None


def run(cmd: list[str], *, cwd: Path, timeout: float = 300.0) -> subprocess.CompletedProcess:
    """Ejecuta un comando capturando texto, sin heredar `LD_LIBRARY_PATH` del agente."""
    env = {k: v for k, v in os.environ.items() if k != "LD_LIBRARY_PATH"}
    return subprocess.run(
        cmd,
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
        env=env,
    )


def engine_version(catala: str, root: Path) -> str | None:
    """Versión real del binario (`catala --version`)."""
    result = run([catala, "--version"], cwd=root)
    if result.returncode != 0:
        return None
    return result.stdout.strip().splitlines()[0].strip() if result.stdout.strip() else None


def clerk_version(catala: str, root: Path) -> str | None:
    """Versión de `clerk` si acompaña al binario de `catala`."""
    clerk = Path(catala).with_name("clerk")
    if not clerk.exists():
        found = shutil.which("clerk")
        if not found:
            return None
        clerk = Path(found)
    result = run([str(clerk), "--version"], cwd=root)
    if result.returncode != 0:
        return None
    return result.stdout.strip() or None


def help_text(catala: str, subcommand: str, root: Path) -> str:
    """Texto de ayuda de un subcomando (`--help=plain`), o cadena vacía si no existe."""
    result = run([catala, subcommand, "--help=plain"], cwd=root)
    return result.stdout if result.returncode == 0 else ""


def capabilities(catala: str, root: Path) -> dict:
    """Capacidades del binario, leídas de su propia ayuda (no supuestas)."""
    interpret_help = help_text(catala, "interpret", root)
    exceptions_help = help_text(catala, "exceptions", root)

    def has(text: str, option: str) -> bool:
        return option in text

    return {
        "evidence": EVIDENCE_REPOSITORY,
        "source": "catala <subcommand> --help=plain",
        "interpret_trace": has(interpret_help, "--trace"),
        "interpret_trace_json": has(interpret_help, "--trace-format"),
        "interpret_output_json": has(interpret_help, "--output-format"),
        "interpret_input_json": has(interpret_help, "--input"),
        "interpret_whole_program": has(interpret_help, "--whole-program"),
        "interpret_scope": has(interpret_help, "--scope"),
        "exceptions_json": has(exceptions_help, "--output-format"),
        "exceptions_scope": has(exceptions_help, "--scope"),
    }


def include_dirs(root: Path, extra: list[str]) -> list[str]:
    """Directorios con módulos Catala bajo `src/`, deducidos del árbol de ficheros."""
    dirs: set[str] = set()
    for base in (root / "src",):
        if not base.is_dir():
            continue
        for path in base.rglob("*.catala_en.md"):
            dirs.add(path.parent.relative_to(root).as_posix())
    dirs.update(extra)
    return sorted(dirs)


def stdlib_dir(root: Path, explicit: str | None) -> Path | None:
    """Directorio del *runtime* que necesita `catala interpret` (`clerk start` lo prepara)."""
    candidate = Path(explicit) if explicit else root / "_build" / "libcatala"
    if not candidate.is_absolute():
        candidate = root / candidate
    return candidate if candidate.is_dir() else None


# --------------------------------------------------------------------------------------------
# Ejecución: traza real, salidas y árbol estático de excepciones.
# --------------------------------------------------------------------------------------------


def redact_command(cmd: list[str], input_json: str | None) -> tuple[list[str], str | None]:
    """Comando sin el JSON de entradas y huella del JSON retirado.

    `--input` lleva las entradas del contribuyente en la línea de órdenes, así que el registro no
    la publica nunca: se sustituye por una marca y se guarda solo el SHA-256 del payload, que sirve
    para emparejar ejecuciones, **no** para anonimizar nada (un espacio de entradas pequeño se
    enumera por fuerza bruta). El valor de las entradas se publica únicamente con
    `--include-inputs`/`--include-pii`, y por los campos de `case.inputs`, no por el comando.
    """
    if input_json is None:
        return list(cmd), None
    redacted: list[str] = []
    fingerprint: str | None = None
    for part in cmd:
        if part == "--input":
            redacted.append(part)
            continue
        if fingerprint is None and part == input_json:
            redacted.append(f"<redacted:inputs sha256:{digest(part)[:16]}>")
            fingerprint = digest(part)
            continue
        redacted.append(part)
    return redacted, fingerprint


def interpret(
    catala: str,
    case_file: str,
    scope: str,
    *,
    includes: list[str],
    stdlib: Path,
    trace_file: Path,
    root: Path,
    input_json: str | None = None,
) -> tuple[list | None, dict | None, Case]:
    """Corre `catala interpret` con traza JSON y devuelve (traza, salidas, caso).

    La traza se escribe en `trace_file` (el intérprete no admite un fichero con extensión
    `.catala`); las salidas van a la salida estándar en JSON. Un fallo del intérprete deja el
    `Case` con el código y el error, sin traza.
    """
    cmd = [catala, "interpret", "--whole-program", "--stdlib", str(stdlib)]
    for directory in includes:
        cmd += ["-I", directory]
    cmd += ["-s", scope, "-F", "json", "--trace-format=json", "-t", str(trace_file)]
    if input_json is not None:
        cmd += ["--input", input_json]
    cmd.append(case_file)

    trace_data: list | None = None
    outputs: dict | None = None
    case = Case(file=case_file, scope=scope, mode="with_inputs" if input_json else "test_scope")
    case.command, case.inputs_sha256_command = redact_command(cmd, input_json)

    result = run(cmd, cwd=root)
    case.exit_code = result.returncode
    case.has_outputs = False
    case.stderr = (result.stderr or "").strip()
    if trace_file.is_file():
        try:
            trace_data = json.loads(trace_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            trace_data = None
    if result.returncode == 0 and result.stdout.strip():
        try:
            outputs = json.loads(result.stdout.strip().splitlines()[-1])
            case.has_outputs = True
        except json.JSONDecodeError:
            outputs = None
    return trace_data, outputs, case


def exception_tree(
    catala: str,
    module_file: str,
    scope: str,
    variable: str,
    *,
    includes: list[str],
    stdlib: Path,
    root: Path,
) -> dict | None:
    """Árbol estático de definiciones de `scope.variable` (`catala exceptions`).

    `-s` solo admite un *scope* del módulo de nivel superior: en un fichero de tests no existe y
    el compilador falla con código 125, así que se devuelve `None` y el registro recoge el aviso
    en vez de inventarse el árbol.
    """
    cmd = [catala, "exceptions", "--stdlib", str(stdlib)]
    for directory in includes:
        cmd += ["-I", directory]
    cmd += ["-s", scope, "-v", variable, "--output-format=json", module_file]
    result = run(cmd, cwd=root)
    if result.returncode != 0 or not result.stdout.strip():
        return None
    try:
        return json.loads(result.stdout.strip())
    except json.JSONDecodeError:
        return None


# --------------------------------------------------------------------------------------------
# Lectura de la traza.
# --------------------------------------------------------------------------------------------


@dataclass
class Node:
    """Nodo de la traza con el *scope* en el que se ejecutó."""

    kind: str
    name: str | None
    scope: str | None
    entry: dict
    depth: int


def flatten_trace(entries: list, scope: str | None = None, depth: int = 0) -> list[Node]:
    """Recorre la traza en profundidad arrastrando el *scope* en el que vive cada nodo."""
    nodes: list[Node] = []
    for entry in entries or []:
        if not isinstance(entry, dict):
            continue
        element = entry.get("element") or {}
        kind = element.get("kind") or "unknown"
        name = element.get("name")
        if name is None:
            var = element.get("var")
            if isinstance(var, dict):
                name = var.get("name")
        if name is None:
            name = element.get("label")
        if kind in ("scope_call", "sub_scope_call"):
            nodes.append(Node(kind, name, scope, entry, depth))
            nodes.extend(flatten_trace(entry.get("trace") or [], name or scope, depth + 1))
        else:
            nodes.append(Node(kind, name, scope, entry, depth))
            nodes.extend(flatten_trace(entry.get("trace") or [], scope, depth + 1))
    return nodes


def normalize_pos(pos: dict | None, root: Path, *, line_offset: int = 0) -> dict | None:
    """Posición del compilador a forma estable: ruta relativa y línea base 1.

    El JSON de la traza cuenta líneas desde 0 y el de `catala exceptions` desde 1: `line_offset`
    vale 1 para la traza y 0 para el árbol estático, para que el registro tenga una sola
    convención (``position_convention.line_base = 1``).
    """
    if not pos:
        return None
    file = pos.get("file") or pos.get("filename")
    if not file:
        return None
    normalized: dict = {"file": relative(file, root)}
    if "start" in pos:
        normalized["start_line"] = (pos["start"].get("line", 0) or 0) + line_offset
        normalized["start_column"] = (pos["start"].get("character", 0) or 0) + line_offset
        end = pos.get("end") or {}
        normalized["end_line"] = (end.get("line", 0) or 0) + line_offset
        normalized["end_column"] = (end.get("character", 0) or 0) + line_offset
    else:
        normalized["start_line"] = pos.get("start_line")
        normalized["start_column"] = pos.get("start_column")
        normalized["end_line"] = pos.get("end_line")
        normalized["end_column"] = pos.get("end_column")
    headings = pos.get("law_headings")
    if headings:
        normalized["law_headings"] = list(headings)
    return normalized


def headings_of(pos: dict | None) -> list[str]:
    """Encabezados legales que el compilador asocia a una posición."""
    if not pos:
        return []
    return list(pos.get("law_headings") or [])


def article_of(headings: list[str]) -> str | None:
    """Artículo que declara el primer encabezado (`Artículo 57. …` → `57`).

    Un rango («Artículos 56 a 61») no identifica un artículo: no se atribuye a ninguno.
    """
    for heading in headings:
        match = ARTICLE_RE.match(heading.strip())
        if match:
            return match.group(1)
    return None


def withhold_value(node: Node, options: Options) -> bool:
    """Si el valor del nodo se retiene en el registro."""
    if options.include_intermediate_values:
        return False
    element = node.entry.get("element") or {}
    if node.kind in WITHHELD_VALUE_KINDS:
        return True
    if node.kind == "scope_var":
        return not bool(element.get("output"))
    return False


def masked(value: object) -> str:
    """Sustituto estable de un valor personal: digest del valor, sin el valor."""
    return "sha256:" + digest(json.dumps(value, sort_keys=True, ensure_ascii=False, default=str))[:16]


def is_pii_field(name: str) -> bool:
    """Si el nombre de un campo declara un dato personal según `PII_FIELD_PATTERNS`."""
    lowered = name.lower()
    return any(pattern in lowered for pattern in PII_FIELD_PATTERNS)


def mask_inputs(inputs: object, *, policy: str) -> tuple[object, list[str]]:
    """Enmascara recursivamente los campos personales de las entradas.

    Devuelve el valor enmascarado y la lista de campos tocados (con su ruta) para que el registro
    deje constancia de qué se retiró.
    """
    touched: list[str] = []

    def walk(value: object, path: str) -> object:
        if isinstance(value, dict):
            result = {}
            for key, item in value.items():
                child = f"{path}.{key}" if path else str(key)
                if is_pii_field(str(key)):
                    touched.append(child)
                    result[key] = {"masked": masked(item), "type": type(item).__name__}
                else:
                    result[key] = walk(item, child)
            return result
        if isinstance(value, list):
            return [walk(item, f"{path}[{index}]") for index, item in enumerate(value)]
        return value

    return walk(inputs, ""), touched


# --------------------------------------------------------------------------------------------
# Construcción del registro.
# --------------------------------------------------------------------------------------------


def build_engine(catala: str, root: Path) -> dict:
    """Versión, binario y pin del compilador: lo que identifica con qué se trazó."""
    flake_lock = root / "flake.lock"
    catala_nix = root / "nix" / "catala.nix"
    source = {"evidence": EVIDENCE_REPOSITORY}
    source["flake_lock_sha256"] = digest_file(flake_lock)
    source["catala_nix_sha256"] = digest_file(catala_nix)
    if catala_nix.is_file():
        text = catala_nix.read_text(encoding="utf-8")
        version = re.search(r'version \? "([^"]+)"', text)
        source["declared_version"] = version.group(1) if version else None
        owner = re.search(r'owner = "([^"]+)"', text)
        repo = re.search(r'repo = "([^"]+)"', text)
        tag = re.search(r'tag = version', text)
        source["source"] = (
            f"github:{owner.group(1)}/{repo.group(1)}@{source['declared_version']}"
            if owner and repo and tag
            else None
        )
        source_hash = re.search(r'hash = "(sha256-[^"]+)"', text)
        source["source_hash"] = source_hash.group(1) if source_hash else None

    return {
        "name": "catala",
        "version": engine_version(catala, root),
        "version_evidence": f"{EVIDENCE_REPOSITORY}: `catala --version`",
        "clerk_version": clerk_version(catala, root),
        "binary": catala,
        "binary_sha256": digest_file(Path(catala)),
        "source_pin": source,
    }


def build_repository(root: Path) -> dict:
    """Commit, rama y estado del árbol: la mitad reproducible del registro."""

    def git(*args: str) -> str | None:
        result = run(["git", *args], cwd=root, timeout=60)
        return result.stdout.strip() if result.returncode == 0 else None

    return {
        "evidence": EVIDENCE_REPOSITORY,
        "commit": git("rev-parse", "HEAD"),
        "commit_date": git("show", "-s", "--format=%cI", "HEAD"),
        "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "dirty": bool((git("status", "--porcelain") or "").strip()),
        "flake_lock_sha256": digest_file(root / "flake.lock"),
    }


def describe_stderr(case: Case, options: Options) -> dict:
    """Error del intérprete sin volcar su texto salvo petición explícita.

    El mensaje de `catala` en formato gnu cita la regla, pero otras rutas de error repiten valores
    de la entrada («invalid value …»), así que el registro publica **huella y número de líneas** y
    solo incluye el final del texto cuando se pide con `--include-stderr`, nunca en modo estricto y
    nunca sobre un caso fallido: un error con la entrada incrustada no puede salir por defecto.
    La huella identifica el mensaje, no lo anonimiza.
    """
    lines = case.stderr.splitlines() if case.stderr else []
    entry: dict = {"lines": len(lines)}
    if case.stderr:
        entry["sha256"] = digest(case.stderr)
    if options.include_stderr and privacy_mode(options) != "strict" and case.exit_code == 0:
        entry["tail"] = lines[-6:]
        entry["policy"] = "raw_explicit"
    else:
        entry["withheld"] = True
        if options.include_stderr and case.exit_code != 0:
            entry["reason"] = "el caso falló: el mensaje del intérprete no se publica sin depurar a mano"
        elif options.include_stderr:
            entry["reason"] = "modo estricto: el stderr del intérprete no se publica"
        else:
            entry["reason"] = "usa `--include-stderr` para ver el final del mensaje"
    return entry


def build_case(case: Case, options: Options) -> dict:
    """El caso: fichero, *scope*, entradas (según la política de privacidad) y estado."""
    record = {
        "file": case.file,
        "file_sha256": digest_file((options.root / case.file)) if case.file else None,
        "scope": case.scope,
        "mode": case.mode,
        "command": case.command,
        "exit_code": case.exit_code,
        "status": "ok" if case.exit_code == 0 else "error",
        "outputs_parsed": case.has_outputs,
        "raw_trace": case.raw_trace,
    }
    if case.inputs_sha256_command:
        record["command_inputs_redacted"] = True
        record["command_inputs_sha256"] = case.inputs_sha256_command
    if case.stderr:
        record["stderr"] = describe_stderr(case, options)
    if case.inputs is None:
        record["inputs"] = {
            "withheld": True,
            "reason": "el cálculo se ejecuta desde un `#[test]`: sus entradas viven en el fichero del caso",
        }
    elif options.include_inputs:
        value = case.inputs
        touched: list[str] = []
        if not options.include_pii:
            value, touched = mask_inputs(case.inputs, policy="hashed")
        record["inputs"] = {
            "value": value,
            "withheld": False,
            "policy": "raw_explicit" if options.include_pii else "hashed_personal_fields",
            "pii_fields": touched,
        }
    else:
        record["inputs"] = {
            "withheld": True,
            "sha256": case.inputs_sha256,
            "reason": "las entradas no se copian sin `--include-inputs`",
        }
    return record


def build_outputs(nodes: list[Node], outputs: dict | None, root: Path, executed_scope: str) -> list[dict]:
    """Salidas del *scope* ejecutado y de los sub-*scopes* que el intérprete declara como salida.

    La traza describe las salidas de cada *scope* con su posición; ``catala interpret -F json``
    da además el objeto final del *scope* ejecutado. Cuando ambos hablan de la misma variable se
    queda la entrada de la traza, que lleva la referencia legal.
    """
    entries: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for node in nodes:
        element = node.entry.get("element") or {}
        if node.kind != "scope_var" or not element.get("output") or not node.name:
            continue
        key = (node.scope or "", node.name)
        if key in seen:
            continue
        seen.add(key)
        entry = {
            "scope": node.scope,
            "name": node.name,
            "value": node.entry.get("value"),
            "evidence": EVIDENCE_TRACE,
        }
        position = normalize_pos(node.entry.get("pos"), root, line_offset=1)
        if position:
            entry["position"] = position
        entries.append(entry)
    if outputs:
        for name, value in sorted(outputs.items()):
            if (executed_scope, name) in seen:
                continue
            entries.append(
                {
                    "scope": executed_scope,
                    "name": name,
                    "value": value,
                    "evidence": EVIDENCE_OUTPUT,
                }
            )
    return entries


def build_activated_rules(nodes: list[Node], root: Path, options: Options) -> list[dict]:
    """Reglas y excepciones que el intérprete evaluó, con su etiqueta y si se activaron.

    Solo los nodos ``exception`` que llevan `label` identifican una regla legal: los que no la
    llevan son definiciones internas o de la biblioteca estándar y no se presentan como reglas.
    """
    rules: list[dict] = []
    for node in nodes:
        element = node.entry.get("element") or {}
        if node.kind != "exception":
            continue
        label = element.get("label")
        position = normalize_pos(node.entry.get("pos"), root, line_offset=1)
        if position and is_stdlib_path(position["file"]) and not options.include_stdlib:
            continue
        if not label:
            continue
        headings = headings_of(position or {})
        rule = {
            "scope": node.scope,
            "label": label,
            "status": "activated" if node.entry.get("value") is True else "not_activated",
            "evidence": EVIDENCE_TRACE,
        }
        if position:
            rule["position"] = position
        consequence = normalize_pos(element.get("cons_pos"), root, line_offset=1)
        if consequence:
            rule["consequence_position"] = consequence
            rule["law_headings"] = headings_of(consequence) or headings
        if headings:
            rule["law_headings"] = rule.get("law_headings") or headings
        article = article_of(rule.get("law_headings") or [])
        if article:
            rule["article"] = article
        rules.append(rule)
    return rules


def walk_tree(tree: dict, root: Path, parent: str | None = None) -> list[dict]:
    """Aplana el árbol de `catala exceptions` conservando la relación base/excepción."""
    entries: list[dict] = []
    label = tree.get("label")
    for rule in tree.get("rules") or []:
        position = normalize_pos(rule.get("pos"), root, line_offset=0)
        entry = {
            "label": label,
            "kind": "base" if parent is None else "exception",
            "parent_label": parent,
            "evidence": EVIDENCE_EXCEPTIONS,
        }
        if position:
            entry["position"] = position
            if position.get("law_headings"):
                entry["law_headings"] = position["law_headings"]
        if rule.get("condition_text"):
            entry["condition_text"] = rule["condition_text"]
        if rule.get("condition_pos"):
            entry["condition_position"] = normalize_pos(
                rule["condition_pos"], root, line_offset=0
            )
        entries.append(entry)
    for child in tree.get("exceptions") or []:
        entries.extend(walk_tree(child, root, label))
    return entries


def collect_static_rules(
    catala: str,
    nodes: list[Node],
    *,
    includes: list[str],
    stdlib: Path,
    root: Path,
    options: Options,
    warnings: list[str],
) -> list[dict]:
    """Árbol estático de las variables que la traza menciona en módulos del repo.

    Cada consulta compila el módulo, así que se deduplica por (fichero, *scope*, variable) y se
    acota con ``--max-static-queries``.
    """
    queries: list[tuple[str, str, str]] = []
    for node in nodes:
        element = node.entry.get("element") or {}
        if node.kind != "scope_var" or not node.name or not node.scope:
            continue
        # Una entrada no tiene árbol de excepciones y un fichero de tests no es un módulo: el
        # compilador rechaza ambos casos, así que no se le pregunta por ellos.
        if element.get("input") in ("only_input", "input"):
            continue
        declaration = node.entry.get("pos") or {}
        file = declaration.get("file")
        if not file:
            continue
        rel = relative(file, root)
        if is_stdlib_path(rel) or not rel.startswith("src/") or "/tests/" in rel:
            continue
        key = (rel, node.scope, node.name)
        if key not in queries:
            queries.append(key)
    if len(queries) > options.max_static_queries:
        warnings.append(
            f"consultas al árbol estático recortadas de {len(queries)} a "
            f"{options.max_static_queries} (`--max-static-queries`)"
        )
        queries = queries[: options.max_static_queries]

    rules: list[dict] = []
    unavailable: list[str] = []
    for rel, scope, variable in queries:
        tree = exception_tree(
            catala, rel, scope, variable, includes=includes, stdlib=stdlib, root=root
        )
        if tree is None:
            unavailable.append(f"{scope}.{variable}")
            continue
        for child in tree.get("trees") or []:
            for entry in walk_tree(child, root):
                entry["scope"] = scope
                entry["variable"] = variable
                entry["module_file"] = rel
                rules.append(entry)
    if unavailable:
        warnings.append(
            "`catala exceptions` no resuelve estas variables (entradas del scope, o un scope de "
            "un fichero de tests, que el compilador rechaza con código 125): "
            + ", ".join(unavailable)
        )
    return rules


def merge_rule_status(
    available: list[dict], activated: list[dict]
) -> tuple[list[dict], list[str], list[str]]:
    """Marca cada definición disponible con lo que la traza dice de ella.

    Tres estados son hechos del compilador: ``activated`` y ``not_activated`` (el nodo está en la
    traza, con su ``value``) y ``not_observed_in_trace`` (no hay nodo para esa etiqueta, que **no**
    significa que no se aplicara). Dos son deducciones: ``inferred_active_base`` (ninguna excepción
    de la variable se activó, así que el valor sale de su definición base) y ``superseded`` (la
    base no aparece y una excepción de la misma variable sí se activó).

    Devuelve las definiciones enriquecidas, las variables atribuidas a su base y las desplazadas
    por una excepción.
    """
    by_key: dict[tuple[str, str], dict] = {
        (entry.get("scope") or "", entry.get("label") or ""): entry for entry in activated
    }
    variable_of_label = {
        (entry.get("scope") or "", entry.get("label") or ""): entry.get("variable")
        for entry in available
    }
    for entry in available:
        key = (entry.get("scope") or "", entry.get("label") or "")
        match = by_key.get(key)
        if match is not None:
            entry["status"] = match["status"]
            entry["status_evidence"] = EVIDENCE_TRACE
        else:
            entry["status"] = "not_observed_in_trace"
            entry["status_evidence"] = EVIDENCE_TRACE

    fired_by_variable: dict[tuple[str, str], list[str]] = {}
    for entry in activated:
        if entry.get("status") != "activated":
            continue
        key = (entry.get("scope") or "", entry.get("label") or "")
        variable = variable_of_label.get(key)
        if variable:
            fired_by_variable.setdefault((key[0], variable), []).append(entry["label"])

    bases: list[str] = []
    superseded: list[str] = []
    for entry in available:
        if entry.get("kind") != "base" or entry["status"] != "not_observed_in_trace":
            continue
        key = (entry.get("scope"), entry.get("variable"))
        winners = fired_by_variable.get(key)
        if winners:
            entry["status"] = "superseded"
            entry["status_evidence"] = EVIDENCE_INFERRED
            entry["superseded_by"] = sorted(winners)
            superseded.append(entry.get("variable"))
        else:
            entry["status"] = "inferred_active_base"
            entry["status_evidence"] = EVIDENCE_INFERRED
            bases.append(entry.get("variable"))
    return (
        available,
        sorted({name for name in bases if name}),
        sorted({name for name in superseded if name}),
    )


def privacy_mode(options: Options) -> str:
    """Modo de privacidad efectivo, de menos a más exposición.

    ``strict`` es el de por defecto: ni entradas ni intermedios. Cada bandera añade una capa y
    ``--include-pii`` es la única que desactiva el enmascarado, y deja constancia en el registro.
    """
    if options.include_pii:
        return "raw_explicit"
    if options.include_inputs:
        return "inputs_included"
    if options.include_intermediate_values:
        return "intermediate_values"
    return "strict"


def build_inferences(
    available: list[dict],
    outputs: list[dict],
    nodes: list[Node],
    *,
    base_variables: list[str],
    superseded_variables: list[str],
    options: Options,
) -> list[dict]:
    """Deducciones de este script, cada una con su base explícita."""
    inferences: list[dict] = []
    for variable in base_variables:
        labels = [
            entry.get("label")
            for entry in available
            if entry.get("variable") == variable and entry.get("kind") == "base"
        ]
        inferences.append(
            {
                "statement": (
                    f"el importe de '{variable}' proviene de su definición base "
                    f"({', '.join(label for label in labels if label)}): el intérprete no activó "
                    "ninguna excepción de su árbol"
                ),
                "evidence": EVIDENCE_INFERRED,
                "basis": [
                    "la traza no contiene ningún nodo `exception` con `value: true` para esa variable",
                    "el árbol estático sí declara la base y sus excepciones",
                ],
                "variable": variable,
            }
        )
    for variable in superseded_variables:
        winners = sorted(
            {
                entry.get("label")
                for entry in available
                if entry.get("variable") == variable and entry.get("status") == "superseded"
            }
            - {None}
        )
        inferences.append(
            {
                "statement": (
                    f"la definición base de '{variable}' no es el origen del importe: manda la "
                    "excepción que se activó"
                ),
                "evidence": EVIDENCE_INFERRED,
                "basis": [
                    f"la traza activó {', '.join(winners)}",
                    "la base no aparece como nodo `exception` en la traza",
                ],
                "variable": variable,
            }
        )
    if options.include_intermediate_values:
        return inferences

    if any(node.kind in ("local_var", "function_call", "if_branching") for node in nodes):
        inferences.append(
            {
                "statement": (
                    "los importes intermedios y los valores de función se han ejecutado, pero el "
                    "registro no los copia en modo estricto"
                ),
                "evidence": EVIDENCE_INFERRED,
                "basis": [
                    "`--include-intermediate-values` no se ha activado",
                    "la traza sí contiene nodos de tipo `local_var`, `function_call` e `if_branching`",
                ],
            }
        )
    if outputs and all(entry.get("value") is not None for entry in outputs):
        inferences.append(
            {
                "statement": "las salidas son cifras del intérprete, no un recálculo del piloto",
                "evidence": EVIDENCE_INFERRED,
                "basis": ["los valores se han leído de `catala interpret -F json`"],
            }
        )
    return inferences


def build_decisions(nodes: list[Node], root: Path, options: Options) -> list[dict]:
    """Condiciones que el intérprete evaluó y resultado de cada bifurcación."""
    decisions: list[dict] = []
    for node in nodes:
        if node.kind not in ("branch_condition", "if_branching"):
            continue
        position = normalize_pos(node.entry.get("pos"), root, line_offset=1)
        if position and is_stdlib_path(position["file"]) and not options.include_stdlib:
            continue
        entry = {
            "kind": node.kind,
            "scope": node.scope,
            "evidence": EVIDENCE_TRACE,
        }
        withheld = withhold_value(node, options)
        if withheld:
            entry["value"] = None
            entry["value_withheld"] = True
        else:
            entry["value"] = node.entry.get("value")
        if position:
            entry["position"] = position
            if position.get("law_headings"):
                entry["law_headings"] = position["law_headings"]
        decisions.append(entry)
    return decisions


def build_legal_references(nodes: list[Node], available: list[dict], root: Path) -> list[dict]:
    """Encabezados legales que el compilador arrastra, agrupados por artículo."""
    grouped: dict[str, dict] = {}
    candidates: list[tuple[list[str], str, str | None]] = []
    for node in nodes:
        position = normalize_pos(node.entry.get("pos"), root, line_offset=1)
        headings = headings_of(position or {})
        if headings:
            candidates.append((headings, EVIDENCE_TRACE, node.name))
    for entry in available:
        headings = entry.get("law_headings") or []
        if headings:
            candidates.append((headings, EVIDENCE_EXCEPTIONS, entry.get("label")))
    for headings, evidence, name in candidates:
        article = article_of(headings)
        key = article or headings[-1]
        bucket = grouped.setdefault(
            key,
            {"article": article, "headings": headings, "sources": [], "used_by": []},
        )
        if evidence not in bucket["sources"]:
            bucket["sources"].append(evidence)
        if name and name not in bucket["used_by"]:
            bucket["used_by"].append(name)
    references = []
    for key in sorted(grouped, key=lambda item: (grouped[item]["article"] or "zz", item)):
        bucket = grouped[key]
        references.append(
            {
                "article": bucket["article"],
                "headings": bucket["headings"],
                "evidence": bucket["sources"],
                "used_by": sorted(bucket["used_by"]),
            }
        )
    return references


def find_backlog_ticket(root: Path, module_file: str | None) -> dict | None:
    """Ticket del backlog que declara el módulo trazado (artículos y oleada), si existe."""
    if not module_file:
        return None
    for path in backlog_fragments.ticket_source_paths(root):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for ticket in data.get("tickets") or []:
            if not isinstance(ticket, dict):
                continue
            if ticket.get("target_file") == module_file:
                return {
                    "evidence": EVIDENCE_BACKLOG,
                    "source": relative(path, root),
                    "ticket": ticket.get("id"),
                    "articles": ticket.get("articles"),
                    "module_name": ticket.get("module_name"),
                    "wave": backlog_fragments.fragment_wave(data, path),
                }
    return None


def build_record(
    catala: str,
    case: Case,
    trace: list | None,
    outputs: dict | None,
    *,
    static_rules: list[dict],
    options: Options,
    warnings: list[str],
    timestamp: str,
) -> dict:
    """Registro completo del cálculo, listo para serializar."""
    nodes = flatten_trace(trace or [])
    if not options.include_stdlib:
        filtered = []
        for node in nodes:
            position = normalize_pos(node.entry.get("pos"), options.root, line_offset=1)
            if position and is_stdlib_path(position["file"]):
                continue
            filtered.append(node)
        nodes = filtered

    activated = build_activated_rules(nodes, options.root, options)
    available, base_variables, superseded_variables = merge_rule_status(static_rules, activated)
    output_entries = build_outputs(nodes, outputs, options.root, case.scope)
    decisions = build_decisions(nodes, options.root, options)
    inferences = build_inferences(
        available,
        output_entries,
        nodes,
        base_variables=base_variables,
        superseded_variables=superseded_variables,
        options=options,
    )
    assertions = [
        {
            "evidence": EVIDENCE_TRACE,
            "position": normalize_pos(node.entry.get("pos"), options.root, line_offset=1),
            "outcome": "passed" if case.exit_code == 0 else "unknown",
        }
        for node in nodes
        if node.kind == "assertion"
    ]
    withheld_nodes = sum(1 for node in nodes if withhold_value(node, options))

    module_file = None
    for node in nodes:
        if node.kind in ("scope_call", "sub_scope_call"):
            declaration = (node.entry.get("element") or {}).get("decl_pos") or {}
            file = declaration.get("file")
            if file:
                rel = relative(file, options.root)
                if rel.startswith("src/") and not is_stdlib_path(rel) and rel != case.file:
                    module_file = rel
                    break

    return {
        "schema": SCHEMA_ID,
        "generated_at": timestamp,
        "position_convention": {
            "line_base": 1,
            "column_base": 1,
            "note": "el JSON de `catala interpret` cuenta desde 0 y el de `catala exceptions` desde 1",
            "paths": "relativas a la raíz del repo",
        },
        "engine": build_engine(catala, options.root),
        "repository": build_repository(options.root),
        "case": build_case(case, options),
        "module": module_file,
        "legal_backlog": find_backlog_ticket(options.root, module_file),
        "legal_references": build_legal_references(nodes, available, options.root),
        "outputs": output_entries,
        "decisions": decisions,
        "assertions": assertions,
        "activated_rules": activated,
        "available_rules": available,
        "inferences": inferences,
        "privacy": {
            "mode": privacy_mode(options),
            "intermediate_values": options.include_intermediate_values,
            "inputs_included": options.include_inputs,
            "pii_masking": not options.include_pii,
            "withheld_nodes": withheld_nodes,
        },
        "capabilities": {
            "evidence": EVIDENCE_REPOSITORY,
            "used": [
                EVIDENCE_TRACE,
                EVIDENCE_OUTPUT,
                EVIDENCE_EXCEPTIONS,
            ],
            "detected": capabilities(catala, options.root),
        },
        "stats": {
            "nodes": len(nodes),
            "by_kind": kind_counts(nodes),
            "activated": sum(1 for rule in activated if rule["status"] == "activated"),
            "available": len(available),
        },
        "warnings": warnings,
    }


def kind_counts(nodes: list[Node]) -> dict[str, int]:
    """Cuenta de nodos por tipo, ordenada por nombre de tipo."""
    counts: dict[str, int] = {}
    for node in nodes:
        counts[node.kind] = counts.get(node.kind, 0) + 1
    return dict(sorted(counts.items()))


REQUIRED_KEYS = (
    "schema",
    "generated_at",
    "engine",
    "repository",
    "case",
    "outputs",
    "decisions",
    "assertions",
    "activated_rules",
    "available_rules",
    "inferences",
    "privacy",
    "capabilities",
    "warnings",
)


def validate_record(record: dict) -> list[str]:
    """Comprueba el contrato propio del registro (`docs/TRACE_CONTRACT.md` §4)."""
    errors: list[str] = []
    for key in REQUIRED_KEYS:
        if key not in record:
            errors.append(f"falta la clave obligatoria '{key}'")
    if record.get("schema") != SCHEMA_ID:
        errors.append(f"schema distinto de {SCHEMA_ID}")
    engine = record.get("engine") or {}
    if not engine.get("version"):
        errors.append("engine.version vacía: el registro no identifica la versión del compilador")
    repository = record.get("repository") or {}
    if not repository.get("commit"):
        errors.append("repository.commit vacío: el registro no identifica el commit")
    for section in ("activated_rules", "available_rules", "inferences", "decisions", "outputs"):
        for index, entry in enumerate(record.get(section) or []):
            evidence = entry.get("evidence")
            if evidence == EVIDENCE_INFERRED:
                if not entry.get("basis"):
                    errors.append(f"{section}[{index}] es inferencia sin 'basis'")
                continue
            values = evidence if isinstance(evidence, list) else [evidence]
            for value in values:
                if value not in EVIDENCE_VALUES:
                    errors.append(f"{section}[{index}] tiene evidence desconocida: {value!r}")
    privacy = record.get("privacy") or {}
    inputs = (record.get("case") or {}).get("inputs") or {}
    if privacy.get("mode") == "strict" and inputs.get("withheld") is not True:
        errors.append("el modo estricto exige 'case.inputs.withheld: true'")
    if privacy.get("mode") == "raw_explicit" and privacy.get("pii_masking") is not False:
        errors.append("el modo `raw_explicit` exige `privacy.pii_masking: false`")
    if inputs.get("withheld") is False and inputs.get("policy") is None:
        errors.append("unas entradas incluidas tienen que declarar su `policy`")
    case_record = record.get("case") or {}
    if case_record.get("mode") == "with_inputs" and not case_record.get("command_inputs_redacted"):
        errors.append(
            "un caso con `--input` tiene que declarar `case.command_inputs_redacted`: el payload "
            "no puede viajar en `case.command`"
        )
    if privacy.get("mode") == "strict" and (case_record.get("stderr") or {}).get("tail"):
        errors.append("el modo estricto no puede publicar el texto del stderr del intérprete")
    return errors


# --------------------------------------------------------------------------------------------
# CLI.
# --------------------------------------------------------------------------------------------


def now_timestamp(explicit: str | None) -> str:
    """Marca temporal del registro; `SOURCE_DATE_EPOCH` permite fijarla en las pruebas."""
    if explicit:
        return explicit
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    moment = (
        dt.datetime.fromtimestamp(int(epoch), tz=dt.timezone.utc)
        if epoch and epoch.isdigit()
        else dt.datetime.now(tz=dt.timezone.utc)
    )
    return moment.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def probe(catala: str, root: Path, stdlib: Path | None) -> dict:
    """Informe de capacidades: qué puede hacer este binario antes de intentar trazar nada."""
    return {
        "schema": SCHEMA_ID,
        "kind": "probe",
        "engine": build_engine(catala, root),
        "capabilities": capabilities(catala, root),
        "stdlib": {"dir": str(stdlib) if stdlib else None, "present": stdlib is not None},
        "include_dirs": include_dirs(root, []),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    parser.add_argument("--probe", action="store_true", help="solo informa de las capacidades del binario")
    parser.add_argument("--file", help="fichero Catala del caso (normalmente src/<área>/tests/test_*.catala_en.md)")
    parser.add_argument("--scope", help="scope a ejecutar (normalmente el de un `#[test]`)")
    parser.add_argument("--input-json", help="JSON de entradas para un scope que las declara")
    parser.add_argument("--input-file", type=Path, help="fichero con el JSON de entradas")
    parser.add_argument("--out", type=Path, help="fichero donde escribir el registro (por defecto, stdout)")
    parser.add_argument("--catala", help="binario de catala (por defecto, CATALA_BIN o el del PATH)")
    parser.add_argument("--stdlib", help="directorio del runtime (por defecto, _build/libcatala)")
    parser.add_argument("--include-dir", action="append", default=[], help="directorio -I adicional")
    parser.add_argument("--include-intermediate-values", action="store_true", help="incluye valores intermedios")
    parser.add_argument("--include-inputs", action="store_true", help="incluye las entradas del caso")
    parser.add_argument("--include-pii", action="store_true", help="incluye datos personales sin enmascarar")
    parser.add_argument("--include-stdlib", action="store_true", help="incluye nodos de la biblioteca estándar")
    parser.add_argument(
        "--include-stderr",
        action="store_true",
        help=(
            "incluye el final del stderr del intérprete; el mensaje puede repetir entradas, así que "
            "se omite siempre en modo estricto (el de por defecto) y en los casos fallidos"
        ),
    )
    parser.add_argument(
        "--keep-raw-trace",
        action="store_true",
        help="conserva la traza cruda del compilador en _target/trace/ (lleva los valores sin redactar)",
    )
    parser.add_argument("--no-static-rules", action="store_true", help="no consulta el árbol de excepciones")
    parser.add_argument("--max-static-queries", type=int, default=12, help="consultas al árbol de excepciones")
    parser.add_argument("--timestamp", help="marca temporal ISO 8601 (por defecto, ahora en UTC)")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    catala = find_catala(args.catala)
    if catala is None:
        print("ERROR - no hay binario `catala` (usa --catala o el devShell de flake.nix)", file=sys.stderr)
        return 1
    stdlib = stdlib_dir(root, args.stdlib)

    if args.probe:
        payload = probe(catala, root, stdlib)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if not args.file or not args.scope:
        print("ERROR - hacen falta --file y --scope (o --probe)", file=sys.stderr)
        return 1
    if stdlib is None:
        print(
            "ERROR - falta el runtime de Catala (_build/libcatala): ejecuta `clerk start` "
            "en este checkout",
            file=sys.stderr,
        )
        return 1
    case_file = (root / args.file).resolve()
    if not case_file.is_file():
        print(f"ERROR - no existe el fichero del caso: {args.file}", file=sys.stderr)
        return 1

    input_json = args.input_json
    inputs = None
    if args.input_file is not None:
        input_json = args.input_file.read_text(encoding="utf-8")
    if input_json is not None:
        try:
            inputs = json.loads(input_json)
        except json.JSONDecodeError as error:
            print(f"ERROR - JSON de entradas inválido: {error}", file=sys.stderr)
            return 1

    options = Options(
        root=root,
        include_intermediate_values=args.include_intermediate_values,
        include_inputs=args.include_inputs,
        include_pii=args.include_pii,
        include_stdlib=args.include_stdlib,
        include_stderr=args.include_stderr,
        max_static_queries=args.max_static_queries,
    )
    warnings: list[str] = []
    if options.include_pii:
        warnings.append("`--include-pii`: el registro contiene datos personales sin enmascarar")

    includes = include_dirs(root, args.include_dir)
    # Fichero propio por ejecución: dos trazas del mismo scope a la vez no se pisan.
    trace_dir = root / "_target" / "trace"
    trace_dir.mkdir(parents=True, exist_ok=True)
    handle, trace_name = tempfile.mkstemp(
        prefix=f"{args.scope}.", suffix=".trace.json", dir=str(trace_dir)
    )
    os.close(handle)
    trace_file = Path(trace_name)

    try:
        trace, outputs, case = interpret(
            catala,
            args.file,
            args.scope,
            includes=includes,
            stdlib=stdlib,
            trace_file=trace_file,
            root=root,
            input_json=input_json,
        )
        # La traza cruda se borra en el `finally`; aquí solo se anota qué queda en el registro.
        case.raw_trace = relative(trace_file, root) if args.keep_raw_trace else "deleted" 
        case.inputs = inputs
        case.inputs_sha256 = digest(json.dumps(inputs, sort_keys=True, ensure_ascii=False)) if inputs else None
        if case.exit_code != 0:
            warnings.append(
                f"el intérprete terminó con código {case.exit_code}: no hay traza ni salidas que "
                "atribuir a este caso"
            )
            if not case.stderr:
                case.stderr = "el intérprete falló sin mensaje en stderr"

        nodes = flatten_trace(trace or [])
        static_rules: list[dict] = []
        if not args.no_static_rules and trace is not None:
            static_rules = collect_static_rules(
                catala,
                nodes,
                includes=includes,
                stdlib=stdlib,
                root=root,
                options=options,
                warnings=warnings,
            )
        elif args.no_static_rules:
            warnings.append("`--no-static-rules`: sin árbol estático, solo hay nodos de la traza")

        record = build_record(
            catala,
            case,
            trace,
            outputs,
            static_rules=static_rules,
            options=options,
            warnings=warnings,
            timestamp=now_timestamp(args.timestamp),
        )

        errors = validate_record(record)
        payload = json.dumps(record, ensure_ascii=False, indent=2)
        if args.out is not None:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(payload + "\n", encoding="utf-8")
        else:
            print(payload)

        for error in errors:
            print(f"ERROR - contrato del registro: {error}", file=sys.stderr)
        if errors:
            return 3
        if case.exit_code != 0:
            print(f"ERROR - el intérprete falló (código {case.exit_code})", file=sys.stderr)
            return 2
        outputs_count = len(record["outputs"])
        print(
            f"trace_calculation.py OK: {args.scope} con {record['stats']['nodes']} nodos, "
            f"{record['stats']['activated']} reglas activadas, {outputs_count} salidas "
            f"(catala {record['engine']['version']}, commit {record['repository']['commit']}).",
            file=sys.stderr,
        )
        return 0

    except (subprocess.TimeoutExpired, TimeoutError) as expired:
        print(
            f"ERROR - el intérprete agotó el tiempo ({expired}): no hay traza que atribuir a este caso",
            file=sys.stderr,
        )
        return EXIT_TIMEOUT
    finally:
        # La traza cruda del compilador lleva los importes intermedios sin redactar: el
        # artefacto que se entrega es el registro, así que se borra siempre —también con
        # timeout, excepción o interrupción— salvo con `--keep-raw-trace` explícito.
        if not args.keep_raw_trace:
            trace_file.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
