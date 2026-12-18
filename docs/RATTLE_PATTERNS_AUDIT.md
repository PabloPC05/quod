# Auditoría de patrones de `anthropics/rattle` para el pipeline multiagente de Quod

Fecha: 2026-12-18 · rama `docs/rattle-agent-skills-audit-20261218`.
Fuente inspeccionada: `https://github.com/anthropics/rattle`, commit
`3237c1496bb7566637d2bacf51c67d8c984d4e56` (2026-12-17, clon `--depth 1` en `/tmp/rattle-inspect`,
borrado al terminar). Las citas `rattle:<ruta>:<línea>` son de ese commit.

## 0. Resumen

- Lo que Rattle ofrece a un agente es **pequeño y concreto**: un `AGENTS.md` de 10 líneas que enruta
  (`rattle:AGENTS.md:1-10`) y **dos Agent Skills** (`rattle:skills/rattle/SKILL.md`, 248 líneas;
  `rattle:skills/antt/SKILL.md`, 258) con tres anexos (`references/errors.md`, `lemmas.md`,
  `large.md`). El repositorio **no contiene orquestación multiagente**: ningún script lanza, reparte
  ni audita agentes. Lo importable son prompts y guías de reparación, no un scheduler.
- Quod ya es **mejor** que Rattle en todo lo que es orquestación: roles ciegos con aislamiento
  comprobado, spec congelada con huella, contrato de ficheros por rol, feedback troceado por rol,
  extractos literales ya preparados y reintentos acotados (§2).
- De Rattle se aprovechan **cuatro patrones de reparación** (§3): no pasar una puerta debilitándola,
  corregir un error cada vez, copiar los nombres, y leer el mensaje y no la caja. Los tres primeros
  están implementados en un commit aparte (solo texto de prompts y `AGENTS.md`); el cuarto se
  implementó como texto y su versión estructural queda como **parche revisable** (§5.1), porque
  toca `scripts/run_wave2_queue.py::judge` y `scripts/cross_check_wave2.py`, que corre el
  `quod-feeder` en producción.
- El hallazgo con más retorno **no viene de Rattle sino de aplicar su criterio**
  («leer el primer renglón del error», `rattle:skills/antt/SKILL.md:32`) al feedback de Quod: hoy
  un Coder con el `typecheck` global en rojo recibe los bordes de la caja de `clerk`, no el error
  (§3, P4). Está reproducido con un feedback real y con un test que falla sin el parche.
- **No se ha medido** ninguna reducción de reintentos: no hay A/B con DeepSeek y esta máquina no
  tiene `clerk`. Lo que se afirma abajo es lo que se ha **leído y reproducido**; el efecto de los
  cambios de prompt es una hipótesis que §6 dice cómo contrastar.

## 1. Método y límites de la evidencia

1. Se leyeron `rattle:README.md`, `AGENTS.md`, las dos `SKILL.md`, `references/errors.md` (42
   líneas, tabla síntoma → causa → qué escribir) y `references/large.md` (18 líneas). El árbol
   completo se listó con `find`: fuera de `skills/` y de los `README` no hay prompts ni plantillas.
2. Del lado Quod se leyeron `AGENTS.md`, `scripts/orchestrate_wave2.py`, `scripts/wave2c_scheduler.py`,
   `scripts/run_wave2_queue.py`, `scripts/cross_check_wave2.py`, `scripts/wire_wave2.py`,
   `scripts/verify_symbolic.py` y `docs/SYMBOLIC_VERIFICATION.md`, y se **renderizó un prompt real**
   (`orchestrate_wave2.py prompt-coder W2-GA-02`, 356 líneas, 29 KB) para ver qué recibe de verdad un
   Coder.
