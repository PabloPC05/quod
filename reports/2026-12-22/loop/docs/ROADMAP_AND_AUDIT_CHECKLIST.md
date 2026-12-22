# Roadmap y aceptación v0.3

**Estado actual: documentación.** La auditoría y revisión v0.3 no autorizan implementación, lanzamiento de modelos ni despliegue. Los cambios en quod y producción son autorizaciones separadas. No se declaran tests de implementación superados.

## Decisiones de diseño de la revisión

| ID | Diseño adoptado para especificar |
|---|---|
| DEC-01 | TypeScript + Bun + bun:sqlite WAL |
| DEC-02 | API directa OpenCode Go; un runner especializado, no T3 |
| DEC-03 | Un redactor; parada por checks deterministas acotados, sin Oracle ni auditor obligatorio; FORMALIZED nuevo estado operativo |
| DEC-04 | Suscripciones autorizadas; sin pago por uso adicional, sin fallback no autorizado; objetivo 6 workers ajustable |
| DEC-05 | Extensión compatible de fachada de quod: corpus íntegro, preparación estatal y ruta técnica sin Oracle |
| DEC-06 | Heldout separado físicamente, todo caso revelado pasa a dev |
| DEC-07 | Reconstrucción desde corpus y evidencia actual; escaladas antiguas archivadas, sync idempotente/rollback |
| DEC-08 | EUROMOD, PETETE y métricas/biblioteca avanzadas después del núcleo |

Estas decisiones son la especificación revisada, no permiso para comprar/activar un plan ni para asumir un modelo concreto, modificar la política jurídica legacy o producción. La elección exacta de modelos, presupuesto, política de promoción futura y rama piloto se confirman antes de su fase.

## Fases y puertas

| Fase | Entregable | Demostración |
|---|---|---|
| 0 (actual) | Esta revisión | Especificación coherente, sin código |
| 1a | PR separado en quod, rama aislada: contrato compatible | Corpus completo incluyendo preceptos sin ticket; altas idempotentes estatal/territorial; ruta técnica sin falsear Oracle; preserva tests legacy y gates |
| 1b | Núcleo loop simulado | SQLite, leases, integración, reconciliación, report, carga 7k/30; pruebas de concurrencia/crash y rollback |
| 2 | Runner real y piloto | 5–10 obligaciones reales, Catala, API autorizada; comparativa contra baseline; sin saldo adicional; si cuota bloquea, no aprobar |
| 3 | Carril B mínimo | Banco progresivo con fuente, split, verificación por aserción; regresión inyectada y cero promociones parciales. Recopilación manual puede iniciar paralelamente |
| 4 | Incrementos opcionales | DGT/EUROMOD si útiles, benchmark avanzado, métricas y biblioteca semántica |
| 5 | Decisión de sustitución | Informe y aprobación expresa antes de modificar producción; plan de rollback y transición sin dos schedulers compitiendo |

## Checklist técnico exigible

- [ ] Fix de corpus: alta de precepto sin ticket, invariante de completitud, cambios/adiciones/derogación y clasificación desconocida; no contar esqueletos.
- [ ] Contrato real verificado contra SHA de quod; tests legacy sin regresiones; no cierres de Oracle ficticios ni promoción auditado/contrastado desde FORMALIZED.
- [ ] Una unidad 1–3 artículos o scope/excepciones coherentes con `unit_id` estable ante inserciones (`art_12_bis`) o derogaciones; reservas canónicas (`file:`/`scope:`/`global:`), dependencias duras sin auto-dependencia y sin deadlocks por citas legales; sin solapamiento activo tras `PARTIAL` (`unit_obligations.disposition`).
- [ ] Migraciones/rollback idempotentes; invariantes DDL (`escalations`, `code_sha256`, `obligation_current_evidence`, `idx_journal_active_ref`, `idx_obligation_active_unit`, CHECKs de lease/`resume_state`); 6 competidores sin doble lease; revocación por cambio normativo; late worker no puede integrar; crash antes/después de CAS y antes de commit DB.
- [ ] Benchmark medido 7k obligaciones/30 piloto, p50/p95/p99, comparación JSON equivalente cuando posible, sin JSON gigante en hot path.
- [ ] Pruebas reproducibles de error Catala, reintento máximo, tope de bucle interno (`max_tool_turns`), rebase/descarte de checkpoint tras avance de `base_sha`, target roto, source stale y duda material registrada en `escalations`. Aviso de otro LLM no dispara reparación; código correcto no espera modelo auditor.
- [ ] Cuota: simulación 8 respuestas concurrentes, reset real de cuota compartida, 429 transitorio, HTTP 401/403, timeout, half-open único y late response; cancelación y ausencia de sobreconsumo.
- [ ] Aislamiento: path traversal/symlink, no acceso a Git refs ni heldout, no modificación gates; dry-run sin writes ni solicitudes de modelo.
- [ ] Casos: partial exit 0 y stale no promocionan; atribución por obligación y test caso multiartículo; heldout revelado → dev obligatorio, resto oculto.
- [ ] Piloto real con evidencia SHA, éxito, tiempo, cuota/coste y baseline comparable; bloqueos explícitos; decisión posterior de despliegue.
