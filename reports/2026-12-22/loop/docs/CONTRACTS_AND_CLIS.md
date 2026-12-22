# Contratos y CLI v0.3

## 1. Contrato existente / extensión requerida

La fachada 1.0 se invoca como `python3 <tools_root>/scripts/pipeline_api.py <comando> [args] --out <tmp_unico.json>` con cwd data_root. El sobre cerrado tiene contract, command, subject, ok, verdict, data, problems, quod_sha, duration_s (campos obligatorios según esquema). Exit 0 pass, 1 fail, 2 usage, 3 infra, 4 not_ready. No confiar solo en exit code.

La rama aislada de fase 1a acepta `QUOD_PIPELINE_CONTRACT=1.1` para la enumeración del corpus y el carril técnico. Por defecto entrega 1.0 y sus capacidades originales. El adaptador pide 1.1, verifica `schema_version: "1.1.0"`, guarda por separado `quod_api_sha` y `quod_sha`, y fija el segundo al paginar.

`corpus list --tax-year 2026 --scope estatal` reutiliza el inventario del generador de cobertura y comprueba la huella declarada de cada fuente efectiva, incluidas las instantáneas configuradas en el manifiesto. El cursor está vinculado al snapshot completo del perímetro y el CLI detecta cambios, duplicados y páginas truncadas antes de reconciliar. Una norma sin índice de preceptos en el perímetro devuelve `not_ready`. Los vínculos a ticket y módulo solo se informan cuando son unívocos. La incorporación automática al corpus de las dependencias y de los manifiestos técnicos queda pendiente.

La tabla recoge el alcance previsto para la fase 1a completa.

| Comando propuesto | Entrada | Salida |
|---|---|---|
| corpus list | perímetro, ejercicio, SHA fijado, `cursor`, `limit` | inventario paginable estable (`snapshot_id`, `total`, `next_cursor`, `items[]`); cada ítem incluye `obligation_id`, `norm_id`, `precept_id`, `tax_year`, `jurisdiction`, `source_path`, `source_sha256`, `vigencia`, `computability`, `legal_refs[]`, `hard_exec_deps[]`, `module_ref`, `ticket_id`, `evidence_ref`; incluye no enlazados |
| prepare-unit | `unit_id`, `obligation_ids[]`, `source_hashes`, `idempotency_key` | `spec_hash`, `allowed_write_paths[]`, `scope_refs[]`, `hard_exec_deps[]`, `invariants[]`, `required_gates[]`, `needs_adr`, `ambiguities[]` |
| gate technical | `unit_id`, `base_sha`, `source_snapshot_hash`, `spec_hash` | `checks[]` (`name`, `status`, `applicable`, `skip_reason`, `log_sha256`), `failure_class` (`code\|normative\|infra\|target_broken\|null`), `problems[]` reproducibles, `code_sha256` |
| integrate-technical | `unit_id`, `candidate_sha`, `evidence_refs[]` | `manifest_hash`, `changed_registry_paths[]`, `obligations_completeness` (`complete\|partial` por obligación), sin elevación legacy; no mueve refs (integrator hace CAS) |
| evidence list/verify | `obligation_id` o `unit_id`, `ref`, `expected_hashes` | `valid`, `matched_evidence_id`, `scope_ref`, `completeness`, `mismatch_fields[]`; ausencia explícita (`null`) |

Capacidades anunciadas por `version` en 1.1 (borrador de negociación): `contract: "1.1"`, `capabilities: ["corpus_list", "prepare_unit_estatal", "gate_technical", "integrate_technical", "evidence_verify"]`, `tools_sha`, `env_hash`, `schema_version`. Si falta cualquiera de las capacidades requeridas o no coincide el esquema, el loop aborta con código `4` (`not_ready`) antes de despachar trabajo.
 
Los comandos actuales backlog list, launch-check, prompt <role> <target>, verify-scope, gate, integrate --audited, wire, coverage y symbols mantienen semántica legacy. El modo técnico necesita integración propia; no inventar report Oracle ni aprovechar un cierre ausente que dé pass. La ruta de pruebas golden existente acepta --golden-dir, --case, --json y --require-all: leer status y aserciones; nunca un partial o stale_target como pass completo.

