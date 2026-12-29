"""Registro local de clientes de IA y diagnóstico sin arrancar servidores."""

from __future__ import annotations

import argparse
import errno
import json
import os
import sys
import tempfile
import tomllib
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/quod/SKILL.md"
SKILL_DIRS = {
    "claude-code": ".claude",
    "codex": ".codex",
    "antigravity": ".gemini/antigravity",
    "opencode": ".config/opencode",
}


def _clients():
    desktop = "Library/Application Support/Claude" if sys.platform == "darwin" else ".config/Claude"
    return {
        **{name: (directory, "skills/quod/SKILL.md") for name, directory in SKILL_DIRS.items()},
        "claude-desktop": (desktop, "claude_desktop_config.json"),
        "cursor": (".cursor", "mcp.json"),
    }


def _read(home: Path, path: Path) -> bytes | None:
    if home.is_symlink():
        raise ValueError("enlace simbólico en --home")
    current = home
    for part in path.relative_to(home).parts:
        current /= part
        if current.is_symlink():
            raise ValueError("enlace simbólico en la ruta")
    if path.exists() and not path.is_file():
        raise ValueError("se esperaba un fichero regular")
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def _write(path: Path, content: bytes, *, replace=False):
    """Publicar un archivo completo y privado. Nunca reemplazar una copia de seguridad."""
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(content)
            stream.flush()
            if replace:
                os.replace(temp, path)
            else:
                os.link(temp, path)
        finally:
            temp.unlink(missing_ok=True)


def _unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("claves JSON duplicadas")
    return result


def _mcp_entry(home, servers):
    # Fijar intérprete y checkout también para clientes gráficos sin PATH ni cwd del proyecto.
    desired = {
        "command": sys.executable,
        "args": ["-m", "engine.mcp_server"],
        "env": {
            "PYTHONPATH": str(ROOT),
            "PYTHONSAFEPATH": "1",
            "QUOD_MCP_ROOT": str(home / "quod-privado"),
        },
    }
    if "quod" not in servers:
        return desired
    entry = servers["quod"]
    if not isinstance(entry, dict) or not isinstance(entry.get("command"), str):
        raise ValueError("entrada quod ajena o dañada")
    command = Path(entry["command"]).name
    if not ((entry.get("args") == ["mcp"] and command == "quod")
            or (entry.get("args") == desired["args"] and command.startswith("python"))):
        raise ValueError("comando quod desconocido")
    if not isinstance(entry.get("env", {}), dict):
        raise ValueError("entorno MCP no válido")
    return {**entry, **desired, "env": {**entry.get("env", {}), **desired["env"]}}


