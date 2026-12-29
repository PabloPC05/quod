"""CLI local de IRPF 2025. Véase docs/MCP_SERVER.md."""

from __future__ import annotations

import argparse
import base64
import fcntl
import hashlib
import json
import os
import re
import secrets
import stat
import sys
import tempfile
from dataclasses import asdict
from datetime import date
from pathlib import Path

if __package__:
    from . import mcp_server as mcp
else:
    import mcp_server as mcp


DEFAULT_DIR = Path("/tmp/quod-sessions")
SESSION_ID = re.compile(r"q-[a-zA-Z0-9_-]{32}")
LABELS = {
    "employment_income": "salario", "interest_income": "intereses", "dividend_or_fixed_income": "dividendos",
    "reembolso_fondo": "fondo", "listed_share": "acciones", "pension_plan_event": "plan",
    "commercial_rent": "alquiler", "donations_to_foundations": "donativos", "sole_minor": "menor",
    "gross_cents": "bruto", "social_security_cents": "SS", "withholding_cents": "ret",
    "spanish_withholding_cents": "ret", "custody_expenses_cents": "custodia", "acquisition_value_cents": "coste",
    "disposal_value_cents": "venta", "listed_share_sale_cents": "venta", "listed_share_cost_cents": "coste",
}


def _json(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def _path(name: str | None, sid: str | None = None) -> Path:
    if name and not SESSION_ID.fullmatch(name):
        return Path(name)
    if not name and not sid:
        raise mcp.Rejection("sesion_requerida", "Indica --session con la ruta o el session_id de leer.")
    DEFAULT_DIR.mkdir(mode=0o700, exist_ok=True)
    info = DEFAULT_DIR.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise mcp.Rejection("directorio_inseguro", "Usa --session en un directorio privado.")
    return DEFAULT_DIR / f"{name or sid}.json"


def _write(path: Path, data: str, *, replace=False):
    # Publicar solo el fichero completo, sin seguir enlaces ni truncar un destino ajeno.
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        private = Path(tmp.name)
        try:
            os.fchmod(tmp.fileno(), 0o600)
            tmp.write(data.encode())
            tmp.flush()
            if replace:
                os.replace(private, path)
            else:
                os.link(private, path)
        except FileExistsError:
            raise mcp.Rejection("destino_existente", "El destino ya existe. Usa una ruta nueva.") from None
        finally:
            private.unlink(missing_ok=True)


def _load(path):
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as stream:
        info = os.fstat(stream.fileno())
        if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or info.st_nlink != 1
                or stat.S_IMODE(info.st_mode) != 0o600):
            raise mcp.Rejection("sesion_insegura", "Se requiere un archivo propio regular con permisos 0600.")
        state = mcp._json(stream.read())
    fields = {"session_id", "ejercicio", "ccaa", "declarante", "documentos", "respuestas", "aceptacion"}
    if (not isinstance(state, dict) or set(state) not in (fields, fields | {"propuestas"})
            or not SESSION_ID.fullmatch(state["session_id"])
            or not isinstance(state["respuestas"], list)
            or not all(isinstance(item, dict) for item in state["respuestas"])):
        raise mcp.Rejection("sesion_invalida", "Se requiere una sesión creada por leer.")
    if state["ejercicio"] != 2025 or state["ccaa"] not in ("MD", "GA"):
        mcp.outside(mcp.SCOPE)
    identity, case = mcp._identity(_json(state["declarante"]).encode(), state["ccaa"])
    files = ((ext, base64.b64decode(raw, validate=True)) for ext, raw in state["documentos"])
    session = mcp.Session(case, identity, mcp._ingest(files, case.region, state.get("propuestas")))
    for answers in state["respuestas"]:
        session.dossier = mcp.ingest.apply_clarifications(session.dossier, answers)
    return state, session


