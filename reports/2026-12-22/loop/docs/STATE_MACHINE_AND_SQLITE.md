# Máquina de estados y SQLite v0.3

## 1. Estados y significado

| Estado | Significado |
|---|---|
| DISCOVERED / BLOCKED / READY | Población del corpus, dependencias, lista de trabajo |
| PREPARING / GENERATING / CHECKING / INTEGRATING | Ejecución con lease |
| FORMALIZED | Todas las obligaciones de la unidad tienen código integrado con evidencia técnica completa vigente; no equivale a contrastado/auditado/validado_aeat |
| PARTIAL | Integración parcial técnicamente comprobada; las obligaciones no cubiertas pasan a `split_out` en `unit_obligations` y se asignan a una unidad residual idempotente (o se escalan), sin contarlas como completas ni duplicar asignación activa |
| WAITING_PROVIDER / WAITING_RETRY | Espera con checkpoint, not_before, estado reanudable, sin intento código consumido por infra |
| ESCALATED_CODE / ESCALATED_INFRA / ESCALATED_LEGAL / ESCALATED_DEPENDENCY | Tope de reparación, infra, ambigüedad bloqueante o dependencia irresuelta |
| STALE_SOURCE / REGRESSION_FAIL | Reapertura por cambio fuente/dependencia o fallo reproducible |
| RETIRED | Derogación/salida de perímetro conservando historial |

La validación externa no es estado de unidad: las aserciones se atribuyen individualmente. Varios casos en una unidad no promocionan todas sus obligaciones. Las etiquetas legacy se leen de quod con su evidencia, nunca se derivan de FORMALIZED. Registrar cobertura parcial, indeterminada, no computable y sin evidencia explícitamente.

```text
DISCOVERED -> BLOCKED | READY | RETIRED
BLOCKED -> READY | ESCALATED_DEPENDENCY | RETIRED
READY -> PREPARING
PREPARING -> GENERATING | ESCALATED_LEGAL | WAITING_PROVIDER | WAITING_RETRY
GENERATING -> CHECKING | ESCALATED_LEGAL | WAITING_PROVIDER | WAITING_RETRY
CHECKING -> GENERATING | INTEGRATING | ESCALATED_CODE | WAITING_RETRY | ESCALATED_LEGAL
INTEGRATING -> FORMALIZED | PARTIAL | WAITING_RETRY | ESCALATED_INFRA | STALE_SOURCE
FORMALIZED / PARTIAL -> STALE_SOURCE | REGRESSION_FAIL | RETIRED
REGRESSION_FAIL -> READY
STALE_SOURCE -> BLOCKED | READY | RETIRED
WAITING_PROVIDER / WAITING_RETRY -> estado reanudable | ESCALATED_INFRA
ESCALATED_* -> READY / BLOCKED solo tras resolución explícita y evento
```

Desde cualquier estado no retirado un cambio de fuente/deps puede invalidar trabajo, incrementar generación del lease y volver a STALE_SOURCE; no ignorar en curso. En unidades `PARTIAL`, la reapertura por `STALE_SOURCE` o `REGRESSION_FAIL` afecta solo a las obligaciones con `disposition='formalized'` de esa unidad; las obligaciones `split_out` pertenecen exclusivamente a su unidad residual activa. El proceso de integración usa diario antes de reencolar; ningún stale avanza ref por sí solo. Dependencias duras satisfechas solo con evidencia técnica actual de la interfaz consumida. Ciclos hard_exec se agrupan o escalan; legal_ref no bloquea.

## 2. DDL inicial (borrador ejecutable en memoria; no implementación)

Configuración por conexión: foreign_keys=ON, busy_timeout=5000, WAL en archivo. Usar migraciones versionadas (user_version), backup consistente vía API SQLite, validación de integridad, rollback probado y ensayo idempotente. Timestamps UTC normalizados; clock monotónico para timeout local. La DB se mantiene fuera de Git.