def _mcp(home, original, uninstall):
    try:
        config = json.loads(original, object_pairs_hook=_unique) if original is not None else {}
    except (UnicodeError, json.JSONDecodeError, RecursionError):
        raise ValueError("JSON no válido") from None
    if not isinstance(config, dict) or not isinstance(config.setdefault("mcpServers", {}), dict):
        raise ValueError("se esperaba un objeto JSON con mcpServers de tipo objeto")
    servers = config["mcpServers"]
    installed = "quod" in servers
    desired = _mcp_entry(home, servers)
    if uninstall:
        if not installed:
            return False, original
        del servers["quod"]
    else:
        if servers.get("quod") == desired:
            return True, original
        servers["quod"] = desired
    return installed, (json.dumps(config, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def _backup_path(path):
    base = path.name + ".quod.bak"
    backup = path.with_name(base)
    number = 0
    while os.path.lexists(backup):
        number += 1
        backup = path.with_name(f"{base}.{number}")
    return backup


def _remove_skill(path):
    path.unlink()
    try:
        path.parent.rmdir()
    except OSError as exc:
        if exc.errno != errno.ENOTEMPTY:
            raise


def _client(home, name, path, *, doctor=False, uninstall=False, dry_run=False):
    result = {"target": name, "path": str(path)}
    try:
        original = _read(home, path)
        if name in SKILL_DIRS:
            source = SKILL.read_bytes()
            installed = original is not None
            if installed and original != source:
                raise ValueError("SKILL.md diferente del original, se conserva")
            content = None if uninstall else source
        else:
            installed, content = _mcp(home, original, uninstall)

        if doctor:
            status = "ok" if content == original else "outdated"
            if not installed:
                status = "absent"
            return {**result, "status": status}
        if content == original:
            return {**result, "status": "unchanged"}

        if content is None:
            if not dry_run:
                _remove_skill(path)
            return {**result, "status": "remove"}

        result["status"] = "create" if original is None else "update"
        if original is not None:
            backup = _backup_path(path)
            result["backup"] = str(backup)
            if not dry_run:
                _write(backup, original)
        if not dry_run:
            _write(path, content, replace=original is not None)
    except (ValueError, OSError, RecursionError) as exc:
        # No incluir contenido de la configuración (puede contener secretos).
        result.update(status="error", error=exc.strerror if isinstance(exc, OSError) else str(exc))
    return result


def _catala():
    target = ROOT / "_target/python"
    try:
        registry = tomllib.loads((ROOT / "clerk.toml").read_text(encoding="utf-8"))
        missing = [item["name"] for item in registry["target"] if any(
            not (target / item["name"] / f"{module}.py").is_file()
            for module in ["__init__", *item["modules"]]
        )]
        if not (target / "libcatala/catala_runtime.py").is_file():
            missing.append("libcatala")
    except (OSError, ValueError, KeyError, TypeError):
        return "error en clerk.toml"
    return "ok" if not missing else "falta compilar con scripts/clerk_slot.sh clerk build (" + ", ".join(missing) + ")"


def _checks():
    missing = []
    for name in ("fastapi", "uvicorn", "pydantic", "xmlschema", "pymupdf"):
        try:
            import_module(name)
        except (ImportError, OSError):
            missing.append(name)
    python = "ok" if sys.version_info >= (3, 12) else "requiere Python >= 3.12"
    if missing:
        python = "no se puede importar " + ", ".join(missing)
    try:
        from .mcp_server import modelo

        modelo._schema()  # Comprueba la huella fijada por el exportador y carga el XSD.
        xsd = "ok"
    except (ImportError, OSError, ValueError):
        xsd = "no se pudo cargar o verificar el esquema"
    return {"python": python, "catala": _catala(), "Renta2025.xsd": xsd}


def main(command, argv):
    clients = _clients()
    doctor = command == "doctor"
    parser = argparse.ArgumentParser(prog=f"quod {command}", allow_abbrev=False)
    parser.set_defaults(target="all" if doctor else None, dry_run=False, uninstall=False)
    parser.add_argument("--home", type=Path, help="raíz de las configuraciones de usuario")
    parser.add_argument("--format", choices=("compact", "json"), default="compact")
    if not doctor:
        parser.add_argument("--target", choices=(*clients, "all"), help="por defecto, clientes detectados")
        parser.add_argument("--dry-run", action="store_true", help="mostrar los cambios sin escribir")
        parser.add_argument("--uninstall", action="store_true", help="retirar solo Quod")
    args = parser.parse_args(argv)
    home = (args.home or Path.home()).absolute()
    report = {"integrations": []}
    if doctor:
        report["checks"] = _checks()
    else:
        report.update(dry_run=args.dry_run, uninstall=args.uninstall)

    for name, (directory, filename) in clients.items():
        client = home / directory
        if args.target is None and not client.is_dir():
            continue
        if args.target not in (None, "all", name):
            continue
        report["integrations"].append(_client(
            home, name, client / filename, doctor=doctor,
            uninstall=args.uninstall, dry_run=args.dry_run,
        ))
    report["ok"] = (all(status == "ok" for status in report.get("checks", {}).values())
                    and all(item["status"] not in ("error", "outdated") for item in report["integrations"]))
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False))
    else:
        for key, status in report.get("checks", {}).items():
            print(key, status)
        if report.get("dry_run"):
            print("Simulación sin escritura")
        if not report["integrations"]:
            print("Sin clientes detectados. Usa --target para seleccionar uno.")
        for item in report["integrations"]:
            print(item["target"], item["status"], item["path"], item.get("error", ""))
            if "backup" in item:
                print("  backup", item["backup"])
    return int(not report["ok"])
