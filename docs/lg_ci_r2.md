# LG19 ronda 2 — la CI de la línea, con alcance cerrado y puerta rápida

La ronda 1 dejó la CI aislada de la línea (`.github/workflows/legalize.yml`) funcionando, pero con
tres formas de quedar verde sin acreditar nada y una de romperse sola. Esta ronda las cierra y
engancha los controles deterministas rápidos al `check_repo.py` que ya corre todo el mundo.

| Pieza | Antes (ronda 1) | Ahora |
| :--- | :--- | :--- |
| Alcance | `grep -vE` escrito a mano en el YAML | lista única en `scripts/lg_ci_r2.py` |
| Suite | `discover -p "test_lg_*.py"` | `discover -s tests/normative -p "test_*.py"` |
| Severidad | PR solo estricta contra `main` | cualquier PR es estricta |
| Veredicto del flujo | `simulate` sin `--strict` ni comprobación de traza | `lg_ci_r2.py gate` |
| Control local | ninguno | `check_repo.py --only-lg19` |

## 1. Lo que se engancha a `scripts/check_repo.py`

Dos banderas nuevas:

| Bandera | Qué hace |
| :--- | :--- |
| `--only-lg19` | ejecuta **solo** la puerta de la línea: ni fuentes, ni backlogs, ni cierres, ni índice de símbolos |
| `--strict-lg19` | una etapa ausente pasa de aviso a error |

`python3 scripts/check_repo.py --only-lg19` tarda menos de un segundo. No importa un módulo, no
ejecuta `run()`, no recorre `sources/` y no toca la red: la puerta es **estática**.

Qué comprueba:

1. **Contrato estático** de cada `scripts/lg_<etapa>.py`: compila (`ast.parse`) y declara
   `run(root, events)` en el nivel de arriba. Un módulo que no compila deja la línea sin contrato.
2. **Trazabilidad** de cada módulo: `docs/lg_<etapa>.md`, `tests/normative/test_lg_<etapa>.py`, y el
   doc **citando** a los dos. Los tres ficheros pueden existir y aun así no haber traza: un doc que
   no nombra a su módulo ni a su test no dice qué promete ni con qué se comprueba.
3. **Trazabilidad de la línea entera**: `tests/normative/test_normative_impact.py` (la suite
   normativa que ejecuta su CI) y `.github/workflows/legalize.yml`.
4. **Registro de etapas**: un `scripts/lg_*.py` que declara el contrato de etapa y no está en
   `KINDS` de `scripts/lg_integracion.py` es un error — es una séptima etapa que el flujo no
   ejecutaría nunca y el informe diría «completo». Un `lg_*.py` sin `run` (una herramienta, como
   este `lg_ci_r2.py`) no es una etapa y no se le pide registro.

### Severidades

| Situación | Rama de módulo | Integración final, `main`, PR, manual |
| :--- | :--- | :--- |
| No hay ningún `scripts/lg_*.py` (main, otra oleada) | aviso | **error** |
| Falta una etapa | aviso | **error** |
| Un módulo presente incumple el contrato estático | **error** | **error** |
| Un módulo presente no compila | **error** | **error** |
| Un módulo sin doc o sin test, o con el doc sin citarlo | **error** | **error** |
| `lg_*.py` con contrato de etapa fuera de `KINDS` | **error** | **error** |
| Falta el integrador, la suite normativa o el workflow (llegan con la integración) | aviso | **error** |
| Un módulo importa red (p. ej. `urllib` en `lg_monitor.py`) | aviso | aviso |

El workflow y la suite normativa de la línea siguen la misma regla que una etapa: llegan con la
integración, no con el módulo. Las ramas de módulo de la ronda 1 (`feat/lg19-monitor`,
`feat/lg19-grafo`, …) tienen su módulo, su doc y su test, pero no `.github/workflows/legalize.yml`:
si eso fuera error, `check_repo.py` —que corre `ci.yml` en cualquier PR— rompería esas ramas.

La regla es la misma que ya usaban `lg_integracion.py contract` (sale 3 si falta un módulo) y el
flujo (sale 3 si una etapa no se ejecutó): **el 3 es «no hemos terminado», no «está bien»**. Y no
se declara puerta bloqueante del repositorio: en `main` —donde la línea todavía no está— la puerta
solo avisa, que es lo que `AGENTS.md` exige mientras la línea no esté integrada. El contrato de
verdad, con `run` y las CLI ejecutadas sobre el corpus, sigue siendo el paso `contract` del workflow:
tarda minutos y por eso no entra en `check_repo.py`.

## 2. El alcance lo decide una sola lista

