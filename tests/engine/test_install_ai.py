"""Pruebas de caja negra. Nunca apuntar un cliente a las preferencias del usuario."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills/quod/SKILL.md"
SKILLS = {
    "claude-code": ".claude/skills/quod/SKILL.md",
    "codex": ".codex/skills/quod/SKILL.md",
    "opencode": ".config/opencode/skills/quod/SKILL.md",
    "antigravity": ".gemini/antigravity/skills/quod/SKILL.md",
}
DESKTOP = "Library/Application Support/Claude" if sys.platform == "darwin" else ".config/Claude"
MCP = {"cursor": ".cursor/mcp.json", "claude-desktop": f"{DESKTOP}/claude_desktop_config.json"}


@pytest.fixture
def home(tmp_path, monkeypatch):
    # Incluso si se ignora --home, todo queda confinado a tmp_path.
    alternate = tmp_path / "home-por-defecto"
    alternate.mkdir()
    monkeypatch.setenv("HOME", str(alternate))
    yield tmp_path / "raíz de prueba"
    assert not list(alternate.iterdir())


def run(*args, stdin="", code=0):
    result = subprocess.run(
        [sys.executable, "-m", "engine.quod_main", *args], cwd=ROOT, text=True,
        input=stdin, capture_output=True, timeout=30,
    )
    if code is not None:
        assert result.returncode == code, result
    return result


def install(home, *args, code=0):
    result = run("install", "--home", home, "--format", "json", *args, code=code)
    data = json.loads(result.stdout)
    assert data["ok"] == (code == 0)
    return data["integrations"]


def snapshot(home):
    return {f: (f.read_bytes(), f.stat().st_mtime_ns) if f.is_file() else None
            for f in home.rglob("*")}


def test_skill_contract():
    assert 0 < SKILL.stat().st_size < 8_000
    text = " ".join(SKILL.read_text(encoding="utf-8").lower().split())
    assert text.startswith("--- name: quod description:")
    for term in ("no calcules impuestos", "inventes cifras", "nunca cruces", "datos fiscales de la aeat",
                 "4 capas", "/v1/esquemas", "/v1/catalogo/modulos/{package}/{module}", "página",
                 "cita literal", "no lo sé", "confirmación expresa", "x-quod-token", "0700",
                 "127.0.0.1", "--format compact", "memoria justificativa pdf", "borra los temporales"):
        assert term in text


def test_dry_run_no_home(home):
    result = run("install", "--home", home, "--target", "all", "--dry-run")
    for path in (SKILLS | MCP).values():
        assert str(home / path) in result.stdout
    assert not home.exists()


def test_install_merge_repeat_remove(home):
    other = {"theme": "oscuro", "mcpServers": {"otro": {"command": "servidor", "env": {"TOKEN": "oculto"}}}}
    original = json.dumps(other).encode()
    for path in MCP.values():
        file = home / path
        file.parent.mkdir(parents=True)
        file.write_bytes(original)
    previous = snapshot(home)
    preview = install(home, "--target", "all", "--dry-run")
    assert snapshot(home) == previous
    assert preview == install(home, "--target", "all")
    assert {item["target"] for item in preview} == SKILLS.keys() | MCP.keys()
    assert "oculto" not in json.dumps(preview)
    for path in SKILLS.values():
        assert (home / path).read_bytes() == SKILL.read_bytes()
    for item in preview:
        if item["target"] in MCP:
            backup = Path(item["backup"])
            assert backup.read_bytes() == original
            assert backup.stat().st_mode & 0o777 == 0o600
            file = Path(item["path"])
            assert file.stat().st_mode & 0o777 == 0o600
            config = json.loads(file.read_bytes())
            quod = config["mcpServers"].pop("quod")
            assert config == other
            assert quod["args"] == ["-m", "engine.mcp_server"]
            assert quod["command"] == sys.executable
            assert quod["env"]["QUOD_MCP_ROOT"] == str(home / "quod-privado")
    before = snapshot(home)
    assert all(item["status"] == "unchanged" for item in install(home, "--target", "all"))
    assert snapshot(home) == before

    extra = (home / SKILLS["codex"]).with_name("personal.txt")
    extra.write_text("ajeno")
    before = snapshot(home)
    preview = install(home, "--target", "all", "--uninstall", "--dry-run")
    assert snapshot(home) == before
    assert preview == install(home, "--target", "all", "--uninstall")
    assert extra.read_text() == "ajeno"
    for name, path in SKILLS.items():
        assert not (home / path).exists()
        assert (home / path).parent.exists() == (name == "codex")
    for path in MCP.values():
        assert json.loads((home / path).read_bytes()) == other
        assert (home / (path + ".quod.bak")).read_bytes() == original
    before = snapshot(home)
    install(home, "--uninstall", "--target", "all")
    assert snapshot(home) == before


def test_detection_and_explicit_target(home):
    assert not install(home)
    assert not home.exists()
    (home / ".gemini/antigravity").mkdir(parents=True)
    (home / ".cursor").mkdir()
    assert {i["target"] for i in install(home)} == {"antigravity", "cursor"}
    assert not (home / ".config").exists()
    assert [i["target"] for i in install(home, "--target", "codex")] == ["codex"]
    install(home, "--target", "codex", "--uninstall")
    assert (home / MCP["cursor"]).is_file()


@pytest.mark.parametrize("text", ["{", "[]", '{"mcpServers": null}', '{"mcpServers": []}',
                                  '{"a":1,"a":2}', '{"mcpServers":{"quod":{"command":"ajeno"}}}'])
def test_preserve_invalid_or_unrelated_mcp(home, text):
    path = home / MCP["cursor"]
    path.parent.mkdir(parents=True)
    path.write_text(text)
    before = snapshot(home)
    for args in [(), ("--uninstall",)]:
        assert install(home, "--target", "cursor", *args, code=1)[0]["status"] == "error"
        assert snapshot(home) == before


def test_refuse_modified_skill_and_symlinks(home):
    skill = home / SKILLS["codex"]
    skill.parent.mkdir(parents=True)
    skill.write_text("manual")
    outside = home.parent / "fuera"
    outside.mkdir()
    (home / ".cursor").symlink_to(outside, target_is_directory=True)
    peer = home / SKILLS["claude-code"]
    peer.parent.mkdir(parents=True)
    peer.symlink_to(outside / "skill")
    for args in [(), ("--uninstall",)]:
        results = install(home, *args, code=1)
        assert len(results) == 3 and all(i["status"] == "error" for i in results)
        assert skill.read_text() == "manual"
        assert peer.is_symlink() and not list(outside.iterdir())


def test_update_and_launch_from_unrelated_directory(home):
    config = home / MCP["cursor"]
    config.parent.mkdir(parents=True)
    config.write_text('{"mcpServers":{"quod":{"command":"/old/quod","args":["mcp"]}}}')
    [change] = install(home)
    assert change["status"] == "update"
    server = json.loads(config.read_bytes())["mcpServers"]["quod"]
    result = subprocess.run(
        [server["command"], *server["args"]], cwd=home, env={**os.environ, **server["env"]},
        text=True, capture_output=True, timeout=30, check=True,
        input='{"jsonrpc":"2.0","id":1,"method":"tools/list"}\n',
    )
    assert "leer_documentos" in {t["name"] for t in json.loads(result.stdout)["result"]["tools"]}


def test_doctor_read_only_and_broken_integration(home):
    install(home, "--target", "all")
    before = snapshot(home)
    result = run("doctor", "--home", home, "--format", "json", code=None)
    data = json.loads(result.stdout)
    assert data["checks"]["python"] == data["checks"]["Renta2025.xsd"] == "ok"
    assert all(item["status"] == "ok" for item in data["integrations"])
    assert len(data["integrations"]) == 6
    assert data["ok"] == (data["checks"]["catala"] == "ok")
    if not (ROOT / "_target/python/libcatala/catala_runtime.py").is_file():
        assert "clerk build" in data["checks"]["catala"]
    compact = run("doctor", "--home", home, "--format", "compact", code=int(not data["ok"]))
    for label in ("python", "catala", "Renta2025.xsd", "codex ok", "cursor ok"):
        assert label in compact.stdout
    assert snapshot(home) == before
    (home / SKILLS["codex"]).write_text("cambio local")
    (home / MCP["cursor"]).write_text('{"mcpServers":{"quod":{"command":"quod","args":["mcp"]}}}')
    result = run("doctor", "--home", home, "--format", "json", code=1)
    statuses = {i["target"]: i["status"] for i in json.loads(result.stdout)["integrations"]}
    assert statuses["codex"] == "error"
    assert statuses["cursor"] == "outdated"


@pytest.mark.parametrize(("cmd", "term"), [
    ("api", "127.0.0.1"), ("irpf", "justificante"), ("impuestos", "patrimonio714"), ("mcp", "stdio"),
])
def test_delegation(home, cmd, term):
    assert term in run(cmd, "--help").stdout


def test_only_loopback_and_mcp_stdio(home):
    run("api", "--host", "0.0.0.0", code=2)
    result = run("mcp", stdin='{"jsonrpc":"2.0","id":7,"method":"tools/list"}\n')
    assert json.loads(result.stdout)["id"] == 7


def test_desktop_macos_path(home, monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT))
    from engine import quod_main

    monkeypatch.setattr(sys, "platform", "darwin")
    assert quod_main.main(["install", "--target", "claude-desktop", "--home", str(home)]) == 0
    file = home / "Library/Application Support/Claude/claude_desktop_config.json"
    assert "quod" in json.loads(file.read_bytes())["mcpServers"]
    assert not (home / ".config").exists()


def test_failed_atomic_replace_keeps_original_and_cleans_temp(home, monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT))
    from engine import quod_main

    file = home / MCP["cursor"]
    file.parent.mkdir(parents=True)
    file.write_bytes(b'{"mcpServers":{"otro":{}}}')

    def fail_replace(source, dest):
        assert source.parent == dest.parent
        assert "quod" in json.loads(source.read_bytes())["mcpServers"]
        raise PermissionError(13, "sin permiso")

    with monkeypatch.context() as patch:
        patch.setattr(os, "replace", fail_replace)
        assert quod_main.main(["install", "--home", str(home), "--target", "cursor"]) == 1
    backup = home / (MCP["cursor"] + ".quod.bak")
    assert file.read_bytes() == backup.read_bytes() == b'{"mcpServers":{"otro":{}}}'
    assert set(file.parent.iterdir()) == {file, backup}