```sql
PRAGMA foreign_keys=ON;
PRAGMA busy_timeout=5000;
CREATE TABLE IF NOT EXISTS obligations (
  obligation_id TEXT PRIMARY KEY,
  norm_id TEXT NOT NULL, precept_id TEXT NOT NULL, tax_year INTEGER NOT NULL,
  jurisdiction TEXT NOT NULL, source_path TEXT NOT NULL, source_sha256 TEXT NOT NULL,
  computability TEXT NOT NULL CHECK(computability IN ('computable','no_computable','indeterminada')),
  active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)),
  technical_status TEXT NOT NULL DEFAULT 'pending' CHECK(technical_status IN ('pending','partial','formalized','stale')),
  updated_at TEXT NOT NULL,
  UNIQUE(norm_id,precept_id,tax_year)
);
CREATE TABLE IF NOT EXISTS work_units (
  unit_id TEXT PRIMARY KEY, fragment TEXT NOT NULL, ticket_id TEXT,
  state TEXT NOT NULL CHECK(state IN ('DISCOVERED','BLOCKED','READY','PREPARING','GENERATING','CHECKING','INTEGRATING','FORMALIZED','PARTIAL','WAITING_PROVIDER','WAITING_RETRY','ESCALATED_CODE','ESCALATED_INFRA','ESCALATED_LEGAL','ESCALATED_DEPENDENCY','STALE_SOURCE','REGRESSION_FAIL','RETIRED')),
  resume_state TEXT CHECK(resume_state IN ('READY','PREPARING','GENERATING','CHECKING','INTEGRATING')),
  spec_hash TEXT, source_snapshot_hash TEXT, base_sha TEXT, head_sha TEXT,
  target_ref TEXT NOT NULL, priority INTEGER NOT NULL DEFAULT 20,
  attempts_code INTEGER NOT NULL DEFAULT 0 CHECK(attempts_code>=0),
  attempts_infra INTEGER NOT NULL DEFAULT 0 CHECK(attempts_infra>=0),
  not_before TEXT, lease_owner TEXT, lease_expires_at TEXT,
  generation INTEGER NOT NULL DEFAULT 0 CHECK(generation>=0),
  updated_at TEXT NOT NULL,
  CHECK((lease_owner IS NULL)=(lease_expires_at IS NULL)),
  CHECK((state IN ('PREPARING','GENERATING','CHECKING','INTEGRATING'))=(lease_owner IS NOT NULL)),
  CHECK((state IN ('WAITING_PROVIDER','WAITING_RETRY'))=(resume_state IS NOT NULL))
);
CREATE TABLE IF NOT EXISTS unit_obligations (
  unit_id TEXT NOT NULL REFERENCES work_units(unit_id), obligation_id TEXT NOT NULL REFERENCES obligations(obligation_id),
  disposition TEXT NOT NULL DEFAULT 'assigned' CHECK(disposition IN ('assigned','formalized','split_out')),
  PRIMARY KEY(unit_id,obligation_id)
);
CREATE TABLE IF NOT EXISTS unit_deps (
  unit_id TEXT NOT NULL REFERENCES work_units(unit_id), depends_on_id TEXT NOT NULL REFERENCES work_units(unit_id),
  kind TEXT NOT NULL CHECK(kind IN ('hard_exec','legal_ref')),
  PRIMARY KEY(unit_id,depends_on_id,kind),
  CHECK(unit_id != depends_on_id)
);
CREATE TABLE IF NOT EXISTS reservations (
  resource_key TEXT PRIMARY KEY CHECK(
    resource_key LIKE 'file:%' OR resource_key LIKE 'scope:%' OR resource_key LIKE 'global:%'
  ),
  unit_id TEXT NOT NULL REFERENCES work_units(unit_id),
  generation INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS escalations (
  escalation_id TEXT PRIMARY KEY,
  unit_id TEXT NOT NULL REFERENCES work_units(unit_id),
  obligation_id TEXT REFERENCES obligations(obligation_id),
  kind TEXT NOT NULL CHECK(kind IN ('legal','code','infra','dependency')),
  status TEXT NOT NULL DEFAULT 'open' CHECK(status IN ('open','resolved','dismissed')),
  question_or_reason TEXT NOT NULL,
  evidence_ref TEXT,
  resolution_note TEXT,
  created_at TEXT NOT NULL,
  resolved_at TEXT,
  CHECK((status='open')=(resolved_at IS NULL))
);
CREATE TABLE IF NOT EXISTS attempts (
  attempt_id TEXT PRIMARY KEY, unit_id TEXT NOT NULL REFERENCES work_units(unit_id),
  generation INTEGER NOT NULL, provider TEXT NOT NULL, model TEXT NOT NULL, base_sha TEXT,
  started_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS attempt_results (
  attempt_id TEXT PRIMARY KEY REFERENCES attempts(attempt_id),
  outcome TEXT NOT NULL CHECK(outcome IN ('ok','code','normative','quota','infra','usage','target_broken','cancelled')),
  artifact_sha256 TEXT, tokens_in INTEGER, tokens_out INTEGER, duration_ms INTEGER, finished_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS provider_health (
  quota_pool TEXT PRIMARY KEY, breaker_state TEXT NOT NULL CHECK(breaker_state IN ('CLOSED','OPEN','HALF_OPEN')),
  generation INTEGER NOT NULL DEFAULT 0, open_until TEXT, probe_owner TEXT, probe_expires_at TEXT,
  reason TEXT, updated_at TEXT NOT NULL,
  CHECK((probe_owner IS NULL)=(probe_expires_at IS NULL))
);
CREATE TABLE IF NOT EXISTS integration_journal (
  operation_id TEXT PRIMARY KEY, unit_id TEXT NOT NULL REFERENCES work_units(unit_id), generation INTEGER NOT NULL,
  target_ref TEXT NOT NULL, expected_old_sha TEXT NOT NULL, candidate_sha TEXT NOT NULL,
  source_snapshot_hash TEXT NOT NULL, evidence_manifest_hash TEXT NOT NULL,
  phase TEXT NOT NULL CHECK(phase IN ('PREPARED','REF_APPLIED','FINALIZED','ABORTED')),
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS technical_evidence (
  evidence_id TEXT PRIMARY KEY, obligation_id TEXT NOT NULL REFERENCES obligations(obligation_id),
  unit_id TEXT NOT NULL REFERENCES work_units(unit_id),
  source_sha256 TEXT NOT NULL, spec_hash TEXT NOT NULL, code_sha256 TEXT NOT NULL,
  dependency_hash TEXT NOT NULL,
  integrated_sha TEXT NOT NULL, tools_sha TEXT NOT NULL, toolchain_hash TEXT NOT NULL,
  artifact_sha256 TEXT NOT NULL, scope_ref TEXT NOT NULL,
  completeness TEXT NOT NULL CHECK(completeness IN ('partial','complete')),
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS obligation_current_evidence (
  obligation_id TEXT PRIMARY KEY REFERENCES obligations(obligation_id),
  evidence_id TEXT NOT NULL REFERENCES technical_evidence(evidence_id),
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS validation_cases (
  case_version TEXT PRIMARY KEY, case_id TEXT NOT NULL, file_sha256 TEXT NOT NULL,
  source_kind TEXT NOT NULL, source_exercise INTEGER NOT NULL, tax_year INTEGER NOT NULL,
  citation TEXT NOT NULL, file_path TEXT NOT NULL,
  split TEXT NOT NULL CHECK(split IN ('dev','heldout')),
  review_status TEXT NOT NULL CHECK(review_status IN ('raw','reviewed','frozen','retired'))
);
CREATE TABLE IF NOT EXISTS case_assertion_obligations (
  case_version TEXT NOT NULL REFERENCES validation_cases(case_version), assertion_key TEXT NOT NULL,
  obligation_id TEXT NOT NULL REFERENCES obligations(obligation_id),
  scope_note TEXT NOT NULL, PRIMARY KEY(case_version,assertion_key,obligation_id)
);
CREATE TABLE IF NOT EXISTS validation_runs (
  run_id TEXT PRIMARY KEY, case_version TEXT NOT NULL REFERENCES validation_cases(case_version),
  split_at_run TEXT NOT NULL CHECK(split_at_run IN ('dev','heldout')),
  quod_sha TEXT NOT NULL, case_sha256 TEXT NOT NULL, backend_hash TEXT NOT NULL,
  verdict TEXT NOT NULL CHECK(verdict IN ('pass','fail','partial','stale_target','macro_drift','error')),
  ran_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS validation_assertions (
  run_id TEXT NOT NULL REFERENCES validation_runs(run_id), assertion_key TEXT NOT NULL,
  verdict TEXT NOT NULL CHECK(verdict IN ('pass','fail','skipped','documented','stale','error')),
  evidence_sha256 TEXT NOT NULL, PRIMARY KEY(run_id,assertion_key)
);
CREATE TABLE IF NOT EXISTS events (
  seq INTEGER PRIMARY KEY AUTOINCREMENT, unit_id TEXT REFERENCES work_units(unit_id),
  kind TEXT NOT NULL, payload_json TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_sched ON work_units(state,priority,not_before,updated_at,unit_id);
CREATE INDEX IF NOT EXISTS idx_unit_obligation ON unit_obligations(obligation_id);
CREATE UNIQUE INDEX IF NOT EXISTS idx_obligation_active_unit ON unit_obligations(obligation_id) WHERE disposition='assigned';
CREATE UNIQUE INDEX IF NOT EXISTS idx_journal_active_ref ON integration_journal(target_ref) WHERE phase IN ('PREPARED','REF_APPLIED');
CREATE INDEX IF NOT EXISTS idx_escalations_open ON escalations(kind,created_at) WHERE status='open';
CREATE INDEX IF NOT EXISTS idx_evidence ON technical_evidence(obligation_id,integrated_sha);
CREATE INDEX IF NOT EXISTS idx_run_case ON validation_runs(case_version,quod_sha);
```

