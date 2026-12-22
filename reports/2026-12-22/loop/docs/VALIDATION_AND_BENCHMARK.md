# Validación independiente y piloto v0.3

## 1. Fuentes y semántica

FORMALIZED = código efectivo con comprobación técnica, no prueba de interpretación jurídica. Los tests del redactor, fuzzing y compilador detectan inconsistencias, no constituyen una fuente externa. Los avisos de IA son asesoramiento, sin ciclo automático. Una interpretación legal ambigua requiere criterio documentado o resolución humana.

| Fuente | Uso | Límite |
|---|---|---|
| Manuales prácticos AEAT / ejemplos oficiales | Referencias numéricas y casillas | Verificar ejercicio/régimen y parámetros |
| Renta WEB Open / Sociedades WEB Open | Contraste puntual asistido de entradas sintéticas | No asumir API pública ni automatización masiva; no presentar declaraciones |
| Casos reales anonimizados con autorización | Backtesting individual | Control de privacidad y posibles errores del asesor |
| Consultas DGT revisadas | Límites interpretativos, candidatos a casos | No inventar cifras, distinguir doctrina de resultado numérico |
| EUROMOD | Orden de magnitud y agregados, si versión compatible | No certificar al céntimo ni artículos; post-MVP |

Entradas sintéticas pueden generarse determinísticamente; esperados deben proceder de referencia independiente, con extracción revisada. Un LLM puede preparar borrador raw, nunca declarar frozen sin revisión de procedencia y cifras. Mantener originales o cita recuperable, ejercicio fiscal, hash, versión, entradas, casillas, tolerancias justificadas y reviewer. El esquema fiscal cerrado de quod sigue siendo canónico; metadata de split y cobertura vive en índice separado. Si source_exercise != tax_year, documentar vigencia y reconfirmar parámetros.

## 2. Evidencia por obligación

Cada aserción debe mapearse a regla/scope concreto, hash de fuente, precondiciones y ámbito observado. Una cuota final no prueba todos sus componentes. Marcar casos sin ejecución, casillas documentales, omitidas, obsoletas o parciales de forma explícita. El runner actual run_golden_aeat.py da exit 0 con partial: usar --require-all para casos completos y verificar el sobre y resultados por aserción. No declarar éxito por agregado ni por mera existencia de fichero.

Registrar contraste externo por obligación y alcance; si una obligación solo tiene casos de una rama, reportar parcial. Promoción a validado_aeat se rige por la política vigente de quod (incluye texto literal, checks, backends, fronteras/fuzz, cierres de roles y al menos dos referencias AEAT especificadas en AGENTS.md). No convertir los dos casos de una unidad en dos casos por cada obligación; el modo técnico no satisface automáticamente los roles legacy. Modificar esa política solo mediante decisión explícita separada, no en esta especificación.

## 3. Separación de casos

- dev: casos congelados y públicos para reparar, tests de regresión fijos.
- heldout: repositorio/carpeta separada bajo permisos del validador; no en árbol, historial, logs o herramientas del worker.
- Validación usa un checkout del mismo commit y backend reconstruido; guardar SHA y versiones de caso/runner, no tomar caché obsoleta como evidencia.
- Ante discrepancia, verificar fuente/ejercicio/entradas, reproducir determinísticamente e identificar obligaciones afectadas. Registrar fallo y evidencia. Si se usa un caso reservado para reparar, trasladarlo a dev antes de cualquier feedback (incluido expected/actual); conservar prueba de historial (`validation_runs.split_at_run` preserva el split de ejecuciones previas) y reponer otro caso independiente. No revelar los restantes.
- Si la discrepancia no es determinable (interpretación o fuente en conflicto), escalar para investigación sin ciclo de discusiones IA. El resultado de un simulador puede tener errores; no ajustar a ciegas una regla.
- Retirar/inutilizar evidencia vigente al cambiar hash de fuente, contrato, módulo/deps o backend pertinente; revalidar. Historial conserva resultados previos.

## 4. Piloto real y comparativa

Tras pasar simulación y obtener autorización de proveedor, 5–10 obligaciones reales en bloques de 1–3 artículos coherentes (no contar una simulación de 429 como una obligación formalizada). Selección fijada antes de correr: parte con casos externos congelados, parte sin ellos, una duda jurídica conocida y dependencias representativas. Comparar ambos flujos desde mismo corpus, SHA, hardware, límites de tiempo/cuota, criterios y conjunto de casos. Si baseline no reproducible, registrar limitación; no inventar números. Usar agente real OpenCode Go (DeepSeek si autorizado y disponible); Catala real, todos los checks aplicables, rama aislada. Separar tests de fallos infra simulados de resultados del piloto real. No consumir saldo adicional; con cuota ausente/insuficiente reportar bloqueo, no aprobar despliegue.

Métricas: obligaciones completas y parciales con evidencia, casos completos/aserciones exactas, omitidas y stale, tiempo útil y total, éxito, intentos, escaladas, cuota/tokens/presupuesto si medibles, disco y latencias de DB. No convertir tokens a coste marginal ficticio de suscripción; informar consumo reportado y coste adicional (debe ser cero). Población, denominador y ámbito separados fiscal/mercantil/SS vs global. No interpretar muestra pequeña como certificación fiscal.

Simulación de carga antes de piloto: ~7.000 obligaciones y 30 unidades piloto equivalentes; p50/p95/p99 de claim, heartbeat y finish, throughput, RAM, disco; repetir con concurrencia 1 y 6 y mismo trabajo para comparativa JSON legacy si existe artefacto representativo. Medir sin afirmar magnitudes previas. Reportar configuración y resultados; rechazar regresiones y reescritura JSON en hot path.

Criterios mínimos:
- Todas las obligaciones piloto trazables individualmente, cero promoción legal sin evidencia correspondiente, cero falsas promociones por partial/stale.
- Pruebas deterministas ejecutadas, sin rebajar guardas; hallazgos legales sin caso no disparan bucles IA.
- Recuperación, quota/cancelación y aislamiento sin cambios en main/auto/staging ni servicios.
- Métricas comparables y evidencia referenciada por SHA; ningún bloqueo de seguridad o cuota sin resolver.
- Mutantes, métricas avanzadas y wrappers podrán añadirse tras MVP; un pequeño fallo de prueba inyectado es suficiente para probar que el carril B detecta una regresión, no para certificar poder detector general.