## 2. CLI del loop

| Comando | Propósito |
|---|---|
| init --config PATH (previsto) | Verifica capacidades, esquema, target piloto y autorización de suscripción sin sobreconsumo; migra SQLite reversible |
| sync-corpus --scopes ... --dry-run | Snapshot íntegro; reconciliación de obligaciones y unidades, invalidación de evidencias, inventario de no computables |
| status --json / report | Estado, cuotas, cobertura técnica/externa/legacy separadas por obligación |
| run --once / --max-units N / --max-workers N / --dry-run | Bucle acotado o servicio continuo; espera si quedan unidades no listas; no marca fin por cuota |
| pause / resume --provider P / --all | Pausa ámbito; reanudación comprueba cuota, credenciales y lease |
| escalations --kind legal|code|infra|dependency | Listado con evidencia |
| retry UNIT --reason TEXT | Reapertura humana trazable, sin alterar pruebas |
| validate (previsto) --split dev|heldout|all | Carril B separado; registra por aserción; promoción solo por política aplicable |

--json emite un único objeto; stderr logs humanos; --dry-run no modifica Git, DB, proveedor ni servicio. Códigos loop 0 completado, 1 fallo verificable, 2 uso/config, 3 infra/cuota, 4 no listo; reportar motivo/pendientes. No CLI de auditor obligatorio ni modo dual_blind en MVP. Bench y wrappers avanzados se posponen; piloto con métricas mínimas reproducibles.

### Comprobar un candidato preparado

Sincroniza primero el corpus de la base aislada en una SQLite local. El commit base debe contener `docs/TECHNICAL_UNITS.json` con esquema `quod.technical_units/1` y una entrada para la unidad. El plan fija, por obligación, módulo, scope, test protegido, fuente, huella y completitud esperada. Prepara un checkout limpio del candidato, hijo directo de la base, con el entorno Catala de Quod disponible.

```sh
node src/cli.ts check-candidate --db /ruta/cola.sqlite --unit ID_UNIDAD \
  --base-sha SHA_BASE --tools-root /ruta/quod-tools --data-root /ruta/candidato --json
```

El comando lee SQLite y ejecuta las puertas sobre el checkout indicado. Conserva el compilador, los límites del diff y los tests protegidos del contrato. Guarda la evidencia y el manifiesto bajo `quod-technical/` en el directorio Git común del repositorio de datos. Para comprobar un manifiesto, usa `evidence verify --manifest-hash HASH --obligation-id ID --expected-hashes-json JSON` con el contrato 1.1 y compara el SHA del candidato y la huella de la fuente. La operación conserva las refs, los estados de SQLite y la completitud declarada por cada obligación. El carril rechaza obligaciones vinculadas a tickets legacy que requieran sus propias puertas.

### Integrar un borrador de Luna en el piloto

Sincroniza la cola contra la base indicando el nombre completo del ref mediante `--target-ref refs/heads/pilot/NOMBRE`. La rama destino debe existir, apuntar a la base y estar libre en todos los worktrees. Mantén el checkout de datos en la base con `HEAD` desacoplado.

```sh
node src/cli.ts pilot-draft --db /ruta/cola.sqlite --unit ID_UNIDAD \
  --base-sha SHA_BASE --tools-root /ruta/quod-tools --data-root /ruta/base \
  --integrate-ref refs/heads/pilot/NOMBRE --export-to /ruta/borradores --json
```

En un piloto autorizado, añade `--luna` a la primera exportación para despachar una unidad de un único módulo. El CLI abre una sesión efímera con la cuenta de ChatGPT ya iniciada en Codex. Antes de enviar el esqueleto, el alcance y las invariantes, comprueba el modelo `gpt-6-luna`, la política de aprobación `never` y el aislamiento de herramientas e instrucciones heredadas. Si hay inventario MCP, un cambio de modelo, un evento de herramienta o un fallo de protocolo, el comando termina sin publicar el borrador. Cada turno tiene un plazo de dos minutos, con límites de 64 KiB de entrada y 32 KiB de respuesta. El tiempo de verificación del controlador se mide aparte. La asignación queda registrada incluso si falla el intento y otro `--luna` para esa unidad se bloquea.