3. Datos de producción, **solo lectura** y sin tocar `auto/staging` ni el `quod-feeder`:
   `/home/pablo/actualizar-ramas/quod/_target/wave_state_dev.json` (estado del scheduler, fichero
   no versionado, por lo que esta cifra **no es reproducible desde el repo**): 270 tareas de
   Coder/Oracle, de las que 88 (33 %) tuvieron al menos un reintento; solo 6 Coders conservan su
   `feedback` persistido. Es una muestra pequeña y de una cola concreta: sirve para ver el *tipo*
   de mensaje, no para estimar tasas.
4. No verificado: si el arnés de DeepSeek (vibe/T3) carga el formato Agent Skills; si el 33 % de
   reintentos baja con estos cambios; qué errores de Catala son los más frecuentes (no hay corpus:
   ninguno de los 252 ficheros de `_target/wave_state_escalations/` contiene cajas `┌─[ERROR]─`).

## 2. Lo que Quod ya tiene, y en qué es mejor

| Patrón de Rattle (cita) | Equivalente en Quod | Veredicto |
| :--- | :--- | :--- |
| Una skill por dominio, enrutada desde `AGENTS.md` (`rattle:AGENTS.md:3-7`) | El prompt de cada rol se **construye entero** por ticket: `build_coder_prompt` (`scripts/orchestrate_wave2.py:1635`), `build_oracle_prompt` (`:1726`), `build_auditor_prompt` (`:1921`) | Quod mejor para modelos baratos: nada depende de que el agente decida leer un fichero (Rattle: «read the matching skill before you write any», `AGENTS.md:3`) |
| «Search the long documents by heading, don't read them whole» (`rattle:skills/rattle/SKILL.md:11`) | Los extractos ya vienen cortados: BOE literal (`extract_boe_excerpts`, `orchestrate_wave2.py:988`) y solo los apartados de ADR que mencionan el ticket (`relevant_adr_excerpts`, `:1259`) | Quod mejor: el agente no busca |
| Lista de errores de novato por dominio (`rattle:skills/rattle/SKILL.md:212-222`, «Rust habits that fail») | `CHEATSHEET` (`orchestrate_wave2.py:699`) + `SAFETY_NET_RULES` (`:757`), generada a `docs/WAVE2C_SAFETY_NET.md` con test de no-deriva | Equivalente; la red de seguridad de Quod cita precedentes y ADR |
| «No error, and a verdict for wrong code» (`rattle:skills/rattle/references/errors.md:22`) | Regla 6 de la red: `clerk test` con 0 casos no es verde (`orchestrate_wave2.py`, `SAFETY_NET_RULES` id 6) y `backend_result` lo marca `error` (`scripts/cross_check_wave2.py:273`) | Quod ya lo cubre y lo **ejecuta** |
| «Plain version first… gives you an oracle» (`rattle:skills/rattle/references/large.md:7`) | Rol **Oracle** ciego: calcula a mano desde el BOE y nunca ve el código (`assert_oracle_isolation`, `scripts/run_wave2_queue.py:1700`; `redact_for_oracle`, `:1711`) | Quod bastante mejor: Rattle usa su propia versión simple como oráculo; Quod separa agentes |
| «Run, test and time before proving» (`large.md:6`) | El Coder itera solo con `clerk test --backend interpret` y cierra con la puerta completa (`build_coder_prompt`, sección «Verificación») | Equivalente |
| «Keep a short file of notes» (`large.md:18`) | Cierre JSON por rol con esquema (`docs/ticket_reports/schema.json`) y `collect_reports.py --strict` | Quod mejor: está validado por máquina |
| Verdict por prueba: `bazel build` sale con 0 (`rattle:skills/rattle/SKILL.md:22`) | Tests por frontera, fuzzing, `scan_symbolic.py`/`verify_symbolic.py`, que validan cada contraejemplo contra el runtime de Catala (`scripts/verify_symbolic.py`, docstring) | **Rattle más fuerte en la clase de garantía** (prueba deductiva); no importable: Catala 1.3.2 no tiene SMT ni capa de prueba (`docs/SYMBOLIC_VERIFICATION.md` §1) y `AGENTS.md` fija Catala como única formalización |
| «Expect twenty runs or more» (`rattle:skills/rattle/SKILL.md:22`) | Reintentos acotados: `MAX_RETRIES = 2` (`scripts/wave2c_scheduler.py:104`), `MAX_AUDIT_FIX_ROUNDS = 2` (`:119`), `TASK_TIMEOUT_SEC`/`IDLE_TIMEOUT_SEC` (`:102-103`) y *thinking* adaptativo al reintentar (`thinking_for`, `run_wave2_queue.py:764`; `_retry`, `:2486`) | Quod mejor para una flota de agentes baratos; el consejo de Rattle es para una sesión supervisada |
| Spec fuera del alcance del agente | `catala-metadata` congelada con SHA-256 (`freeze_problems`, `orchestrate_wave2.py:390`) y contrato de ficheros por rol (`allowed_files`, `:516`) | Rattle no tiene nada parecido: sus contratos los escribe el propio agente y «you still need to review the contracts» (`rattle:rattle/docs/THREAT_MODEL.md:5`) |

