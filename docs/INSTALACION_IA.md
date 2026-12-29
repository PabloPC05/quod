# Conectar Quod a un agente local

Desde la raíz de la copia de Quod en Linux o macOS, usa Python 3.12 o posterior.
Conserva el repositorio y el entorno virtual en su ubicación. El motor consulta las
fuentes, la matriz de cobertura y los módulos compilados de esa copia.

## Instalar

```sh
nix develop
scripts/clerk_slot.sh clerk build
python3 -m venv --system-site-packages .venv
. .venv/bin/activate
python -m pip install setuptools wheel
python -m pip install -e . --no-build-isolation --no-deps
quod install --dry-run
quod install
quod doctor
```

Nix aporta las dependencias del motor. El entorno virtual añade el comando `quod`.
Dentro de `nix develop` también puedes usar `python3 -m engine.quod_main` desde la
raíz sin instalar el comando. Al actualizar las fuentes, repite la compilación.

## Elegir cliente

Sin `--target`, Quod detecta los directorios de cliente existentes. Para elegir uno
usa, por ejemplo, `quod install --target codex`. Con `--target all` configura los seis.
Para probar en una carpeta aislada añade `--home "$(mktemp -d)"`.

| Cliente | `--target` | Integración bajo tu directorio personal |
| --- | --- | --- |
| Claude Code | `claude-code` | `.claude/skills/quod/SKILL.md` |
| Codex | `codex` | `.codex/skills/quod/SKILL.md` |
| Antigravity | `antigravity` | `.gemini/antigravity/skills/quod/SKILL.md` |
| OpenCode | `opencode` | `.config/opencode/skills/quod/SKILL.md` |
| Cursor | `cursor` | MCP en `.cursor/mcp.json` |
| Claude Desktop | `claude-desktop` | MCP en `.config/Claude/claude_desktop_config.json` o `Library/Application Support/Claude/claude_desktop_config.json` en macOS |

**Skills.** Abre una sesión nueva con `quod` en el PATH del agente. Pídele que use
Quod y compruebe el alcance con `quod irpf --help` o `quod impuestos --help`.

**MCP.** Crea la carpeta de documentos con `mkdir -m 700 "$HOME/quod-privado"`.
Reinicia el cliente y habilita `quod`. El cliente lanza el intérprete local por
`stdio` con esa carpeta como `QUOD_MCP_ROOT`. Comprueba que aparece
`leer_documentos`. Consulta el [flujo de IRPF](MCP_SERVER.md). Para la Memoria
justificativa PDF usa la CLI o la [API local](API_LOCAL.md).

**Privacidad.** El motor trabaja en local. Comprueba también dónde procesa los datos
tu cliente de IA antes de abrir un PDF. Usa un titular por sesión y borra los temporales.
La API opcional se inicia con `quod api --host 127.0.0.1 --work-root "$HOME/quod-privado"`.
Envía el secreto local en `X-Quod-Token` al consultar `GET /v1/esquemas`.

## Revisar o retirar

`quod doctor --format json` comprueba Python, Catala, el XSD y la configuración.
`absent` indica una integración opcional sin instalar. Si cambias de entorno, repite
`quod install`. Los cambios de JSON conservan los otros servidores y dejan una copia
privada `.quod.bak` junto al original. Protege esas copias, que pueden contener claves.
`quod install --target cursor --uninstall` retira solo Quod. Usa `--dry-run` para
revisar las rutas antes de actuar. Una skill modificada se conserva para revisión manual.
