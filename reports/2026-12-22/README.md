# Quod · Archivo de resultados del 22 de diciembre de 2026

Este índice reúne los informes de las distintas ramas de Quod y los ensayos de Bench y Loop. Las pruebas sobre cuantías, la compilación, la autonomía y la cobertura jurídica se midieron por separado. Los lotes y las revisiones se solapan. Los recuentos de archivos incluyen versiones históricas.

## Por dónde empezar

| Experimento | Resultados y límites | Evidencias |
|---|---|---|
| Compilador determinista | [Dos rondas ciegas y reparaciones](../../scripts/boe_compiler/README.md) | [Mediciones](../../scripts/boe_compiler/evidence/) |
| Luna y escalas | [Tres artículos, dos rutas](../../scripts/boe_compiler/luna/README.md) | [Controles posteriores](../../scripts/boe_compiler/luna/evidence/) |
| D20 | [Comparación en 20 artículos y auditoría de omisiones](../../scripts/boe_compiler/d20/README.md) | [55 turnos](../../scripts/boe_compiler/d20/evidence/results.json) y [oráculo](../../scripts/boe_compiler/d20/oracle.json) |
| A20 | [Informe de Loop](A20/INFORME.md) y [auditoría de 17 candidatos](A20/audit/results.md) | [Tabla de cobertura](A20/coverage.csv), [turnos](A20/artifacts/), [Bench](bench/A20.md) y [resultado final](bench/reports/a20-final.json) |
| R20 | [Informe](R20/README.md), [auditoría estática](R20/audit.md) y [dependencias](R20/deps.json) | [Luna directa](R20/direct/), [comparación de Bench](bench/R20.md) y [resultado final](bench/reports/r20-final.json) |
| F300 | [300 cláusulas](F300/README.md) y [extracción](F300/extraction.json) | [Cierres por rol](F300/ticket_reports/) y [agregados](bench/reports/f300-final.json) |
| F50 | [Cierre de 45 candidatos](F50/README.md) y [bloqueos](F50/quarantine/ticket_reports/) | [Corte inicial de 46](F50/initial/COVERAGE.md), [corte revisado](F50/release/COVERAGE.md) y [Bench](bench/reports/fifty-final.json) |
| Laboratorio | [Primeros contratos](lab/README.md) y [regeneración y extracción](lab/segunda/README.md) | [Inventario](lab/inventory.json), [métodos](lab/segunda/methods.json) y [cierres](lab/ticket_reports/) |

### Supervisión y pilotos

- [Diseño de Loop](loop/README.md), [especificación](loop/SPEC.md) y [revisiones independientes](loop/reviews/README.md).
- [Civil](loop/docs/pilotos/2026-12-21-civil/README.md), [fiscal](loop/docs/pilotos/fiscal/README.md) y [ampliaciones](loop/docs/pilotos/fiscal/cierre/README.md).
- [Madrid](loop/docs/pilotos/2026-12-22-madrid/README.md), [cuotas y escalada jurídica](loop/docs/pilotos/2026-12-22-cuotas-madrid/README.md) y [piloto de veinte](loop/docs/pilotos/2026-12-22-veinte/README.md). Este último es distinto de A20, R20 y D20.

### Auditoría del motor y de la evaluación

- [Quod Bench](bench/README.md), [protocolo](bench/CONTEST.md), [contraauditoría](bench/reports/review.md), [dictámenes](bench/reports/core-reviews.json) y [todos los resultados archivados](bench/reports/).
- [Cobertura del motor](core/docs/COVERAGE.md), [decisiones y dudas](core/docs/ADR/), [cierres técnicos](core/ticket_reports/), [auditorías territoriales](audit/regional/) y [veredictos](audit/regional/veredictos/).
- [Pruebas de mutación](core/docs/MUTATION_TESTING.md), [verificación simbólica](core/docs/SYMBOLIC_VERIFICATION.md), [barrido de las oleadas 4–6](core/docs/SYMBOLIC_SCAN_W4_W6_2026-12-18.md) e [integración vertical](core/docs/vertical/README.md).
- [Revisión del cálculo marginal](core/docs/reports/pr113_marginal_review_20261219.md), [optimizador](core/docs/reports/pr114_solver_review_20261219.md), [triaje de escaladas](core/docs/reports/qnext19_escalations_20261219.md) y [otros informes técnicos](core/docs/reports/).

## Procedencia y comprobación

El [manifiesto](manifest.json) identifica los 2.918 archivos de esta carpeta tomados de los entornos de trabajo. Incluye 2.419 cierres por rol contando revisiones distintas. Los ensayos de compilación situados en scripts/boe_compiler se mantienen en su ubicación original y tienen sus propias verificaciones. Para comprobar los archivos desde la raíz de la rama se puede ejecutar lo siguiente.

```sh
python3 reports/2026-12-22/verify.py
python3 scripts/boe_compiler/d20/verify_draw.py
python3 scripts/boe_compiler/d20/audit.py
```

Cada entrada registra el origen, la revisión de Git cuando se pudo asociar al archivo y dos huellas SHA-256. En 104 entradas la revisión figura como null porque la copia de trabajo era local, estaba modificada o procedía de una ejecución sin versión identificada. En 35 archivos se normalizaron rutas personales o temporales. original_sha256 corresponde al original y sha256 a la copia publicada. Se conservan las conclusiones de cada corte aunque otra revisión posterior las matice.

Los informes históricos conservan las referencias de sus repositorios de origen. Algunos enlaces internos apuntan a código, directorios de ejecución o fuentes que solo existen allí. Los paneles reservados, las sesiones privadas, credenciales y las notas personales del blog quedan fuera. Este archivo conserva los resultados y no vuelve a ejecutar los experimentos históricos.
