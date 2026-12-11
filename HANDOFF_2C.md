# HANDOFF 2B → 2C (dev-machine, 2026-12-12)

Hechos comprobados en disco al cerrar la sesión. Luffy (`100.103.188.90`) está **offline** desde el 11-12 ~23:00 y no se ha podido leer.

## 1. Ramas y worktrees

| Rama | Último commit | Nota |
| :--- | :--- | :--- |
| `main` | ver `git log -1 main` (sucesor de `b7e32e76`) | Integra toda la 2B verificada; ver §3 para lo que falta. |
| `origin/main` | igual que `main` tras el push de este cierre | |
| `integ/wave2b-dev` | `8d268dba` | Integración local de la línea Luffy + revisiones; **ya fusionada en `main`**. Se puede borrar. |
| `feat/wave2b-luffy` (local) | `9f5c2be9` | Desfasada. La copia en GitHub es `origin/feat/wave2b-luffy` = `1964d41a`. |
| `feat/pipe-wave2c-watch-dual-opus` | `e265d9e1` | Pipe 8 (`--watch`, `--auto-push-every`, `docs/WAVE2C_DUAL_OPUS.md`): **sin revisar ni fusionar**; no está en `origin`. |
| `vibe/tear-fiscal-pbt` | `def39b1c` | Del usuario: no tocar. Worktree en `~/.vibe/worktrees/quod-7f7748dba151/tear-fiscal-pbt`. |

- Worktrees: 136 en `git worktree list` (77 en `~/.t3/worktrees/quod/`, 57 en `/tmp/tmp.*` de la cola y los cruces, el checkout principal y el de `tear-fiscal-pbt`). Ninguno tiene procesos vivos. Los `spike-lean2catala-ast-*` / `-ir-*` **no se tocan**.
- Sin procesos `run_wave2_queue`, `cross_check_wave2`, `clerk` ni agentes Vibe; sin `*.lock` en `.git`; `git status` limpio. Disco libre: 26 GB.

## 2. `scripts/run_wave2_queue.py` en `main` (3042 líneas)

**Ya soporta:**
- `status` y `run --confirm`;
- `--max-workers 1..20` (agentes; los tickets en paralelo son `max_workers // 2`, Coder + Oracle);
- `--tickets`, `--ccaa` / `--exclude-ccaa`, `--state` (estado alternativo para colas en paralelo), `--base`;
- `--max-retries` con backoff (`--backoff-base`, `--max-backoff`), `--thinking-policy adaptive|high|low`, `--runner t3|mock`;
- `--provider` / `--model` / `--effort-option` (por defecto, Mistral Vibe `deepseek-v4-1-flash-1017`), `--cache-nix-env`, `--cleanup-worktrees`;
- `depends_on` (bloquea los cierres);
- reutilización de ramas con commits y del worktree donde ya está echada la rama (f7375d9);
- cruce automático;
- `--auto-merge` con `fcntl.flock`.

**Le falta para 9 workers continuos + pool de 14 worktrees + `merge_worker` secuencial:**
- **Modo continuo:** `--watch` y `--auto-push-every` existen solo en Pipe 8, sin fusionar.
- **Pool de worktrees:** no hay. `WorktreeFactory` crea uno con `mktemp -d` por rol y ticket, y lo destruye.
- **`merge_worker`:** no hay. Cada hilo de ticket fusiona él mismo bajo `flock`, y `--auto-merge` no actualiza `docs/WAVE2_BACKLOG.json`, `docs/COVERAGE.md` ni `docs/SYMBOLS_INDEX.md` (hoy es un paso manual del Integrador).
- **9 workers:** son `--max-workers 18`; el límite es 20.
- **Estado al morir la cola:** un ticket se queda en `CROSS_CHECKING` sin recuperarse (W2-CV-10, `_target/wave2_queue_state_cv.json`).

## 3. Residuales de 2A/2B para `P4` (backfill)

