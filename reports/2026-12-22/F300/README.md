# F300 · 300 cláusulas de 2026

**Cobertura integral por determinar.** La selección partió de artículos sin enlace en la cobertura de b59d3332 y excluyó el lote F50 y los pilotos identificados. Los 300 expedientes representan 300 cláusulas de artículos diferentes. Los módulos siguen pendientes. No se asigna crédito de artículo completo, validación AEAT ni liquidación.

Para acelerar la comparación se eligió una magnitud por artículo. El Planner aportó operación, valor de control y pasaje. El generador comprueba la magnitud en la cita, elige una plantilla y recibe el resto de requisitos en `conditions_met`. Esta simplificación dejó fuera precisamente la selección jurídica que debe hacer un extractor de artículos completos. Tampoco resuelve vigencia, remisiones ni combinaciones de beneficios. El registro en el mapa solo vincula el fichero con su fuente.

## Dos ensayos de extracción de magnitudes

Se leen las fuentes sin abrir implementaciones. Se contrasta con las magnitudes de planificación. Los grupos tienen distinta dificultad y el lote nuevo se eligió por disponibilidad de cláusulas cuantitativas.

| Método | Histórico 45 aciertos | Nuevos 300 aciertos | Erróneos nuevos | Abstenciones nuevas |
| --- | ---: | ---: | ---: | ---: |
| Enteros y unidad única | 35 | 63 | 4 | 233 |
| Tipado previo y unidad única | 45 | 140 | 1 | 159 |
| Primera magnitud compatible en todo el cuerpo | 45 | 298 | 2 | 0 |
| Con pasaje del Planner | Sin medir | 300 | 0 | 0 |

La última fila incorpora la selección del pasaje. Todas reciben la unidad buscada. Ver `extraction.json`. Ninguna tasa cuantifica interpretación autónoma. La cohorte conserva las cinco dudas previas F50-30, 33, 34, 38 y 39 fuera del ensayo.

## Evidencia de ejecución

| Lote | Generadas | Casos propios | Oracle | Desarrollo Bench | Reserva Bench | Cláusulas con reserva |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 50 | 250 | 363 | 4800 | 4800 | 50 |
| B | 50 | 247 | 315 | 4034 | 4032 | 49 |
| C | 50 | 250 | 263 | 2568 | 2568 | 50 |
| D | 50 | 226 | 241 | 2008 | 1992 | 42 |
| E | 50 | 241 | 280 | 3054 | 3048 | 47 |
| F | 50 | 250 | 342 | 4800 | 4800 | 50 |
| Total | 300 | 1464 | 1804 | 21264 | 21240 | 288 |

Quod Bench f1e1e96 verificó todas las salidas en ambos paneles matemáticos del primer intento 7fba948a. Sin reparaciones de candidatos. Los 12 contratos de importe fijo agotan el dominio booleano en desarrollo. Se verifica el árbol de candidatos con las listas SHA256 y los informes públicos. El repositorio no incluye las entradas reservadas. Oracle independiente d531e749 y auditoría estática e7eec176. En 215 transcripciones se aplica sangría Markdown a marcadores de nota.

Mantener en cuarentena para integración F300-056, 072 y 218 por alcance temporal y 073 por redondeo de un componente. No componer ese importe redondeado en una liquidación. El control de vigencia del ejercicio queda fuera de las cláusulas.

Se tardó 0,360 s en emitir los seis lotes tras la planificación y 0,061 s al repetir con caché de fuente por sublote. Medidas únicas sobre la misma máquina con carga concurrente. Se compararon byte a byte los 600 archivos del generador. No se reutilizan resultados de pruebas. Los tiempos excluyen planificación, agentes y Bench. No se llamó a Luna. El perfil fast ejecutó 200 iteraciones por módulo con comprobaciones de exclusión y monotonía o constancia en Python.

## Reproducción en un worktree limpio

Usar una copia de docs/fifty de 6ed64b2a y un checkout de Quod Bench que contenga f1e1e96. Los scripts de comprobación solo requieren informes públicos.

```sh
python3 scripts/lab_fiscal/test_f300.py
python3 scripts/lab_fiscal/replay300.py
python3 scripts/lab_fiscal/measure300.py ~/q50-release/docs/fifty
python3 scripts/lab_fiscal/verify300.py ~/quod-bench
nix develop --command scripts/clerk_slot.sh python3 scripts/lab_fiscal/run300.py "$(mktemp -d)/run"
QUOD_FUZZ_PROFILE=fast nix develop --command scripts/clerk_slot.sh python3 -m pytest -n auto -q scripts/lab_fiscal/fuzz300.py
python3 scripts/collect_reports.py --strict
python3 scripts/check_repo.py
```

## Cruce local

Los tres motores aprobaron los 3.268 casos cada uno, sin reparaciones. El tipado global tardó 92,132 s, OCaml 439,858 s, Python 32,512 s y C 276,094 s. Las ejecuciones propia y cruzada compartieron máquina y se solaparon. Los registros separados están en `coder.jsonl` y `cross.jsonl`. El coste principal medido es compilar y ejecutar las pruebas.