def _read(args):
    # La CLI admite rutas explícitas. Si se fijó una raíz MCP, respeta también su confinamiento.
    root = Path(os.environ.get("QUOD_MCP_ROOT", "/")).resolve()

    def local(name):
        return name if "QUOD_MCP_ROOT" in os.environ else str(Path(name).absolute())

    proposals = None
    if args.propuestas is not None:
        proposals = mcp._json(mcp._read(root, local(args.propuestas), (".json",))[1])
        if not isinstance(proposals, dict) or not proposals:
            raise mcp.Rejection("propuestas_invalidas", "Indica las partidas por documento PDF.")
    session, sources = mcp.read_session(root, {
        "ejercicio": args.ejercicio, "ccaa": args.ccaa, "perfil": args.perfil,
        "residente": not args.no_residente, "otras_rentas": args.otras_rentas,
        "declarante": local(args.declarante), "documentos": [local(f) for f in args.documentos],
    }, proposals=proposals)
    draft = session.summary()
    sid = "q-" + secrets.token_urlsafe(24)
    documents = session.dossier._review.documents
    state = {
        "session_id": sid, "ejercicio": 2025, "ccaa": session.case.region,
        "declarante": {**asdict(session.identity), "fecha_nacimiento": session.case.birth_date.isoformat()},
        "documentos": [(ext, base64.b64encode(raw).decode()) for ext, raw in sources],
        "respuestas": [], "aceptacion": None,
    }
    if proposals is not None:
        state["propuestas"] = proposals
    _write(_path(args.session, sid), _json(state))
    return {"session_id": sid, "estado": draft["estado"], "ccaa": session.case.region,
            "paginas": [len(d.pages) for d in documents], **_summary(draft)}


def _summary(payload):
    result = {"partidas": [{k: v for k, v in row.items() if k not in ("cita", "efecto_centimos")}
                           for row in payload["partidas"]]}
    if payload.get("preguntas"):
        if "codigo" in payload:
            result.pop("partidas")
        result["preguntas"] = [{k: q[k] for k in ("question_id", "codigo", "pregunta", "opciones")}
                               for q in payload["preguntas"]]
    return result


def _answers(pairs):
    answers = {}
    for pair in pairs:
        key, sep, value = pair.partition("=")
        if not sep or not key or not value or key in answers:
            raise mcp.Rejection("respuesta_invalida", "Usa --answer id=valor una vez por pregunta.")
        answers[key] = value
    return answers


def _digest(state, preview):
    # Detecta cambios en las fuentes, las decisiones o el cálculo desde la aceptación.
    data = {**state, "aceptacion": None, "vista": preview}
    return hashlib.sha256(_json(data).encode()).hexdigest()


def _operate(args, path):
    state, session = _load(path)
    if args.command == "confirmar":
        state["aceptacion"] = None
        try:
            answers = _answers(args.answer)
            try:
                view = session.confirm({"confirmado": args.confirmar, "respuestas": answers})
            except mcp.Rejection as exc:
                if exc.payload["codigo"] == "datos_bloqueados" and answers:
                    state["respuestas"].append(answers)
                raise
            if answers:
                state["respuestas"].append(answers)
            view.pop("confirmation_token", None)
            if args.confirmar:
                state["aceptacion"] = _digest(state, view)
            return {"estado": view["estado"], "resultado_centimos": view["resultado_centimos"], **_summary(view)}
        finally:
            _write(path, _json(state), replace=True)

    if not isinstance(state["aceptacion"], str) or not re.fullmatch("[0-9a-f]{64}", state["aceptacion"]):
        raise mcp.Rejection("confirmacion_requerida", "Sesión sin confirmar. Usa confirmar --confirmar.")
    view = session.confirm({"confirmado": True})
    token = view.pop("confirmation_token")
    if _digest(state, view) != state["aceptacion"]:
        raise mcp.Rejection("confirmacion_requerida", "La sesión ha cambiado. Revisa y vuelve a confirmar.")
    if args.command == "justificante":
        from justification_report import generate_justification_report

        day = date.today() if args.fecha is None else date.fromisoformat(args.fecha)
        if args.fecha is not None and args.fecha != day.isoformat():
            raise ValueError("Fecha no válida")
        report = generate_justification_report(session.package, args.out_dir, generated_on=day, confirmed=True)
        # Rutas relativas al directorio elegido para no imprimir nombres personales de la ruta.
        return {"tex_path": report.tex_path.name, "md_path": report.md_path.name, "pdf_path": report.pdf_path.name,
                "pdf_engine": report.pdf_engine, "coverage_state": report.coverage_state,
                "package_sha256": report.package_sha256}
    if args.command == "xml":
        _write(Path(args.out), session.xml())
        return {"xsd": "Renta2025.xsd", "validado_xsd": True, "presentado": False}
    result = session.deliver("calcular_y_optimizar", {"confirmation_token": token}, path.parent)
    return {key: result[key] for key in ("resultado_centimos", "casillas_centimos", "palancas",
                                         "perdida_fondos_pendiente_centimos")}


def _run(args):
    if args.command == "leer":
        return _read(args)
    path = _path(args.session)
    # El bloqueo del directorio sigue vigente al sustituir atómicamente la sesión.
    directory = os.open(path.parent, os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX if args.command == "confirmar" else fcntl.LOCK_SH)
        return _operate(args, path)
    finally:
        os.close(directory)