## 3. Patrones de Rattle que sí reducen errores o bucles en Quod

Estado: **I** = implementado en el segundo commit (solo texto de prompts y `AGENTS.md`),
**P** = propuesto con parche, **N** = propuesto sin parche.

### P1 — No pasar una puerta debilitándola (I)

- Rattle: «Never get a pass by weakening a contract… If a claim can't be proved, say which goal is
  open and why» (`rattle:skills/rattle/SKILL.md:24`); «A contract can be too weak and still prove»
  (`:222`); un impossible `requires` «proves anything» (`references/errors.md:22`).
- Brecha en Quod: la regla existe solo para dos casos: `not cond` para silenciar un `Conflict`
  (`AGENTS.md` §1.2) y ajustar un caso del **Oracle** a la implementación (§5.2). Nada le dice al
  **Coder** que borrar, comentar o relajar un caso o un umbral de *su* `test_file` para obtener
  verde está prohibido, y es el atajo más barato para un modelo que lleva dos intentos en rojo.
  El mensaje de reintento del Coder (`coder_feedback`, `run_wave2_queue.py:1765`) tampoco lo decía.
- Cambio: `AGENTS.md` §5.14; `REPAIR_LOOP` (`orchestrate_wave2.py:730`) inyectado en los prompts de
  Coder y Oracle; tres líneas en `coder_feedback`. La salida correcta ya existía: `open_doubts` y
  `needs_adr` del cierre JSON, que el scheduler lee (`audit_findings`, `wave2c_scheduler.py:836`).

### P2 — Corregir de uno en uno y repetir el mismo comando (I)

- Rattle: «Close goals one at a time» (`rattle:skills/rattle/SKILL.md:22`); «A `Parse` or `Layout`
  error voids the whole file and hides every other error, so fix it first»
  (`rattle:skills/antt/SKILL.md:35`); bucle «Write… Check, and read the context»
  (`antt/SKILL.md:30-33`).
- Hecho comprobado en Quod: Catala se detiene en el primer error de cada módulo
  (`scripts/wire_wave2.py`, docstring de `cmd_typecheck`: «Catala para en el primer error de cada
  módulo: repite hasta verde»). Un agente que corrige tres cosas a la vez sin releer produce un
  segundo fallo distinto y gasta un intento del contador `MAX_RETRIES`.
- Cambio: primera línea de `REPAIR_LOOP` y de `coder_feedback`, con la prioridad de los errores de
  sintaxis (`>` inicial, `€`, paréntesis), que ya están en `CHEATSHEET`.

### P3 — Copiar los nombres, no adivinarlos (I, hipótesis sin medir)

- Rattle: «Never guess a name: copy it» (`rattle:skills/rattle/SKILL.md:17`); los nombres de
  campos salen de la forma del código y `f = record { zzz = tt }` los lista
  (`references/errors.md:11`); un `Scope` error ofrece el `use` correcto (`antt/SKILL.md:209`).
