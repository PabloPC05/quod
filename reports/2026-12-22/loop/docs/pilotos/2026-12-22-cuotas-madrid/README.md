# Cuotas de Madrid y revisión de LIRPF 40

La rama local `pilot/cuotas-madrid` parte del plan `7d196af` sobre `c624ef4`. El piloto usó las herramientas de Quod `aa46aca`, un trabajador y sesiones independientes de Codex Luna. Se congelaron cinco pruebas por módulo nuevo. Los artículos 27 y 31 reciben la base imponible y el tipo previamente seleccionado en tanto por uno. El alcance se limita al cálculo de la cuota con esas entradas.

| Unidad | Resultado | Commit |
| --- | --- | --- |
| Madrid 27 | FORMALIZED | `071b534` |
| Madrid 31 | FORMALIZED | `5c54888` |
| Revisión de LIRPF 40 | ESCALATED_LEGAL | Sin cambio de código |

La [primera ejecución](live.jsonl) con `6214b8b` abrió una incidencia jurídica antes de asignar un borrador y continuó con Madrid. Registró el intento de preparación como normativo. La duda estaba escrita en el plan. Falta documentar si, para el supuesto del art. 40.2, una prueba de valor distinto puede desplazar el tipo legal sin desvirtuar la presunción de retribución del art. 6.5. El piloto conserva el módulo anterior y no acredita una respuesta jurídica.

Ambas unidades madrileñas fallaron en la redacción y en la reparación automática por sintaxis o tipos en las aserciones. Tras precisar los literales monetarios y decimales y la sintaxis de las aserciones en `5749b87`, se [reabrieron manualmente](retries.jsonl) las dos unidades de código. La [segunda ejecución](second.jsonl) integró ambas en un turno cada una sin cambiar las pruebas. Los tiempos de esos intentos fueron 99,65 y 102,70 segundos respectivamente. El recorrido completo requirió intervención.

Los [manifiestos](manifests/) y [registros de verificación](gates/) coinciden por SHA-256 canónico y forman una cadena de dos integraciones. Pasaron los [106 casos por motor](motores.txt) en el commit final. El [reinicio](replay.jsonl) creó cero unidades, conservó el mismo HEAD y no volvió a redactar. El drenaje devolvió 4 por la revisión jurídica pendiente. La cobertura del plan sigue incompleta. Este resultado es técnico y no equivale a validación de la AEAT.
