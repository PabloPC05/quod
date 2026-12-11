# Oleada 2B en dos máquinas: `dev-machine` + Luffy (macOS nativo)

Luffy (MacBook Air M5, `aarch64-darwin`, 10 núcleos, 24 GB) corre la cola sin máquina virtual: el
devShell del flake compila Catala en macOS y añade `flock`.

## Preparación (hecha una vez)

- Nix (instalador oficial de NixOS) y `experimental-features = nix-command flakes` en
  `~/.config/nix/nix.conf`.
- `nix` y `t3` enlazados en `~/.local/bin`, que es lo que ven los agentes de T3.
- En T3 Code, la instancia `acpRegistry_mistral_vibe` apunta al `vibe-acp` local (fuente `local`).

## Reparto

Cada comunidad la lleva exactamente una máquina. Las dos comparten cuenta de Mistral Vibe: ante
varios 429, bajar `--max-workers`.

Luffy (112 tickets), con la rama `feat/wave2b-luffy` **activa** en el checkout, porque
`--auto-merge` fusiona en la rama que esté puesta:

```sh
git switch feat/wave2b-luffy
QUOD_CLERK_SLOTS=4 caffeinate -is python3 scripts/run_wave2_queue.py \
  --max-workers 10 --base feat/wave2b-luffy run --confirm --auto-merge \
  --ccaa cantabria castilla_la_mancha castilla_y_leon extremadura illes_balears la_rioja murcia
```

`dev-machine` (el resto):

```sh
python3 scripts/run_wave2_queue.py --max-workers 8 run --confirm --auto-merge \
  --exclude-ccaa cantabria castilla_la_mancha castilla_y_leon extremadura illes_balears la_rioja murcia
```

`caffeinate -is` evita que el Mac se duerma con la cola en marcha; con la tapa cerrada se duerme
igual si no está enchufado con pantalla externa.

## Volver a `main`

Fusionar `feat/wave2b-luffy` en `main`. Si chocan los ficheros compartidos: `docs/COVERAGE.md` y
`docs/SYMBOLS_INDEX.md` se regeneran (`scripts/wire_wave2.py <ccaa>`,
`scripts/generate_symbol_index.py`) y `docs/WAVE2_BACKLOG.json` se une por `id`. Cierra
`python3 scripts/check_repo.py`.