def _compact(data):
    if "codigo" in data:
        yield f'{data["codigo"]} {data["mensaje"]}'
    elif "xsd" in data:
        yield "XML válido Renta2025.xsd · sin presentar"
    elif "package_sha256" in data:
        for key, value in data.items():
            yield f"{key}={value}"
    elif "casillas_centimos" in data:
        boxes = data["casillas_centimos"]
        keys = ("0025", "0040", "0153", "0324", "0325", "0336", "0435", "0460", "0465", "0468",
                "0505", "0510", "0519", "0520", "0552", "0553", "0595", "0609", "0610", "0670")
        yield "€ " + " ".join(f"{k}={mcp.modelo._decimal(boxes[k])}" for k in keys
                              if boxes[k] or k in ("0435", "0460", "0505", "0595", "0609", "0610", "0670"))
        if loss := data["perdida_fondos_pendiente_centimos"]:
            yield "Pérdida pendiente " + mcp.euros(loss)
        for lever in data["palancas"]:
            yield f'{lever["palanca"]} {mcp.euros(lever["ahorro_centimos"])} (simulación incluida)'
    elif "session_id" in data:
        yield f'session_id={data["session_id"]} {data["ccaa"]} págs={",".join(map(str, data["paginas"]))}'
    else:
        yield data["estado"] + " " + mcp.euros(data["resultado_centimos"])
    for row in data.get("partidas", ()):
        kind = LABELS.get(row["tipo"], row["tipo"])
        amounts = " ".join((f"{LABELS.get(k, k)}=" if len(row["centimos"]) > 1 else "") + mcp.modelo._decimal(v)
                           for k, v in row["centimos"].items())
        ref = row["documento"].removeprefix("documento-").split(".")[0]
        yield f'{ref}/p{row["pagina"]} {kind} {amounts} {row.get("efecto_euros", "")}'.rstrip()
    for q in data.get("preguntas", ()):
        yield f'{q["question_id"]} {q["pregunta"]} {"/".join(q["opciones"])}'


def main(argv=None):
    common = argparse.ArgumentParser(add_help=False, argument_default=argparse.SUPPRESS)
    common.add_argument("--format", choices=("compact", "json"))
    common.add_argument("--session", help="ruta privada o session_id de la sesión por defecto")
    parser = argparse.ArgumentParser(parents=[common], description=mcp.SCOPE)
    commands = parser.add_subparsers(dest="command", required=True)
    read = commands.add_parser("leer", parents=[common], description=mcp.SCOPE)
    read.add_argument("--declarante", required=True)
    read.add_argument("--ccaa", required=True)
    read.add_argument("--ejercicio", type=int, default=2025)
    read.add_argument("--perfil", default="asalariado")
    read.add_argument("--no-residente", action="store_true")
    read.add_argument("--otras-rentas", action="append", default=[])
    read.add_argument("--propuestas", metavar="ARCHIVO.json", help="partidas propuestas por PDF con citas literales")
    read.add_argument("documentos", nargs="+")
    confirm = commands.add_parser("confirmar", parents=[common], allow_abbrev=False)
    confirm.add_argument("--answer", action="append", default=[], metavar="id=valor")
    confirm.add_argument("--confirmar", action="store_true", help="aceptación expresa del titular")
    commands.add_parser("calcular", parents=[common])
    commands.add_parser("xml", parents=[common]).add_argument("--out", required=True)
    report = commands.add_parser("justificante", parents=[common])
    report.add_argument("--out-dir", required=True)
    report.add_argument("--fecha", metavar="YYYY-MM-DD", help="fecha del informe (por defecto, hoy)")
    args = parser.parse_args(argv)
    args.session = getattr(args, "session", None)
    try:
        data = _run(args)
    except mcp.Rejection as exc:
        data = exc.payload
        if "preguntas" in data:
            data = {k: data[k] for k in ("codigo", "mensaje", "estado")} | _summary(data)
    except mcp.vertical_catala.BridgeUnavailable:
        data = {"codigo": "catala_no_disponible", "mensaje": mcp.vertical_catala.build_command()}
    except (OSError, ValueError, KeyError, TypeError, RecursionError, OverflowError):
        data = {"codigo": "datos_invalidos", "mensaje": "Revisa las rutas, los justificantes y la sesión."}
    failed = "codigo" in data
    output = _json(data) if getattr(args, "format", "compact") == "json" else "\n".join(_compact(data))
    print(output, file=sys.stderr if failed else sys.stdout)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
