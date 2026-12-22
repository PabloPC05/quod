# Especificación maestra v0.3 — quod-loop

## 1. Objetivo y límites

Formalizar progresivamente legislación tributaria española computable (perímetro inicial estatal, Galicia y Madrid), sin esperar a disponer de casos externos. Dos carriles desacoplados: A produce código Catala técnicamente verificable; B contrasta resultados contra evidencias externas. No se afirma que el primero pruebe la interpretación jurídica.

La ejecución agrupa normalmente 1–3 artículos o una unidad coherente de scope/excepciones mediante agrupación determinista anclada (inserciones como `art_12_bis` o derogaciones no desplazan unidades ya creadas); el registro y las evidencias son individuales por precepto/regla. Un bloque mayor requiere justificar el alcance y reservar archivos compartidos. El texto legal literal, las excepciones Catala y los tipos/glosario canónicos se conservan.

### Perfil piloto Luna

El piloto autorizado usa Node.js con `node:sqlite` y una sesión efímera de `codex app-server` con `gpt-6-luna` por unidad. El perfil Bun y OpenCode Go de la sección de infraestructura sigue como objetivo separado y requiere autorización específica. Luna usa la sesión de ChatGPT, sin fallback ni cambios de facturación.

En el piloto, K = 2 para errores locales de tipado reproducidos con el mismo candidato y el mismo diagnóstico. El segundo turno pertenece al mismo hilo. Las pruebas reservadas, los fallos no reproducibles y las dudas normativas quedan fuera de la reparación automática. El bloqueo exclusivo por rama cubre el lote. La tabla `attempts` registra la actividad desde la preparación y el lease de integración protege la actualización de la referencia.

## 2. Contrato y corpus

quod conserva fuentes, Catala, tests e informes. El loop no importa su Python. Usa subprocess de pipeline_api.py con tools_root y data_root separados, sobre JSON versionado, validación de esquema, SHA de datos y de herramientas. Fijar toolchain y contrato; no despachar si las capacidades requeridas faltan.

La fachada 1.0 **no basta**: corpus íntegro (incluidos preceptos no enlazados), alta de unidades/contratos nuevos y una ruta explícita de integración técnica sin Oracle requieren extensión compatible (propuesta 1.1; ver contratos). Mantener intacta la ruta histórica coder+oracle+auditor y sus definiciones. No crear cierres ficticios. El modo nuevo no promociona a esos estados antiguos. El piloto queda bloqueado hasta demostrar compatibilidad con los checks del repo.

Sincronizar inventario por norm_id, identidad de precepto, ejercicio y hash; conservar historial y detectar adiciones, modificaciones, derogaciones, cambios de clasificación y dependencias. Clasificaciones indeterminadas no se ocultan del denominador. Separar relaciones legales (pueden tener SCC) de dependencias de ejecución; detectar ciclos de ejecución y agrupar o escalar, sin esperar indefinidamente. El corpus nunca se infiere solo del backlog existente. Conciliar Git y SQLite por evidencia, no por informes autodeclarados.

## 3. Núcleo de formalización

```text
reconciliar_git_y_sqlite()
sincronizar_corpus_completo()
mientras servicio_activo:
    reconciliar_leases_y_cuotas()
    reservar_unidad_ready_con_archivos_y_dependencias()
    si no hay unidad: esperar próximo evento o cuota, no finalizar si hay pendientes
    congelar contrato y hash de fuentes
    si falta criterio legal indispensable: escalar y continuar
    hasta K intentos de código:
        redactor genera/repara Catala en el mismo contexto
        ejecutor independiente del modelo corre puertas técnicas
        si pasan: integrar de forma recuperable; marcar FORMALIZED o PARTIAL según evidencia; salir
        si fallo determinista reproducible: feedback acotado y repetir
        si quota o infra: guardar checkpoint y pausar/reintentar con límites
        si duda material sin resolver: escalar y continuar
    si agotó K: ESCALATED_CODE; continuar otras unidades
```

Un único redactor (incluida preparación cuando no exista contrato), herramientas restringidas, worktree por generación (`<unit_id>-g<generation>`) y contexto aislados. Separar el presupuesto del bucle interno de herramientas (`max_tool_turns`, `max_tokens_per_attempt`) del bucle externo de reparación (`K` intentos tras fallos deterministas del verificador). Ante pausa por cuota/infra, guardar checkpoint (diff sobre `base_sha` + resumen sin secretos); al reanudar, rebasar si `base_sha` avanzó sin conflicto o descartar el checkpoint sin consumir intentos de código. Congelar contratos antes de codificar; dudas materiales se registran en `escalations` con precepto y pregunta concreta. Cada bloque pasa comprobación de texto legal, ámbito, tipos, contratos, fronteras aplicables, tests selectivos y repo/fuzz aplicables; los checks existentes obligatorios no se omiten. Congelar invariantes, pruebas externas y guardas fuera de escritura del redactor; los tests propios son pruebas técnicas, no oráculo jurídico. Informe del redactor es informativo: el runner genera evidencia ejecutada.