- Quod: el prompt del Coder ya incluye la `catala-metadata` congelada, pero **no cita
  `docs/SYMBOLS_INDEX.md`** (en `build_coder_prompt` solo aparece `docs/GLOSSARY.md` dentro de la
  propuesta de glosario). `AGENTS.md` §5.11 lo declara «inventario completo de símbolos».
- Cambio: tercera línea de `REPAIR_LOOP`. No hay corpus de errores de «unknown scope/field» para
  cuantificarlo; se deja como hipótesis (§6). El Oracle recibe la misma línea: el índice solo lista
  módulos, símbolos y campos, no lógica, así que no filtra el código del Coder.

### P4 — Leer el mensaje, no la caja (I el texto; P la versión estructural)

- Rattle: «For long output, first filter with `grep -E '^error|^    goal'`»
  (`rattle:skills/rattle/SKILL.md:17`); «Read the first sentence of a refusal: it mostly says what
  to write» (`antt/SKILL.md:32`). El verificador de Rattle está diseñado para eso: cada fallo trae
  el texto exacto a pegar (`SKILL.md:17`).
- **Defecto reproducido en Quod.** `typecheck_status` (`scripts/cross_check_wave2.py:293`) guarda
  solo las últimas 6 líneas crudas de `clerk typecheck`, y `judge` (`run_wave2_queue.py:1606`) cita
  `tail[-3:]`. `clerk` pinta cada error en una caja (`┌─[ERROR]─`, mensaje y `├─➤ fichero:pos`
  arriba, bordes abajo), así que lo que llega al Coder son los bordes. Mensaje real, persistido en
  `wave_state_dev.json` para `W5-ISD-MD-01:coder`:

  ```
  - el `clerk typecheck` global falla (│    │            ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾; └─ W4-LSC-02 — Reserva legal: dotación, disponibilidad y condición tras la reducción de capital; └─ Metadatos congelados por el Planner)
  ```

  Ni fichero, ni posición, ni la frase del error. El extractor que sí hace lo correcto ya existe y
  está probado: `wire_wave2.clerk_errors` (`scripts/wire_wave2.py:1118`), con alias en
  `wave2c_scheduler.py:1602`, y solo lo usa el smoke del merge (`wave2c_scheduler.py:1311`) y el
  cableado.
- Cambio (I): segunda línea de `REPAIR_LOOP` (`… 2>&1 | grep -A6 ERROR`; leer `fichero:posición` y
  la primera frase).
- Cambio (P): parche §5.1, que hace que el *feedback* lleve ese extracto en lugar de los bordes.

### P5 — «Sin veredicto» no es «veredicto en contra» (P→N, sin parche)

- Rattle: `ResourceLimit` (salida 3) «says nothing against the text» (`rattle:skills/antt/SKILL.md:233-235`)
  y «If `grind` stops at its own limit, that says nothing of the goal» (`rattle:skills/rattle/SKILL.md:185`):
  la herramienta distingue «refutado» de «no pude decidir».
- Quod: cuando `cross_check` no puede leer el informe devuelve `None`
  (`run_wave2_queue.py:1841-1874`), `judge` lo convierte en `shared: "no se pudo ejecutar el cruce
  ciego"` (`:1606`), `coder_feedback` se lo manda al **Coder** y `fail()` le cobra un intento
  (`wave2c_scheduler.py:1781-1784`, rama `verify_failed` en `:2428`). Es el primer mensaje de la
  tabla de feedback reales (`W4-IS-01:coder`). Con `MAX_RETRIES = 2` dos caídas de infraestructura
  escalan un ticket que el Coder entregó bien.
- Propuesta (no aplicada, toca contabilidad del scheduler): que `judge` marque ese caso como
  `Verdict.infra` y que el merge devuelva `MergeResult("retry", …)`, que ya existe, aplaza un minuto
  y **no gasta intento** (`wave2c_scheduler.py`, rama `result.status == "retry"`). Detalle en §5.2.

### P6 — Prueba de mutación: sí, pero fuera del agente (N)