La DDL no garantiza por sí sola el autómata; todas las operaciones pasan por store y validan transiciones, historial y pertenencia. Intentos/resultados/evidencias/eventos append-only (enforcement por store/trigger y tests); la invalidación de evidencia vigente elimina el puntero en `obligation_current_evidence` sin borrar filas históricas de `technical_evidence`. Las claves de `reservations.resource_key` usan formato canónico normalizado antes de insertar (`file:<ruta_posix_relativa>`, `scope:<modulo>.<scope>`, `global:<recurso>`, sin `..`, sin `/` inicial ni symlinks). Cambios de split son eventos trazables y solo heldout→dev para una versión revelada (`validation_runs.split_at_run` conserva el split vigente en cada ejecución histórica); antes de reponer, crear versión/caso independiente. Estado legacy no se escribe desde SQLite.

## 3. Concurrencia y crash

Claim con BEGIN IMMEDIATE: verificar estado, deps, cuota, generación y reservas; asignar propietario y TTL, incrementar generación y reservar todas las rutas/scopes en la misma transacción; si colisión, rollback. Renovar y cerrar mediante CAS de unit_id+owner+generation y lease vigente; cero filas significa trabajo caduco. Heartbeat separado. Validar token en cada mutación, en verificador y antes de integrar. Solo el controlador cambia refs; worker aislado no tiene permiso. No reutilizar workspace tras expirar: cancelar proceso/grupo, esperar o aislar, limpiar únicamente directorios propios verificados; nunca aceptar late result. Reservas se recuperan transaccionalmente solo para generación vencida. Clear probe por TTL y generación, no por PID (puede reutilizarse). Un error tardío no extiende breaker abierto; una respuesta tardía no lo cierra.