Revisión IA eventual en carril separado, una pasada acotada; hallazgos son avisos con cita, no un gate ni una orden de reparación automática. Solo un caso fiable fallido, puerta reproducible o decisión humana autorizada puede reabrir código. No significa que una discrepancia oficial indique necesariamente un fallo del código: verificar primero ejercicio, entradas y fuente. Las ambigüedades jurídicas no se resuelven por consenso IA.

## 4. Validación externa

Banco dev visible y heldout físicamente aislado. Fuentes: manuales AEAT, simulaciones oficiales puntuales, casos anonimizados autorizados, doctrina revisada (no necesariamente numérica). Los casos sintéticos son válidos si la salida esperada tiene procedencia independiente. EUROMOD es contraste macro, no certificación por casilla. No automatizar simuladores masivamente sin autorización y comprobación técnica/legal.

Cada caso versionado, revisado, con ejercicio, origen, hash, entradas y casillas, mapeo de cada aserción a obligaciones y sus límites. Un pass parcial o stale_target no promueve nada por sí solo. Un caso reservado utilizado para reparar pasa obligatoriamente a dev, antes de revelar el diagnóstico; se incorpora un caso nuevo independiente al heldout. Nunca mostrar restantes casos. La validación no bloquea la selección del resto de corpus. Mantener el requisito histórico de validado_aeat (incluidos roles y puertas legacy salvo aprobación expresa de una nueva política); las evidencias del modo técnico no lo sustituyen. Reportar contraste externo por obligación separadamente.

## 5. Infra y cuotas

Usar TypeScript/Bun y bun:sqlite WAL, escritura transaccional, leases con fencing y reservas de rutas, merge lock y diario Git/SQLite. Git es verdad del código; SQLite de ejecución y referencias de evidencia. Integrar solo en rama explícita aislada, con comparación CAS del ref, revalidación contra base y recuperación tras crash (ver estados).

OpenCode Go por API, no CLI ni T3. Modelo configurable autorizado; presupuesto por suscripción y topes de tiempo/tokens/reintentos. Identificar cliente y sesión estable según docs. Consultar /inference/go/v1/usage (5h, semanal, mensual) para determinar reset; diferenciar cuota agotada, 429 transitorio, autenticación/entitlement, timeout y error de código. No usar saldo adicional (Use balance **desactivado y verificado** antes de piloto; si el endpoint `/usage` no expone el estado del flag, exigir atestación explícita del operador antes de arrancar), fallback de pago por uso ni tiers para eludir cuota. Si no se acredita configuración de facturación, no lanzar. Breaker por cuenta/cuota compartida además de modelo/proveedor; pausa solo ámbito afectado, una sonda half-open y generación para evitar cierres rezagados. No contabilizar infra como código. Tope separado para infra; esperar reset sin consumir intentos. No prometer seis concurrentes si cuota/recursos no lo permiten.

## 6. Evidencias y cobertura

FORMALIZED es estado técnico del loop, no etiqueta histórica equivalente a contrastado/auditado. Evidencia por obligación: versión y hash de fuente, alcance del código/scope, hash del código Catala (`code_sha256`), artefactos de cada puerta, base y commit integrados, versión del runner, dependencias, fecha. Un módulo existente o cierre presente no implica evidencia válida. Unidades multiobligación no propagan validación sin atribución individual. Commits posteriores sin cambio de fuente, alcance, código (`code_sha256`), dependencias o verificador pueden conservar evidencia del SHA original si una comprobación de equivalencia de hashes lo acredita; no reutilizar por mera ancestralidad. Cambios de fuente/dependencias invalidan la evidencia vigente de afectados (retirando el puntero actual, conservando historia) incluso si están en curso y cancelan/cercan leases. Si una obligación se formalizó parcialmente, contarla como parcial o pendiente, no completa; pasar las obligaciones no cubiertas a `split_out` y generar unidad residual idempotente (una sola asignación activa por obligación) o escalar si no existe contrato ejecutable. Una unidad solo es FORMALIZED cuando todas sus obligaciones tienen evidencia técnica completa. Cobertura técnica, contraste externo, auditado y validado_aeat se publican por separado con denominadores y excluidos explícitos; ámbito fiscal separado del global (Código Civil).

## 7. Alcance

Fase 1: extensión compatible de quod y núcleo simulado, sin alterar producción. Fase 2: runner API real y piloto comparable (5–10 obligaciones reales en unidades coherentes); Fase 3: ingesta asistida, banco de casos y métricas mínimas. El carril B puede recopilar casos en paralelo desde el inicio. Fuera del núcleo: dual_blind, automatización masiva AEAT, wrappers DGT/EUROMOD, biblioteca semántica y métricas avanzadas. Mantener archivos históricos de escaladas; reconstruir cola en modo lectura con migración idempotente y rollback, no arrastrar estados sin evidencias.