| Ticket | Rutas / ramas | Motivo |
| :--- | :--- | :--- |
| W2-IB-11 | `docs/wave2_backlog/illes_balears.json` (recongelado, huella `83fc2a86…`); ramas `review/W2-IB-11-coder`, `review/W2-IB-11-oracle`, `review/W2-IB-11-oracle-r2` (parciales, agentes cancelados en el cierre) | Rehacer Coder y Oracle según ADR 006 §18 (acotar y después prorratear; nuevo scope del art. 6 bis). |
| W2-IB-15 | `docs/wave2_backlog/illes_balears.json` | Cierre de Illes Balears; depende de IB-11. |
| W2-LR-15, W2-LR-16 | `docs/wave2_backlog/la_rioja.json` | Sin empezar; LR-14 ya está en `main`. |
| W2-AS-20 | `docs/wave2_backlog/asturias.json` | Cierre de Asturias, sin empezar; AS-14 ya está en `main`. |
| W2-CV-10 | ramas `wave2/W2-CV-10/coder`, `wave2/W2-CV-10/oracle-r2-r2` | La cola murió en `CROSS_CHECKING`; falta cruce y adjudicación. |
| W2-CV-24 | `docs/wave2_backlog/comunitat_valenciana.json` | Cierre de la Comunitat Valenciana; depende de CV-10. |
| IB-01..14 y LR-01..14 | código y tests ya en `main` | Siguen `pendiente` en `docs/COVERAGE.md` hasta que cierre su comunidad: integrarlos con el resto de su comunidad. |
| Luffy | `/Users/pablo/quod` (rama `feat/wave2b-luffy`) | ~19 agentes y ramas que quedaron en Luffy al caerse (CB-18, CM-14, CL-15, EX-16, IB-15, AS-20, CA-18, MU-18, AS-14 v2, CV-20 fix, auditorías IB-11/IB-14/LR-14). Casi todo se rehízo en dev y ya está en `main`. Al volver Luffy, comparar antes de fusionar: el MU-18 de Luffy es trabajo duplicado. |

## 4. Red de seguridad para 2C (errores recurrentes en 2B)

1. **Redondeo único.** Un `internal … content money` entre dos operaciones redondea dos veces. Pasó en W2-CV-20 (ADR 004 §10), W2-CM-09 (ADR 007 §16) y W2-CL-05 (ADR 007 §18). El Planner debe declarar en `decimal` todo intermedio que no sea un importe legal.
2. **Primero acotar, después prorratear.** Cuando el texto reparte «la deducción», el tope se aplica antes del reparto (ADR 007 §6, ADR 006 §18). Solo «el límite máximo» se prorratea antes.
3. **Alcance literal de topes y prorrateos.** Los artículos enumerados mandan:
   - art. 4.Dos de la Comunitat Valenciana: solo q).2, q).3, r) y s) (ADR 005 §21);
   - art. 10.3.a) de Castilla y León: arts. 3 a 5, incluido el 4.4 (ADR 007 §18).
4. **Discapacidad «intelectual o mental permanente ≥ 33 %».** `DisabilityLevel` no basta: hace falta un booleano propio (ADR 005 §19-20).
5. **Fragmentos incompletos.** Un ticket cuyo `produces` cita un scope que su `catala-metadata` no declara (W2-IB-11), y `zero_divisor_fields` sin campo en la interfaz (W2-LR-14). Conviene comprobarlo al congelar.
6. **Tests que no corren.** `##[test]` daba «0 fallos» (W2-CB-05). Ya lo bloquean `check_repo.py` y `cross_check_wave2.py` (ADR 007 §17).
7. **Fronteras.** 13 tickets de la línea Luffy entraron sin los literales `$u-0.01`, `$u` y `$u+0.01` porque su cruce no tenía aún esa comprobación. Con `scripts/check_boundaries.py` en verde: 173/173.
8. **Contratos de sub-scope.** El `consumes` con `via: subscope` va sin `from_name` (W2-CL-15, como AN-12 y CA-18).
9. **Ramas paralelas.** Los mismos commits de scripts con SHA distinto en Luffy y en `main` dan conflictos (se resolvieron con la versión de `main`). `verify-scope` con la base por defecto (`main`) da falsos positivos en ramas que nacen de una integración: hay que pasar `--base`.
10. **Infraestructura.** Las escaladas por «worktree already used» desaparecen con f7375d9. Después de `--auto-merge` siempre hay que integrar: `integrate.py` + `generate_symbol_index.py`.

## 5. `gipuzkoa/` y `alava/`

No existen en el repo: no hay directorios con esos nombres, ni en `sources/ccaa/2026/` (15 comunidades de régimen común), ni ramas ni worktrees que los mencionen. Por tanto, no hay cambios locales que limpiar.
