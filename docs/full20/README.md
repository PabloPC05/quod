# R20 · Ensayo cerrado en cuarentena

Se revisaron 20 artículos inéditos de las fuentes fijadas de 2026, sin coincidencias con F50 ni F300. **Uno íntegro según auditoría estática, 16 parciales y 3 suspendidos.** La atribución de autoridad del art. 78 de la Ley 16/1985 se aisló en lab20/complete, fae9dd1c. No se asigna validación AEAT. El detalle por artículo y las dependencias ausentes figuran en [la auditoría](audit.md) y [las notas del Planner](review.md).

En F300 se acotó cada contrato para producir resultados comparables deprisa. Eso trasladó al Planner la elección del pasaje, el valor y la operación, y al llamador el resto de requisitos. F300 solo acredita cláusulas. R20 entregó al extractor la fuente completa, dependencias fijadas y contratos de hechos y unidades. El Planner definió la interfaz, las convenciones y límites del dominio. No se entregaron casos, citas seleccionadas, operaciones por expediente ni importes esperados. Las plantillas se desarrollaron viendo los textos del lote, por lo que su rendimiento fuera de muestra queda por medir.

## Resultados

| Variante | Commit | Compilan | Casos exactos sobre 13.804 de desarrollo |
| --- | --- | ---: | ---: |
| Luna directa | 823149a8 | 0/20 | 0 emitidos |
| Plantillas con Luna en seis abstenciones | 531d2500 | 13/20 | 11.715 |
| Revisión manual de plantillas | 0add4a17 | 20/20 | 13.804 |

Las plantillas iniciales compilaron 13 de 14. Falló la sintaxis de la escala del 01. Los seis borradores de Luna de 04, 05, 06, 13, 17 y 20 tampoco compilaron. La revisión corrigió siete módulos, sin pérdidas en desarrollo. Es una reparación asistida. No se atribuye al primer intento. No hay estimación de precisión de Luna sola por falta de resultados ejecutables.

Quod Bench f36666d contrastó una única vez la versión revisada contra la reserva. Coincidieron 8.803 de 8.803 casos y 45.409 campos, con 2.526 importes y error absoluto cero. Ver [agregados públicos](bench.json). La comparación se limita al contrato. La cobertura de las condiciones legales queda descrita en la auditoría.

## Puertas y discrepancias

El primer cruce de 129 casos propios y 411 del Oracle registró 525 de 540 en cada motor. La ejecución se detiene dentro del fichero R20-18. El intérprete individual distingue tres aserciones incompatibles con la conversión de kg a toneladas. Un segundo Oracle separado coincide en la unidad, pero dos fechas externas a 2026 se interpretan de manera diferente. Falló el ejecutable de ese fichero de 19 casos en los tres motores. El diagnóstico individual da 17 de 19. Se conservan ambos sin ajustar resultados. Ver [diagnóstico](diagnosis.jsonl). No volver a usar la reserva para corregir estos casos.

Los controles estrictos del lote bloquean el cierre con 20 dudas altas, diez que requieren ADR y un control fallido. La rama aislada R20-16 pasó el tipado global, ocho pruebas por motor, 200 iteraciones de fuzzing rápido, el colector estricto y check_repo. Los otros 19 artículos permanecen pendientes. Siguen en cuarentena las dudas de F50 y F300.

## Costes observados

Luna usó 42.939 tokens de entrada, 7.603 de salida y 184,311 segundos acumulados en las veinte solicitudes. Los seis intentos de respaldo representan 18.388 de entrada, 2.480 de salida y 59,853 segundos dentro del mismo total. El único artículo íntegro salió de plantilla en el primer intento. El coste repartido de la comparación por artículo íntegro equivale a todo el lote. Desde la selección congelada hasta el commit de reparación transcurrieron 10 min 59 s, incluyendo trabajo concurrente. El cruce posterior consumió 102,804 segundos de pared. No se suman fases solapadas. No hay tarifa monetaria ni telemetría completa del tiempo de los agentes para estimar euros por artículo.

## Reproducción sin otra cola

Usar un worktree desechable de la revisión correspondiente. No se llama a Luna ni se abren casos reservados. El fichero first.jsonl conserva las respuestas originales. Para repetir el cruce inicial de 540 casos usar 616c1d6e. El árbol final incluye también el segundo Oracle.

```sh
python3 scripts/lab_fiscal/emit20.py review
git diff --exit-code -- src/full20/2026 docs/full20/review.txt
nix develop --command scripts/clerk_slot.sh python3 scripts/lab_fiscal/run20.py "$(mktemp -d)/run"
nix develop --command scripts/clerk_slot.sh python3 scripts/lab_fiscal/check18.py
python3 scripts/collect_reports.py --strict
python3 scripts/check_repo.py
```

El cruce y las dos últimas puertas deben reflejar los bloqueos documentados. El ensayo queda archivado. Loop es el único ejecutor de A20.