`scripts/lg_ci_r2.py scope` lee rutas (una por línea, de la entrada estándar o de `--from-file`) y
dice si son de la línea. El workflow ya no repite patrones:

```bash
git diff --name-only "origin/$base...HEAD" | tee /tmp/lg19-alcance.txt
python3 scripts/lg_ci_r2.py scope --from-file /tmp/lg19-alcance.txt
```

Sale `1` y nombra cada fichero ajeno con su motivo, `0` si todo es de la línea y `2` si el fichero
del diff no existe. Lo que se acepta:

| Patrón | Qué cubre |
| :--- | :--- |
| `scripts/lg_<nombre>.py` | módulos y herramientas de la línea |
| `tests/normative/test_lg_<nombre>.py` | tests de la línea |
| `docs/lg_<nombre>.md` | documentación de la línea |
| `docs/ADR/056-linea-lg19-grafo-de-citas-y-remisiones.md` | el ADR de la línea |
| `scripts/check_repo.py` | la puerta donde esta ronda engancha los controles |
| `tests/normative/test_normative_impact.py` | la suite normativa que esta CI ejecuta |
| `.github/workflows/legalize.yml` | este workflow |

`<nombre>` es `[a-z0-9_]+`: `lg_ci_r2.py` es de la línea (la ronda 1 lo habría rechazado) y
`lg_Monitor.py` no.

### Lo que sigue siendo ajeno

`sources/` y `src/` (con su motivo explícito: la línea no escribe en las fuentes fijadas ni en los
módulos Catala), `clerk.toml`, `docs/COVERAGE.md`, `docs/WAVE*_BACKLOG.json`,
`docs/ticket_reports/`, `scripts/normative_impact.py`, `scripts/wire_wave2.py` y `.github/workflows/ci.yml`.
Son compartidos y su puerta es `ci.yml`. También se rechazan rutas absolutas, con un tramo `..`, con
barra invertida o con `:`: no salen de `git diff --name-only`.

### Sin romper pushes futuros

- El paso de alcance no falla si el clon no tiene la base (`origin/<base>`): lo dice y sigue.
- Tampoco si no hay ancestro común con ella: antes eso era un `exit 128` de `git diff` que mataba
  el paso con un error críptico.
- Si falta el propio `scripts/lg_ci_r2.py` (una rama que se haya traído solo el YAML), el paso
  **falla** con un mensaje: sin la lista no puede decidir, y saltarse el alcance sería peor.
- Un diff vacío es verde y lo dice; el filtro `paths:` ya garantiza que la línea se dispare solo por
  sus ficheros. `paths:` incluye ahora `scripts/check_repo.py` y
  `tests/normative/test_normative_impact.py`, que es lo que esta ronda añade a lo que la CI ejecuta.

## 3. La suite normativa, completa

```bash
python3 -m unittest discover -s tests/normative -p "test_*.py" -v
```

El filtro anterior (`test_lg_*.py`) dejaba fuera `tests/normative/test_normative_impact.py`: la
suite del grafo de citas y remisiones sobre `normative_impact`, que la línea usa y que la CI de la
línea nunca ejecutó. Con `test_*.py` entra también `test_lg_ci_r2.py`, y cualquier familia nueva de
`tests/normative/` entra sola. Ninguna dependencia nueva: sigue siendo stdlib pura, offline, sin
Catala y sin Nix.

## 4. Severidad del flujo: parcial nunca es verde

`STRICT` se calcula en un solo sitio (`env:` del workflow):

| Contexto | `STRICT` |
| :--- | :--- |
| `workflow_dispatch` | `true` |
| `pull_request` (cualquier base) | `true` |
| `push` a `main` | `true` |
| `push` a `feat/lg19-integracion` | `true` |
| `push` a una rama de módulo (`feat/lg19-*`) | `false` |

En contexto estricto fallan: un módulo ausente (`contract` sale 3), un módulo que incumple el
contrato (sale 1, en cualquier contexto), un flujo `incompleto` y un flujo que no puede acreditar
nada. Antes, una PR de integración contra una rama que no fuera `main` no era estricta: podía
acreditar media línea.

El veredicto de la simulación ya no se escribe en el YAML: lo da `python3 scripts/lg_ci_r2.py gate
--report _target/lg19/simulacion.json [--strict]`, que imprime el resumen del flujo y sale `1` con:

| Condición | Severidad |
| :--- | :--- |
| El informe no es un objeto JSON o no trae `estado`, `etapas`, `resumen`, `evidencia`, `cola_artefactos` o `pendientes` | error |
| No trae la validación de evidencias, o le faltan `modo`, `totales`, `findings` o `eventos_sin_evidencia` | error (ausencia de traza) |
| `estado` es `fallido` (una etapa reventó o devolvió eventos inválidos) | error |
| `estado` es `incompleto` (falta alguna de las seis etapas) | error en estricto, aviso si no |
| `estado` es `completo` y la cola temporal no tiene ni una tarea | error |
| `estado` desconocido | error |
| Eventos sin ninguna evidencia (`evidence: []`) | aviso, siempre |

### Por qué no se usa `simulate --strict`

`--strict` del integrador sale `1` si hay **cualquier** hallazgo de evidencia. La simulación corre
en modo `estructural`: por construcción ninguna evidencia puede verificar contra
`sources/MANIFEST.json`, así que `ok` vale `0` siempre y `--strict` saldría rojo en todas las
ejecuciones. Además no distingue «el flujo no dejó traza» de «la traza es una nota en prosa», y el
contrato del evento admite `evidence: []` avisando. `gate` mira lo que la simulación sí puede
acreditar, y la traza la exige donde es un hecho comprobable: que el informe **traiga** su
validación de evidencias. Hoy la simulación deja **8 eventos sin evidencia** (consultas de vigencia
de `temporal` sin norma: `evidence: []`), y el gate los lista como aviso con sus índices — es un
pendiente de los módulos, no un rojo que tape los otros cinco checks.

## 5. Pruebas

`tests/normative/test_lg_ci_r2.py` cubre las tres piezas:

- **Alcance**: familia por familia (lo de la ronda entra; `sources/`, `src/`, `clerk.toml`, `ci.yml`,
  `normative_impact.py` y las rutas imposibles no), y la CLI con sus códigos 0, 1 y 2.
- **Puerta**: repos de mentira en un temporal — línea completa, línea sin empezar, etapa ausente con
  y sin `--strict-lg19`, módulo sin `run`, con la firma mal, que no compila, sin doc, sin test, con
  el doc sin traza, etapa fuera de `KINDS`, herramienta sin `run`, sin integrador, sin la suite
  normativa, sin el workflow, import de red y `--only-lg19` sin arrastrar las demás puertas.
- **Veredicto del flujo**: `gate` sobre informes de mentira — `completo` con tareas, `incompleto`
  con y sin `--strict`, `fallido`, `completo` sin tareas, informe sin la validación de evidencias,
  informe que no es un objeto y eventos sin evidencia como aviso.
- **Workflow**: se lee como texto (no hay PyYAML, y la CI de la línea no tiene dependencias) y se
  comprueban sus invariantes: suite completa, cualquier PR estricta, el veredicto por
  `lg_ci_r2.py gate`, alcance por la lista única, la puerta de `check_repo.py`, `contents: read`,
  ningún `git push`, `--force` ni `pull_request_target`, el filtro `paths:` y que **todos** los
  bloques `run:` son bash válido (`bash -n`).

```bash
python3 -m unittest discover -s tests/normative -p "test_*.py" -v
python3 scripts/check_repo.py --only-lg19 --strict-lg19
python3 scripts/check_repo.py --skip-legal-text
git diff --name-only origin/main...HEAD | python3 scripts/lg_ci_r2.py scope
```

## 6. Fallos previos y límites conocidos

- **Antes de esta ronda**: la suite de la línea pasaba (369 tests), `test_normative_impact` también
  por separado (46), y `check_repo.py` estaba verde con 152 avisos. No había rojo que arreglar; los
  huecos eran de cobertura (lo que no se ejecutaba) y de alcance (lo que la propia ronda no podía
  tocar).
- **El coste del flujo es del corpus, no de esta ronda**: `lg_grafo.py` construye el grafo de citas
  sobre `sources/` en cada ejecución y cachea la extracción en `_target/lg_grafo/cache.json`
  (≈50 MB en local, y `.gitignore` ya lo excluye). En frío, `contract` con sondas de CLI y
  `simulate` tardan minutos; por eso el paso de contrato va **antes** de la simulación —deja la
  caché caliente— y por eso la puerta de `check_repo.py` es estática. El job tiene
  `timeout-minutes: 20`.
- **La caché no se cachea entre ejecuciones** de la CI: cada job la reconstruye. Un
  `actions/cache` sobre `_target/lg_grafo/` sería la mejora siguiente, y no se ha hecho aquí porque
  cambia el comportamiento entre ramas.
- **`STRICT` no cubre los `schedule`**: el workflow no tiene disparo programado.
- **La puerta no valida el fondo jurídico**: que un módulo declare `run(root, events)` no dice nada
  del precepto. Eso es la revisión del rol 3 de `AGENTS.md` §2.
