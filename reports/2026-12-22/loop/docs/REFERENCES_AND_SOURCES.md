# Referencias y hechos históricos

## Auditoría v0.3 (2026-12-21)

Se revisó `quod-loop` `main` `166eec6` (especificación v0.2) y se incorporaron mejoras documentales sin código ejecutable:

- **DDL y máquina de estados (`docs/STATE_MACHINE_AND_SQLITE.md`):** añadidos `unit_obligations.disposition` + índice único parcial `idx_obligation_active_unit` (evita solapamiento activo tras `PARTIAL` + unidad residual), tabla `escalations` + `idx_escalations_open`, `technical_evidence.code_sha256`, tabla puntero `obligation_current_evidence`, `validation_runs.split_at_run`, `CHECK` de coherencia entre `state`/`lease_owner`/`resume_state`, `CHECK(unit_id != depends_on_id)`, gramática canónica de `reservations.resource_key` (`file:`/`scope:`/`global:`) e índice único parcial `idx_journal_active_ref`.
- **Verificación en memoria de la DDL v0.3 (`sqlite3 :memory:`):** doble ejecución idempotente, `PRAGMA integrity_check = ok`, y verificación de los 9 invariantes nuevos (rechazo de estado activo sin lease, `READY` con lease, `WAITING_PROVIDER` sin `resume_state`, auto-dependencia, reserva sin prefijo canónico, doble asignación activa en `unit_obligations`, escalada abierta con `resolved_at`, doble diario activo sobre el mismo `target_ref`; aceptación de `split_out` + residual, `technical_evidence` + `obligation_current_evidence`). No sustituye pruebas reales de migración, WAL ni concurrencia.
- **Contratos y ejecución (`SPEC.md`, `docs/CONTRACTS_AND_CLIS.md`, `docs/ARCH_AND_COMPONENTS.md`):** campos explícitos y negociación `capabilities` del borrador `pipeline_api.py` 1.1, agrupación estable anclada ante `art_12_bis`/derogaciones, layout de worktrees por generación (`<unit_id>-g<generation>`), separación de bucle interno (`max_tool_turns`/`max_tokens_per_attempt`) vs reparación externa (`K`), ciclo de checkpoints ante avance de `base_sha`, y atestación explícita del operador para `Use balance = false` si `/inference/go/v1/usage` no expone ese flag por API.

## Auditoría v0.2 (2026-12-21)

Se auditó quod-loop main a253b2b51409559e38ecbbe48dd2ab559f3b87fa (solo docs, sin tests ejecutables) contra quod main 6d00fddd950a1509b33ed0df5cabea0c7a1cb91e:

- [pipeline_api.py 316–321](https://github.com/PabloPC05/quod/blob/6d00fddd950a1509b33ed0df5cabea0c7a1cb91e/scripts/pipeline_api.py#L316-L321): ticket desconocido falla; [469–490](https://github.com/PabloPC05/quod/blob/6d00fddd950a1509b33ed0df5cabea0c7a1cb91e/scripts/pipeline_api.py#L469-L490) solo backlog; [1299–1308](https://github.com/PabloPC05/quod/blob/6d00fddd950a1509b33ed0df5cabea0c7a1cb91e/scripts/pipeline_api.py#L1299-L1308) solo resumen de cobertura.
- [build_coverage.py](https://github.com/PabloPC05/quod/blob/6d00fddd950a1509b33ed0df5cabea0c7a1cb91e/scripts/build_coverage.py#L985-L1048): índice inverso restringido a preceptos con módulo/ticket.
- [integrate_wave2.py](https://github.com/PabloPC05/quod/blob/6d00fddd950a1509b33ed0df5cabea0c7a1cb91e/scripts/integrate_wave2.py#L142-L153) exige coder+oracle (ROLES en línea 64); [207–244](https://github.com/PabloPC05/quod/blob/6d00fddd950a1509b33ed0df5cabea0c7a1cb91e/scripts/integrate_wave2.py#L207-L244) promoción auditado desde contrastado.
- [AGENTS.md](https://github.com/PabloPC05/quod/blob/6d00fddd950a1509b33ed0df5cabea0c7a1cb91e/AGENTS.md): política legacy vigente, no sustituida por el estado operativo FORMALIZED.
- [run_golden_aeat.py](https://github.com/PabloPC05/quod/blob/6d00fddd950a1509b33ed0df5cabea0c7a1cb91e/scripts/run_golden_aeat.py#L1597-L1626): exit 0 puede ser partial; la puerta estricta usa --require-all.
- La DDL v0.1 se ejecutó en memoria y aceptó work_units.state=INVALID. La DDL v0.2 añade CHECK. Comprobada por separado con sqlite3 en memoria: doble ejecución idempotente, rechazo de estado INVALID, lease incompleto, FK huérfana, reserva duplicada; acepta PARTIAL e integrity_check=ok. No prueba migración real, WAL, concurrencia ni transacciones Git/SQLite, que aún no están implementadas.
- [OpenCode Go docs](https://opencode.ai/docs/console/go/): API directa, endpoint de uso, sesiones, límites y opción Use balance. Comprobar cuota/modelos/entitlement, facturación desactivada para excedentes y condiciones reales antes del piloto. No se han consultado claves ni efectuado llamadas de inferencia en esta edición.

## Antecedentes v0.1 (históricos, no estado actual ni decisiones normativas)

El texto siguiente procede de la especificación anterior. Las observaciones de dev-machine/servicio y referencias comunitarias no se han vuelto a verificar en esta revisión; no constituyen resultados del nuevo loop. Las propuestas v0.1 quedan sustituidas por SPEC v0.2 y roadmap actual.
 

Registro histórico de las observaciones documentadas en v0.1.

### 1. Hechos verificados directamente (2026-12-21)

- **`PabloPC05/quod` (`main`):**
  - Últimos commits revisados: `6d00fdd` (PR #119 `build_coverage.py` + `NORMATIVE_COVERAGE_MAP.json`), `afd08e9` (PR #121 fachada `scripts/pipeline_api.py` contrato `1.0`), `e28887f` (PR #120 `pipeline_domain.py` + `backlog_fragments.py`), y PR #112 (`contrastado` vs `auditado`).
  - `contracts/quod-pipeline-1.0.schema.json`: esquema cerrado (`additionalProperties: false`), `verdict` ∈ `{pass, fail, usage, infra, not_ready}` (`0..4`), `blame` ∈ `{coder, oracle, planner, auditor, shared, target, infra, null}`.
  - `scripts/pipeline_api.py`: 8 puertas (`boundaries`, `contracts`, `typecheck`, `repo`, `reports`, `closure`, `cross-check`, `fuzz`) y `cmd_prompt` devuelve `prompt.no_planner_template` para fragmentos estatales (solo `WAVE2_TERRITORIES`).
  - `tests/golden_aeat/schema.json`: esquema cerrado, campos obligatorios `id`, `tax_year`, `source_exercise`, `source`, `inputs`, `expected_boxes`; exige `source_parameters_checked_against_2026_text` si `source_exercise != tax_year`.
  - `tests/golden_aeat/`: 16 casos JSON ejecutables vía `scripts/run_golden_aeat.py` (en la cabecera leída del script figuraban 76 aserciones ejecutadas, 44 sin ejecutar y 27 documentales).
  - `tests/fuzzing/_bridge.py`: en `main` de GitHub sí existe `def missing_artifacts(packages: Iterable[str]) -> list[str]:` (línea 88).
- **Estado observado en `dev-machine` y T3 (2026-12-21):**
  - `dev-machine` (`environment_read`): `cpuCount=8`, `memoryAvailableGb=14.4/21`, `diskFreeGb=16.7` (`disk: elevated`).
  - Tanda `opencode-go/deepseek-v4.1-flash` (`00:55` → `07:48 CET`, `auto/staging` `82908830` → `a17f46e1`): `MERGED` `424 → 570` (+146), 99 integraciones (13 planners, 47 parejas coder+oracle, 39 auditors), +48 módulos Catala (+47 efectivos), 9/9 worktrees en cuarentena tras agotarse la cuota (~`07:55–08:35 CET`), 18 `launch_failed:infra` en `t3_thread_launch` (6 auditors), 47 `:fuzz` escalados por `AttributeError` en `_bridge` (en `auto/staging`), 76 módulos con `auditor_report_present=true` todavía en `coverage_state = "pendiente"`.
  - Al cambiar a `opencode/deepseek-v4.1-flash-free` (`11:30 CET`): 8/8 hilos quedaron bloqueados en `running` (`itemCount=2`) tras `AI_APICallError: Free usage limit reached`.
  - Cobertura Q3 (`docs/NORMATIVE_COVERAGE.json` en `a17f46e1`): 44 normas (40 primarias + 4 snapshots), 7.343 preceptos (6.898 computables); excluyendo `CODIGO_CIVIL` (1.997 preceptos), las 24 normas fiscales/mercantiles/SS suman 3.923 preceptos (3.659 computables), con Catala efectivo `331 → 391` (`9,05 % → 10,69 %`).
  - Hilo activo `Quod · Motor de autoformalización continua V3 (Sonnet medium)` (`t3/continuous-obligation-engine` en `quod-pipeline`): registró un cuello de botella al reescribir/hashear un `obligations.json` de ~14 MB en cada mutación (timeout de 100 s en un piloto simulado de 30 obligaciones antes de añadir cachés en memoria).

### 2. Proyectos y literatura de referencia (citados en el diseño)

- **Formalización fiscal y validación externa:**
  - *Mlang* (DGFiP / Denis Merigoux, Francia) — validación usando contribuyentes sintéticos evaluados en el software oficial francés.
  - *PolicyEngine* vs *NBER TAXSIM* (EE. UU.) — contraste cruzado entre dos implementaciones independientes.
  - *EUROMOD* (JRC, UE) — microsimulación que incluye España; contraste individual, hogares hipotéticos y agregados.
  - *Catala* — programación literata y revisión conjunta jurista/programador; compilación correcta ≠ interpretación jurídica correcta.
- **Benchmarks y flujos de autoformalización (2025–2026, mencionados en esta conversación):**
  - *TaxCalcBench* (Column Tax, jul. 2025), *Law&Order* (arXiv:2610.02792, oct. 2026), *OpenTax* (`filedcom/opentax`), *Synedrion* (ICSE 2026), *Lorenzo et al.* (NLLP 2025, traducción legal a Catala), *Law to Code* (ICML Workshop 2026, PMLR v356), *Bae* (arXiv:2611.24055, nov. 2026), *Vals AI Tax Agent Bench* (dic. 2026).
- **Inspiración de verificabilidad en Lean (`@Badulaque`):**
  - `pengzhang91/lean-ir-tool` (Apache-2.0): traducción controlada verificada por el kernel para comparar formalización contra texto original (candidata conceptual a explorar en v2+ para Catala, no incluida en v1).

### 3. Herramientas comunitarias/oficiales evaluadas (pendientes de verificar en código antes de implementar)

Antes de escribir los wrappers de la Fase 4 o los comandos asistidos, comprobar en la versión exacta instalada:

- **`hulahoop-media/dgt-petete`** (PyPI `v0.2.1`): confirmar flags CLI, estructura de salida, límites de tasa y condiciones de reutilización del Ministerio de Hacienda.
- **`ec-jrc/JRC-EUROMOD-software-source-code`** (`pip install euromod`, EUPL-1.2; reglas XML CC BY 4.0): confirmar compatibilidad en `dev-machine` (`x86_64`), versión de reglas españolas disponible y acceso a *training datasets* abiertos (sin microdatos EU-SILC restringidos).
- **`jatorre/hacienda-cli`**: solo como referencia técnica para `Renta2025.xsd` y errores `ERES` en EDFI; confirmar vigencia para 2026 y requisitos de sesión Cl@ve/navegador visible.
- **Renta WEB Open / Sociedades WEB Open**: confirmar qué ejercicio fiscal publica la sede en el momento de validar, formato `.ses`/BOE admitido y aviso legal de reutilización antes de plantear cualquier automatización.
- **`nevenincs/cadrumo`**: no oficial (beta/pre-alpha); no se integra como oráculo.
- **`opencode` / proveedores de pago autorizados**: verificar antes de la Fase 2 qué suscripción o API autorizada por Pablo tiene cuota activa y si expone `tokens_in`/`tokens_out` exactos.
