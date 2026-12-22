# Arquitectura y componentes v0.3

## Núcleo (TypeScript + Node.js)

| Componente | Responsabilidad |
|---|---|
| store | node:sqlite WAL, migraciones transaccionales, historial, leases con fencing, diario de integración |
| quod_client | Adaptador de fachada versionada y capacidades; valida sobres y SHAs, no importa Python fiscal |
| corpus_sync | Inventario completo, reconciliación evidencias existentes, cambios de fuente/deps, agrupación estable |
| scheduler | READY por prioridad y dependencias, reserva atómica de archivos/scopes, límites de cuota/disco/RAM, espera persistente |
| worker_runner | Un redactor, API OpenCode Go, herramientas acotadas, contexto reutilizado durante reparaciones; cancelación de HTTP y grupos de procesos |
| verifier | Ejecuta puertas fuera del control del modelo, registra resultados reproducibles, clasifica fallos y evita falsos verdes |
| provider_guard | Cuota compartida, reset, breaker persistente, espera y recuperación; sin consumo adicional |
| integrator | Worktree efímero, rebase/revalidación, journal, CAS Git, conciliación con SQLite |
| cli | init, sync-corpus, status, run, pause/resume, escalations, retry, report; validate después |

El número objetivo de workers es 6, limitado por recursos/cuota. Cada lease reserva archivos de módulo, tests y scopes con solapamiento mediante claves canónicas (`file:`, `scope:`, `global:`); cambios en archivos globales solo por integrador serializado. Evitar lanzar trabajo si el target está roto. Timeouts y cancelación no son evidencia de que el proveedor no facturó o el proceso dejó de escribir: reconciliar, cercar y cancelar; no reciclar un worktree con proceso vivo.

### Agrupación estable y layout de worktrees

- **Estabilidad de `unit_id` en `corpus_sync`:** las unidades se anclan por `norm_id`, `tax_year` y sección/artículo inicial al crearse (1–3 artículos coherentes). Las unidades ya creadas conservan su `unit_id` aunque aparezcan inserciones intermedias (p. ej. `art_12_bis`) o derogaciones; las obligaciones nuevas se asignan a unidades nuevas o residuales sin desplazar en cascada las agrupaciones existentes ni invalidar leases no afectados.
- **Layout en disco:** `tools_root` es un checkout inmutable fijado por SHA; `data_root` mantiene el clon base compartido del repo piloto; cada worker opera en un worktree efímero nombrado por generación (`<worktrees_root>/<unit_id>-g<generation>/`) y el integrador en `<worktrees_root>/integrator-<operation_id>/`. Incluir `generation` en la ruta evita colisiones físicas entre un worker tardío y un nuevo intento.

## Contrato de frontera

Auditoría contra quod main 6d00fddd950a1509b33ed0df5cabea0c7a1cb91e:

- scripts/pipeline_api.py líneas 316–321: resolve_ticket falla si no existe un ticket.
- Líneas 469–490: backlog list enumera tickets existentes; 1299–1308: coverage devuelve summary.
- scripts/build_coverage.py 985–1048: inverse_index incluye preceptos con módulo/ticket; no es inventario íntegro.
- scripts/integrate_wave2.py 64, 142–153, 207–244: requiere cierres coder+oracle y estado contrastado antes de auditado. No basta cambiar el cliente.
- AGENTS.md §§2–5: política vigente de roles y cierre jurídico; no saltarla. Acordar nueva ruta técnica explícita en rama aislada antes del runner real.
- scripts/pipeline_api.py 722–745: falta plantilla estatal; no duplicar lógica legal dentro del scheduler.

Requerimientos de una extensión compatible (propuesta 1.1; no implementada):
1. corpus list: todos los preceptos, incluidos no clasificados y sin ticket, identidad estable, hash granular, vigencia, reglas/relaciones conocidas, cobertura y evidencia.
2. prepare-unit: registrar contrato y rutas, scope y obligaciones, con idempotencia; admitir estatal; validar contra corpus/manifest. No inventar dependencias o clasificación jurídica.
3. gate technical + integrate-technical: ruta explícita que verifica materialización, fuente literal, contratos, tipos, fronteras, repositorio, tests/fuzz aplicables y evidencia, sin fingir Oracle. Registro del código técnico y obligaciones sin promocionar estados legacy. Las puertas originales siguen vigentes para operaciones originales; cualquier cambio de política requiere autorización.
4. evidence list/verify: devolver evidencia individual verificable y hashes; no inferir por presencia de informe. Permitir consulta/invalidación por cambio de fuentes y dependencias. Promoción legacy independiente.
5. Contratos y tests de regresión garantizan que los clientes 1.0 siguen comportándose como antes. Si no puede coexistir modo nuevo con check_repo o cierre, abortar piloto hasta resolver, no desactivar checks.

Separar tools_root (checkout inmutable) de data_root (worktree por unidad). El integrador usa el mismo toolchain fijado y tiene permisos sobre un ref piloto exclusivamente. Los casos reservados y sus credenciales quedan fuera de montajes/rutas Git accesibles por workers, incluido historial, logs y resultados de comandos. El redactor lee módulos existentes, fuentes y glosario; solo escribe archivos asignados, no scripts verificadores ni esperado externo. Verificación ejecutada en entorno aislado con límites de recursos, sin secretos ni red innecesaria.

## Carril B

MVP: reutilizar schema y run_golden_aeat.py de quod; índice de procedencia/mapeo, importación asistida y validate. No duplicar formato de caso. El ingreso automático genera borradores, no ground truth. Los conjuntos reservados no se incluyen en el checkout del worker; acceso solo validador. Regresiones dev visibles.

V3.1/post-MVP: búsqueda semántica, métricas avanzadas, CLI de mutantes avanzada, wrappers DGT/PETETE y EUROMOD; comprobar herramientas y condiciones antes de construir. Renta WEB Open/Sociedades WEB Open solo contraste puntual asistido, sin batch ni declaraciones presentadas.

## Prerrequisitos operativos

Reconciliar el código vigente y las escaladas previas mediante importación idempotente de evidencias, no de etiquetas. Verificar _bridge en rama aislada (main ya contiene missing_artifacts, antigua auto/staging tuvo fallos); no tocar staging. Verificar recursos sin limpiar archivos ajenos. El piloto usa rama independiente, credenciales autorizadas y no despliega servicios.