`node src/cli.ts luna-check --json` prueba el mismo transporte con un ejemplo sintético. En el devShell de Quod, añade `--verify-catala` para interpretar el borrador y comprobar que devuelve el valor esperado. Probado con Codex CLI 0.179.0 y Catala 1.3.2. El modo aislado es experimental y el CLI exige que el servidor confirme que está activo.

Para redacción manual, entrega a una sesión Luna independiente el directorio privado devuelto y las instrucciones de la unidad. La exportación manual repetida para la misma unidad y versión devuelve ese mismo directorio. Cada módulo numerado puede recibir un bloque Catala adicional y debe conservar el esqueleto byte por byte.

Cuando Luna termine, repite el comando con `--import-from DIRECTORIO_DEVUELTO` en lugar de `--export-to` y sin `--luna`. El controlador crea el commit en un worktree junto a la cola SQLite, ejecuta las puertas y valida la evidencia por obligación. El integrador actualiza la rama mediante CAS y registra `PARTIAL` o `FORMALIZED`. La evidencia parcial queda en el historial sin pasar a evidencia vigente completa. El diario conserva scopes y hashes para recuperar una interrupción después del CAS. Si repites la importación con el mismo borrador y la rama apunta a su candidato, el CLI devuelve el manifiesto ya registrado.

### Ejecutar varias unidades con Luna

Sincroniza una SQLite dedicada a la rama piloto antes de la primera ejecución. Fija cada unidad autorizada en el plan congelado de la rama con `automation_tier` igual a `T1` o `T2`. Cada unidad requiere su propio módulo, esqueleto y test protegido. Ejecuta desde el devShell de Quod.

```sh
node src/cli.ts run --luna --db /ruta/cola.sqlite \
  --tools-root /ruta/quod-tools --data-root /ruta/base \
  --target-ref refs/heads/pilot/NOMBRE --draft-root /ruta/borradores \
  --unit ID_PRIMERA --unit ID_SEGUNDA --json
```

El planificador procesa la lista en orden con un redactor por unidad. Cada integración aprobada se convierte en la base de la siguiente. Al repetir el lote, comprueba los resultados que siguen en el historial de la rama y reanuda los borradores registrados. Ante un fallo, devuelve los resultados acumulados y las unidades pendientes. Si la sesión anterior se cerró antes de publicar un borrador, la asignación registrada requiere revisión del operador. `--max-units` acota las unidades que avanzan por ejecución. Usa una cola SQLite por rama piloto.

Para dejar el planificador en primer plano, sustituye la lista de `--unit` por `--watch --poll-seconds 30`. Puedes añadir `--sync --scopes estatal --tax-year 2026` para conciliar el corpus al arrancar y cuando cambien las fuentes, el inventario o el plan congelado de la rama. El planificador prioriza el borrador pendiente y aplica el orden de prioridad de SQLite.

Tanto `sync-corpus` como `run --luna --watch --sync` respetan primero las obligaciones explícitas de cada unidad T1 o T2 de `docs/TECHNICAL_UNITS.json`. La opción `--max-articles-per-unit N` admite enteros positivos y limita la agrupación automática del resto a tres artículos por defecto. `--max-units` controla el tamaño del lote de despacho. Una sincronización conserva las asignaciones existentes y rechaza los conflictos con un plan explícito. Para repetir un plan con otra agrupación usa una cola nueva.