## 4. Integración Git/SQLite

No existe transacción ACID entre Git y SQLite. Serializar cambios del ref piloto bajo lock; comprobar token/base/deps/fuentes actuales, rebase y reejecutar gates contra candidato exacto, guardar manifiesto inmutable. Persistir PREPARED con operation_id idempotente y old/new SHA. Bajo el mismo lock y protocolo de fencing, revalidar lease/generación y avanzar ref con git update-ref <ref> <candidate> <expected-old>; nunca force. Invalidación y recuperación coordinadas con ese lock. Registrar REF_APPLIED y en transacción SQLite insertar evidencias por obligación, liberar reservas y marcar FORMALIZED solo si todas completas (PARTIAL en otro caso), FINALIZED; las obligaciones parciales siguen pendientes y se crean unidades residuales idempotentes o se escalan cuando no hay alcance ejecutable. Si el target cambió, no promover: reconciliar/rebase. Crash después de CAS antes de DB: verificar ref/ancestros, evidencia y hashes y finalizar una sola vez; si old SHA intacto, reintentar CAS solo tras revalidar; si estado no demostrable, escalar sin inventar cobertura. Ninguna integración posterior se ejecuta hasta conciliar el diario pendiente. Tests de crash antes/después de cada frontera, leases expirados, cambios concurrentes de fuente y ref, doble despacho y reintentos idempotentes.