- Rattle: «break the body on purpose and check that the build refuses it»
  (`rattle:skills/rattle/SKILL.md:222`, `references/errors.md:22`); «Finish by planting bugs»
  (`large.md:16`).
- Quod ya tiene la herramienta correcta: `scripts/mutation_test.py` (`docs/MUTATION_TESTING.md`)
  muta **una copia temporal** y nunca el checkout. Pedirle a DeepSeek que mute a mano su propio
  módulo y «lo revierta» arriesga commitear el mutante. Propuesta: usarlo como evidencia
  **no bloqueante** del Auditor tras fusionar (la política vigente dice que ningún piloto es
  puerta; este tampoco debería serlo).

## 4. Qué no tiene sentido importar

| Elemento de Rattle | Por qué no |
| :--- | :--- |
| Tácticas (`omega`, `grind`), `unfolding`, rule sets, límites de pasos (`antt/SKILL.md:117-125, 179-198, 233-241`), tabla de «Habits to drop» Lean/Agda (`:140-169`) | Específico de un asistente de pruebas. Catala 1.3.2 no tiene capa de prueba (`docs/SYMBOLIC_VERIFICATION.md` §1) y `AGENTS.md` prohíbe Lean como oráculo |
| Bucle `bazel run //PKG:NAME.dev` con «goals abiertos» (`rattle:skills/rattle/SKILL.md:13-22`) | Su herramienta *emite el texto a pegar*; `clerk` no. Lo transferible es el hábito (P2, P4), no el bucle |
| Enrutar con `AGENTS.md` → skill y progresividad de carga (`rattle:AGENTS.md:3-7`) | Depende de que el agente obedezca y no está verificado que el arnés de DeepSeek cargue Skills. Quod **inyecta** el contenido: más determinista. Revisar solo si se confirma soporte nativo |
| «Expect twenty runs or more» (`rattle:skills/rattle/SKILL.md:22`) | Contradice `MAX_RETRIES`/timeouts de Quod y multiplica el gasto de una flota |
| «Under a time limit, read the clock with `date`» (`:22`) | Quod mata por `TASK_TIMEOUT_SEC` (1800 s) e `IDLE_TIMEOUT_SEC` (300 s) y el agente no los conoce, pero decirle «commitea antes» cambia qué entregas tardías se aceptan (`wave2c_scheduler.py`, «Entrega tardía») y no hay datos. Se anota, no se aplica |
| `proved = False`, `unproved`, `axioms` como válvulas (`:24`) | Quod no tiene equivalente y no debe crearlo: la válvula de Quod es `open_doubts`, que escala |
| Mutar a mano dentro del agente (`:222`) | Riesgo de commitear el mutante; ver P6 |
| Estructura de 248 líneas por skill con anexos | Los prompts de Quod ya van por ticket y a ~29 KB; añadir skills sin medir infla contexto |
| Threat model (`rattle:rattle/docs/THREAT_MODEL*.md`) | Es el de un compilador verificado; el de Quod es el pipeline legal y ya vive en `AGENTS.md` §1 |

## 5. Propuestas no aplicadas

### 5.1 Parche: el feedback de `typecheck` lleva el error de `clerk`

Fichero: [`docs/proposals/rattle_typecheck_errors.patch`](proposals/rattle_typecheck_errors.patch).
Aplica con `git apply` sobre este commit y toca cuatro ficheros:

- `scripts/cross_check_wave2.py::typecheck_status`: si el `typecheck` falla, añade
  `errors` (hasta 8 líneas `- fichero:pos: mensaje`, sin ANSI) usando `wire_wave2.clerk_errors`
  con import perezoso. Se conserva `tail`, así que el formato es compatible hacia atrás.
- `scripts/run_wave2_queue.py::judge`: si hay `errors`, los usa para **atribuir** el fallo (el
  nombre del fichero del Oracle o del Coder ahora aparece) y para el detalle; si no, cae a `tail`.
- Tests: `TypecheckStatusTest` (caja con ANSI → línea con fichero, posición y frase) y
  `test_el_typecheck_cita_el_mensaje_y_no_los_bordes_de_la_caja`.