La API 1.1 puede indicar `section_anchor` y `source_line` para agrupar por sección y ordenar por posición en cada fuente efectiva. Los cierres heredados de cobertura (`inherited_status` con valor `contrastado`, `auditado` o `validado_aeat`) se excluyen al crear trabajo nuevo y conservan su estado técnico independiente. La referencia `evidence_ref` se reserva para manifiestos completos que coinciden con el checkout y las herramientas. Una evidencia parcial deja trabajo pendiente. Véase la [repetición del piloto civil](pilotos/2026-12-21-civil/README.md#repetición-desde-una-cola-vacía).

El bloqueo por rama impide que dos planificadores trabajen a la vez, incluso si usan distintos worktrees del mismo repositorio. Al reiniciar, el diario permite recuperar una integración interrumpida. Los fallos de infraestructura de la puerta técnica y los plazos agotados al preparar o comprobar una unidad permiten dos reintentos, tras 10 y 20 segundos. Si ya hay un borrador publicado se reutiliza. Ante un timeout de Luna, un cierre de Codex durante la revisión que impida reparar o un fallo transitorio del turno, el supervisor conserva el historial, retira el borrador interrumpido y reintenta a los 10 y 20 segundos. Si se agotan ambos reintentos, registra `ESCALATED_INFRA` y continúa con la siguiente unidad. Los errores de cuota, pausa e infraestructura se comunican con código 3 en el lote. El código 4 se reserva para estados que requieren intervención. Los errores de aislamiento detienen el piloto. Una duda normativa, un bloqueo de la unidad o un fallo de código reproducible se registra en la cola y el planificador sigue con las demás unidades. Si el intento se interrumpió antes de publicar, la asignación queda para revisión y requiere una decisión antes de volver a despachar. Las inconsistencias de la rama o los fallos de aislamiento de Luna detienen el proceso.

El campo `remaining` cuenta las unidades pendientes del lote solicitado. Puede valer cero aunque haya obligaciones parcialmente cubiertas. Un estado `PARTIAL` genera una unidad residual en la cola. El supervisor solo la ejecuta si su identificador figura en el plan congelado con nivel T1 o T2 y pertenece al ámbito solicitado.

Con `--json` escribe los resultados y las sincronizaciones en JSONL. Al recibir `SIGINT` o `SIGTERM` deja terminar la unidad activa antes de salir.

La puerta técnica dispone de diez minutos para compilar y ejecutar las comprobaciones. El resto de llamadas al pipeline tiene un plazo de dos minutos por llamada. En sistemas POSIX, al vencer el plazo se cancela el grupo del proceso, incluidos los compiladores que lo heredan. Al repetir un lote explícito, el planificador verifica cada manifiesto contra la evidencia de SQLite y comprueba la pertenencia de los commits al historial de la rama.

### Recuperación y límites del piloto

Indica `jurisdiction` y `tax_year` en la entrada de cada unidad de `docs/TECHNICAL_UNITS.json`. Estos dos campos juntos tienen prioridad sobre cualquier año incluido en el identificador. En planes anteriores, el supervisor consulta los identificadores de obligación y `sources/MANIFEST.json` del mismo commit. Las unidades sin ámbito identificable se mantienen visibles como `MISSING` si faltan en la cola. T3 permanece excluido.

Tanto `--unit` como `--watch` registran los fallos. Un reintento automático de infraestructura reutiliza el borrador publicado. Un `retry` explícito de una escalada o la invalidación de una fuente retira la asignación activa en la misma transacción. El evento `pilot_draft_superseded` conserva la referencia al directorio anterior. La nueva asignación usa la base vigente.

En una redacción nueva, un fallo local de `typecheck` se verifica dos veces sobre el mismo commit. Si coinciden código, comprobaciones y problemas del módulo autorizado, Luna puede corregirlo una vez en el mismo hilo. Solo se envían categorías predefinidas y números de línea. Cada turno dispone de 1 MiB de protocolo. Si Codex anuncia un reintento antes de confirmar el inicio del turno, se espera la respuesta y se comprueba que coincida con el identificador recibido, si lo había. El segundo candidato vuelve a pasar las puertas completas. Si se interrumpe la reparación, se conserva el resultado del primer intento y se registra el evento `pilot_repair_interrupted`. No se reabre una sesión terminada para reparar borradores recuperados.

`pause --db RUTA` y `resume --db RUTA` utilizan el grupo predeterminado de la cola. Al reanudar el grupo predeterminado se retira el plazo de espera de cuota de las unidades piloto en `WAITING_PROVIDER`. La pausa y las señales de cierre impiden despachar nuevas unidades y dejan terminar la unidad activa, incluida la reparación en el mismo hilo. El supervisor elimina el worktree descartado antes de solicitar el segundo turno. Una señal de cuota reconocida en cualquiera de los dos turnos abre el circuito durante cinco minutos y deja la unidad en `WAITING_PROVIDER` sin consumir reintentos de infraestructura. Al descartar el borrador se restablece el presupuesto de reparación de la nueva redacción. Se conserva el historial y se retira la asignación interrumpida. El supervisor espera incluso si es la última unidad de `--drain`. Al vencer el plazo vuelve a despacharla con la base vigente. Si llega una cuota en el segundo turno después de una pausa y reanudación, se abre el circuito con la generación vigente. Se respeta cualquier pausa con vencimiento posterior. Un turno válido cierra la sonda antes de comprobar el candidato. Si el intento se interrumpe sin respuesta, se libera la sonda para el siguiente despacho. Un fallo del protocolo de aislamiento sigue siendo fatal. Consulta `active_luna_attempts` en `status --json` o `report --json`. Los intentos sin resultado tras un cierre abrupto se registran como cancelados al recuperar el bloqueo.

Desde la versión 4 del esquema SQLite, `pilot_drafts.published` distingue el archivo publicado de un esqueleto o una reparación en curso. El supervisor retira las asignaciones automáticas sin publicar al recuperar el bloqueo de la rama y conserva sus directorios para diagnóstico. Solo reutiliza borradores publicados. Si falla un generador de índices o cobertura, se aplica el límite de reintentos de infraestructura. La verificación de cambios en `clerk.toml` requiere Python 3.11 o posterior con `tomllib`.

La verificación histórica de la API 1.1 lee manifiestos desde el directorio Git común y compara las huellas suministradas, incluido el commit candidato. El checkout inicial puede permanecer en la base. Si cambia este contrato habrá que verificar cada evidencia sobre su propio commit.

### Ejecución autónoma hasta agotar el plan

Con una cola inicializada, un checkout aislado y la rama piloto autorizada sin abrir en ningún worktree, ejecuta desde la raíz de quod-loop en el entorno de Catala y Codex

```sh
node src/cli.ts run --luna --watch --drain --sync \
  --scopes estatal --tax-year 2026 --poll-seconds 5 --max-units 2 \
  --db "$COLA" --tools-root tmp/quod-phase1a --data-root "$CHECKOUT" \
  --target-ref refs/heads/pilot/NOMBRE --draft-root "$BORRADORES" --json
```

El supervisor procesa lotes de hasta `--max-units` unidades, espera los reintentos y recupera las asignaciones caducadas. Antes de crear candidatos exige 12 GB libres en el volumen de la cola. Al cerrar el lote elimina los worktrees que creó, incluso si un generador dejó cambios sin confirmar. Conserva los borradores y la evidencia. Para mantenerlo a la espera de cambios, omite `--drain`.

Con `--drain`, el último evento indica el resultado del plan T1/T2 dentro del ámbito elegido. Al terminar comprueba el historial de Git, el diario de integración y el manifiesto por obligación. El código 0 indica que todas las unidades seleccionadas terminaron con evidencia verificada. El evento incluye `partial`, `formalized`, `blocked` y `coverage_complete`. Exige también `coverage_complete=true` si necesitas cobertura técnica completa del plan. Una integración parcial puede dejar residuales fuera del plan. Ninguna de estas señales acredita validación jurídica o de la AEAT.

Una selección vacía, una unidad ausente del inventario o una escalada pendiente dan código 4 al cierre. Un cierre interrumpido mediante señal puede devolver 130. Ante una interrupción vuelve a usar la misma cola, rama y directorio de borradores. Revisa las escaladas y el plan antes de ampliar el alcance.

## 3. Configuración de ejemplo (documental)

```toml
[quod]
tools_root = "/ruta/quod-tools"
data_root = "/ruta/quod-pilot"
worktrees_root = "/ruta/quod-worktrees"
target_branch = "pilot/quod-loop"
scopes = ["estatal", "galicia", "madrid"]

[limits]
max_workers = 6
max_attempts_code = 3
max_infra_retries = 3
max_tool_turns = 25
max_tokens_per_attempt = 120000
worker_timeout_s = 600
min_free_disk_gb = 12
min_free_mem_gb = 3

[providers.coder]
adapter = "api"
provider = "opencode-go"
model = "REEMPLAZAR_MODELO_AUTORIZADO"
api_key_env = "OPENCODE_API_KEY"
billing_mode = "subscription_only"
allow_paid_overage = false
quota_pool = "go-account-local-id"
# Si /inference/go/v1/usage no expone use_balance por API, exigir atestación
# explícita del operador antes de iniciar (fecha, cuenta y verificación manual).
use_balance_attestation = ""
```

Valores operativos son iniciales y ajustables por piloto. No activar Use balance; comprobarlo por configuración de cuenta autorizada antes de lanzar. No asumir que una bandera local cambia la facturación remota. Si la API de uso no expone el estado de `Use balance`, `init` exige una atestación explícita vigente del operador (cuenta + fecha de comprobación en consola); sin comprobación API ni atestación válida, bloquear el arranque. Usar endpoint API Go, catálogo de modelos y uso documentados, User-Agent propio y x-opencode-session estable por sesión. No meter claves en logs/DB/Git. El worker no recibe las credenciales de transporte.

## 4. Runner y checkpoints

RoleRequest: attempt_id, unit_id, lease_generation, fuente/spec hash, base/tool SHA, workspace (`<worktrees_root>/<unit_id>-g<generation>`), rutas permitidas, timeout y presupuesto (`max_tool_turns`, `max_tokens_per_attempt`). Dos bucles acotados: el **bucle interno** de llamadas a herramientas dentro de un mismo intento (tope `max_tool_turns` y `max_tokens_per_attempt`) y el **bucle externo** de reparación determinista (`attempts_code` `1..K`) tras los fallos del `verifier` independiente. Una sesión por intento lógico/unidad, reparaciones en contexto; al expirar el lease no aceptar resultados tardíos.

Checkpoint (guardado fuera de SQLite, referenciado por SHA-256 en evento/intento): almacena el `git diff` del worktree sobre `base_sha`, un resumen acotado de mensajes/diagnósticos (sin secretos ni credenciales), `spec_hash`, `source_snapshot_hash` y contador de intento. Al reanudar desde `WAITING_PROVIDER`/`WAITING_RETRY` con nuevo lease: si `target_branch` no avanzó, restaurar patch y continuar; si `base_sha` avanzó sin conflicto, rebasar sobre el nuevo `base_sha`; si hay conflicto o cambió `source_snapshot_hash`, descartar checkpoint y reiniciar el intento limpio (sin consumir `attempts_code` si la pausa fue por cuota/infra).

Herramientas: leer_fuente y leer_codigo (fuentes, glosario, ADR, módulos/deps autorizados y tests dev); escribir_modulo (rutas exactas, sin traversal/symlinks, sin alterar guardas/expected externos); correr_verificaciones (targets tipados, ningún shell arbitrario); cerrar_informe (manifest de cambios y dudas, no certifica gates). La preparación registra un contrato congelado mediante herramienta tipada del controlador. Verificador independiente del LLM corre las mismas puertas obligatorias y toma evidencia. Rutas comprobadas tras resolución real y worktree aislado.

RoleOutcome: candidate/ref, changed_files, diagnostics, check_artifacts, outcome=ok|code|normative|quota|infra|usage|target_broken, tokens/tiempo si disponibles. Un error code debe apuntar a check reproducible; si el agente cambia un test protegido denunciarlo, no aceptar verde. Las dudas del redactor bloquean solo si falta criterio indispensable; avisos de otros LLM se registran sin reintento automático.

## 5. Validación y diagnóstico

Índice externo al JSON fiscal cerrado: case version/hash, split, review_status, fuente, ejercicio, mapeo aserción→obligaciones, revisión y evidencia. El runner existente recibe solo el caso en directorio de validación aislado. Resultado por aserción = pass/fail/skipped/documented/stale/error; caso pass completo solo si todas ejecutadas y correctas, sin backend obsoleto.

Para abrir reparación desde heldout, registrar discrepancia verificada y mover en transacción/versionado el caso revelado a dev **antes** de entregar feedback reproducible (entradas imprescindibles, aserción, esperado/actual y cita). No filtrar otros casos. Mantener el historial del split y reponer heldout independiente.

## Límites operativos de la cola Luna

El piloto trabaja con una obligación por unidad congelada y un único módulo editable. La agrupación automática del inventario sigue disponible para otras colas. Ante una reapertura de código ya integrado hay que congelar un nuevo esqueleto y conservar el módulo anterior como dependencia. El drenaje contrasta el plan de cada unidad y el árbol ejecutable con el candidato integrado. Un cambio de un módulo ya implementado exige nueva verificación.

Para recuperar el piloto, detener el supervisor, copiar SQLite con su API de backup, guardar el directorio `quod-technical` de `git rev-parse --git-common-dir`, los borradores pendientes y la rama con sus ancestros. Restaurar juntos repositorio, evidencias y cola, conservando las rutas de los borradores. Verificar la integridad SQLite y ejecutar el drenaje sobre la copia. Un clon de Git aislado no reconstruye el historial de la cola.

La cola en disco usa WAL y `synchronous=FULL`. Git sincroniza los objetos confirmados y las referencias. Si se pierde la respuesta de `update-ref`, el integrador lee la rama antes de decidir y conserva el diario preparado si la lectura falla. Al reiniciar hay que resolver los diarios pendientes antes de sincronizar. Las pruebas de corte de procesos no simulan una avería física del almacenamiento.

El comando `pause` bloquea nuevos despachos durante 30 minutos por defecto. La salida muestra el vencimiento en `open_until`. Usa `--minutes` para cambiar la duración o `resume` para reanudar antes. La unidad en curso puede terminar.


El piloto requiere fijar la revisión de herramientas y el entorno de compilación durante la vida de la cola. Si cambian, se detiene antes de certificar el drenaje. Para reproducir la evidencia original, restaura ese checkout de herramientas y su devShell. Para certificar con versiones nuevas, usa una rama aislada desde los esqueletos congelados y una cola nueva, ejecuta las puertas y conserva ambos juegos de manifiestos. No edites las huellas almacenadas. Los cambios en fuentes ajenas al plan se sincronizan sin invalidar las unidades que no las usan.

## Congelar una ronda sin perder los planes anteriores

Desde quod-loop ejecuta `node tools/freeze-plan.ts RAIZ_QUOD PLAN_NUEVO.json` en la copia de preparación, antes del arranque del supervisor. El segundo argumento contiene el plan completo de la ronda activa. Si se omite, el comando solo recupera el historial. Se requiere un checkout con historial suficiente y sin cambios pendientes en `docs/TECHNICAL_UNITS.json`.

El comando copia cada versión del plan disponible en la primera línea de ascendencia de Git a `docs/technical-plans/<commit>.json`. Comprueba los archivos ya existentes y se detiene si difieren. Solo entonces sustituye de forma atómica el plan activo. Revisa y confirma en Git el historial, el plan y las pruebas antes de lanzar el piloto. Una copia superficial solo permite recuperar los commits disponibles localmente.

El supervisor lee exclusivamente `docs/TECHNICAL_UNITS.json`. Esto permite conservar contratos originales y residuales para inspección sin asignar dos veces la misma obligación. El archivo histórico por sí solo no acredita una integración.

### Dudas normativas del piloto

Para detener una unidad antes de enviarla al redactor, escribe la pregunta en el array `ambiguities` de la unidad del plan. La API de Quod desde `aa46aca` también reconoce `needs_adr: true` sin texto. Un valor falso nunca anula una pregunta abierta. El redactor puede responder `DUDA_NORMATIVA` en cualquiera de los dos turnos. El supervisor registra `ESCALATED_LEGAL`, vincula la obligación cuando es única y continúa con las demás unidades independientes. La detección por el modelo no garantiza identificar toda ambigüedad.

Consulta `node src/cli.ts escalations --db RUTA --json`. El drenaje termina con código 4 si quedan decisiones pendientes, incluso si el resto se integró. El reinicio conserva la incidencia. Para reabrirla se necesita una decisión documentada y un plan actualizado que retire la duda. Un reintento por sí solo no resuelve la cuestión jurídica.
