# Piloto de 20 formalizaciones fiscales · 22 de diciembre de 2026

**No supera los umbrales de autonomía.** La primera ejecución integró 19 de las 20 unidades de forma autónoma. La vigésima requirió reabrir una escalada después de medir. Las 20 tienen ahora evidencia técnica completa dentro de su alcance.

| Indicador | Resultado | Mínimo para superar el umbral |
| --- | ---: | ---: |
| Primer intento | 16/20 (80 %) | 19/20 (>90 %) |
| Con reparación automática | 19/20 (95 %) | 20/20 (>98 %) |
| Cierre tras intervención | 20/20 (100 %) | No puntúa |

## Diseño

El [conjunto fijado](cohort.json) contiene nueve unidades T1 y once T2 elegidas entre artículos computables sin módulo, ticket ni cierre heredado en el inventario de 2026. Se priorizaron artículos breves con reglas acotables. La muestra no permite estimar el rendimiento de todo el corpus. Las preclasificaciones de los hechos son entradas de los módulos. No se midieron liquidaciones completas ni concordancia con AEAT.

Quod partió de `5c54888`. El commit `435ef96` fijó el plan, los esqueletos y 121 casos nuevos. Se usaron las [versiones registradas](versions.json), Quod API 1.1 en `aa46aca`, un trabajador y una sesión aislada de Codex Luna por unidad. Los casos de control permanecieron fuera del contexto del redactor. El supervisor arrancó en una cola vacía con `run --luna --watch --drain --sync --scopes estatal,andalucia,aragon,asturias,la_rioja --tax-year 2026 --max-articles-per-unit 1 --max-units 1 --poll-seconds 2` sobre `refs/heads/pilot/veinte-2026`.

La [ronda inicial](live.jsonl) con `7d9ba82` mide las 20 unidades, incluidos los bloqueos. Se cuenta acierto cuando el integrador acepta el candidato con evidencia completa. Solo un fallo local de tipado o sintaxis reproducido habilita un segundo turno en el mismo hilo. El [reinicio inicial](replay1.jsonl) confirmó 19 integraciones, una escalada y salida 4.

| Nivel | Primer intento | Tras reparación automática |
| --- | ---: | ---: |
| T1 | 6/9 | 9/9 |
| T2 | 10/11 | 10/11 |

## Fallos y cambios posteriores

- Andalucía 57, Aragón 150-2 y Asturias 17 se recuperaron en el segundo turno. El primero usó `==` donde Catala espera `=`. Los otros dos tuvieron errores de análisis sintáctico en los importes.
- Andalucía 24 excluyó indebidamente el 100 % del dominio. Las pruebas detectaron el fallo en los tres motores. El candidato no se integró. El supervisor continuó las otras 19 unidades.
- Después de congelar el resultado, `6e3de17` añadió recordatorios generales sobre límites y sintaxis. Se [reabrió](retry.jsonl) únicamente Andalucía 24. En la [ejecución posterior](post.jsonl), el primer borrador necesitó paréntesis entre operadores lógicos. La reparación automática lo corrigió y dejó la rama en `7efe929`. La mejora adicional de diagnóstico de paréntesis en `d5fa7b6` queda para otra medición.
- El [reinicio final](replay2.jsonl) devolvió 0. En ambos reinicios se contrastaron intentos, resultados, diario, evidencias y escaladas contra copias de SQLite. No hubo duplicados ni cambios de HEAD. Esto no sustituye un ensayo de caída forzada.

## Tiempo, consumo y verificación

La primera ronda duró 37 min 58 s de reloj. La mediana por unidad fue 88,8 s sumando sus turnos y verificaciones. Los 23 turnos registraron 16.879 tokens de entrada y 3.202 de salida. Los contadores proceden del último turno informado por Codex, sin sumar de nuevo el consumo acumulado del hilo. No se dispone de un coste monetario por artículo. La reapertura posterior consumió otros dos turnos y 4 min 47 s de reloj.

Los [resultados por unidad](units.csv) distinguen el tiempo inicial del acumulado. Las columnas de tokens incluyen la reapertura. El [detalle de intentos](attempts.json) separa las fases por el campo `log`. El [resumen](summary.json) agrupa por nivel y materia. Los 32 módulos del piloto fiscal pasaron los [227 casos por motor](backends.txt), 106 anteriores y 121 nuevos, en el commit final.

Ejecuta `python3 audit.py` desde esta carpeta. El verificador local recalcula las tasas, coteja los reinicios y verifica las huellas canónicas de los [manifiestos](manifests/) y [registros de puertas](gates/) y su cadena de commits. El ensayo también comprobó contra Git y SQLite las rutas modificadas, las fuentes y las pruebas congeladas, los padres de los commits y las evidencias vigentes. Esas comprobaciones requieren los repositorios y la cola originales.

**Recomendación.** Mantener el piloto supervisado. Antes de escalar, medir con otras unidades no vistas y la versión mejorada del redactor. Mantener la revisión independiente de fallos de lógica sin revelar casos reservados.