Verificado en un worktree desechable: los dos módulos de test pasan (164 tests) y el segundo test
**falla sin el cambio** con el mensaje real de §3/P4 (`…falla (│ │ ‾‾‾‾‾; └─ Metadatos congelados)`).
Riesgo: `judge` y `cross_check_wave2` están en la ruta del `merge_worker`; el cambio solo añade una
clave y una rama de lectura, pero el `quod-feeder` carga el código al arrancar, así que se
recomienda fusionarlo en una ventana en la que el servicio se reinicie igualmente. Reversión:
`git revert`.

### 5.2 Propuesta: caídas del cruce no cuestan intento al Coder (P5)

Sin parche porque toca la contabilidad del scheduler. Cambios concretos:

1. `run_wave2_queue.py::judge`, rama `report is None`: en vez de `verdict.shared.append(...)`,
   poner `verdict.infra = True` (campo nuevo en `Verdict`, por defecto `False`).
2. `wave2c_scheduler.py::_ticket_unit`: si `verdict.infra`, devolver
   `MergeResult("retry", "cruce ciego sin informe", …)` en lugar de `verify_failed`; la rama
   `retry` ya aplaza `MERGE_RETRY_SEC` sin gastar intento.
3. Tope para no reintentar para siempre: contar `infra_retries` por unidad y escalar con
   `reason="merge"` al tercero.
4. Tests: `judge(ticket, None).infra`, y un `_ticket_unit` con `cross` devolviendo `None` que acabe
   en `retry` sin tocar `task.attempts`.

### 5.3 Otras notas

- **Deriva documental** (sin tocar, está en el scheduler): el docstring de
  `scripts/wave2c_scheduler.py` dice `TASK_TIMEOUT_SEC (900 s)` e `IDLE_TIMEOUT_SEC (240 s)`; las
  constantes valen 1800 y 300 (`:102-103`).
- **Corpus de errores de Catala** (P7, de `references/errors.md`): la tabla síntoma → causa →
  qué escribir de Rattle funciona porque sus errores son estables y se acumularon. Para Quod hay
  que acumular primero: guardar el `clerk_errors(...)` de cada `verify_failed`/`ESCALATED` (hoy no se guarda: p. ej.
  junto a `_target/wave_state_escalations/<tarea>.err`) y, con ~50 casos, redactar
  `docs/CATALA_ERRORS.md` con los reales. Inventar la tabla ahora sería lo que esta auditoría
  evita.

## 6. Cómo contrastar el efecto

Los cambios del segundo commit son texto: no pueden romper una ejecución (los tests de prompts y
el aislamiento del Oracle siguen en verde, §7), pero tampoco hay prueba de que reduzcan reintentos.
Línea base: 88 de 270 tareas Coder/Oracle con ≥1 reintento en la cola leída (§1.3). Tras fusionar,
comparar la misma tasa en las siguientes ~100 tareas y revisar a mano 10 reintentos para ver si el
Coder todavía debilita un test o corrige varios errores a la vez. Si no se mueve, retirar
`REPAIR_LOOP` es un `git revert` del segundo commit.

## 7. Verificación realizada

| Comprobación | Resultado |
| :--- | :--- |
| `python3 -m unittest discover -s scripts/tests` (orden del CI, `.github/workflows/ci.yml`) | 985 tests OK, 6 omitidos (incluye los 2 tests nuevos) |
| `python3 scripts/orchestrate_wave2.py safety-net` frente a `docs/WAVE2C_SAFETY_NET.md` | sin deriva (no se tocaron las reglas) |
| `python3 scripts/check_repo.py` | OK (rc 0; 58 avisos de fronteras y backlogs que ya existían en `main`) |
| `python3 scripts/check_contracts.py` | OK (rc 0; 105 *mismatch* y 737 *pending* ya registrados) |
| `quod-feeder` / `auto/staging` | no tocados; los datos de §1.3 se leyeron en solo lectura |
