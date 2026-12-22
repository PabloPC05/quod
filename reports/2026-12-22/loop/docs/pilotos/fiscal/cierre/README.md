# Cierre de las residuales fiscales del 22 de diciembre de 2026

El [primer piloto](../README.md) terminó en `851e7c0`. Esta fase partió de una copia de su cola para conservar la historia de las integraciones. El plan `a3d1526` mantiene Galicia 13 y Madrid 19 y sustituye las tres entradas parciales por sus unidades `:residual`, con los mismos identificadores de obligación. Los contratos y los 60 casos nuevos se fijaron antes del despacho. Cada módulo nuevo llama al módulo original.

## Alcance de las tres ampliaciones

- **Madrid 28** identifica los supuestos especiales de familia numerosa y empresa inmobiliaria a partir de hechos aportados. Devuelve el tipo general y la cuota sobre la base recibida cuando procede. Quedan fuera el cálculo de tipos especiales y la regularización posterior.
- **Madrid 36** diferencia los documentos y operaciones incluidos en los artículos 32 a 35 antes de aplicar el tipo residual y calcular la cuota. La base imponible y la clasificación de los hechos son entradas.
- **LIRPF 40** evalúa la presunción del artículo 6.5 y distingue valoración ordinaria y operaciones financieras. El valor acreditado, el interés legal y el intervalo de vigencia son datos externos. Si el intervalo no cubre el último día del período, el módulo señala que falta el tipo aplicable.

`FORMALIZED` acredita el alcance técnico del contrato de cada obligación. La verificación de hechos, la validez jurídica de las pruebas aportadas y el contraste con la AEAT quedan fuera del piloto.

## Resultado verificado

Las cinco obligaciones del plan tienen evidencia vigente completa en `pilot/fiscal` en `8a04894`. Las tres filas originales en `PARTIAL` y sus evidencias permanecen como historial. El drenaje del plan activo registró cinco formalizadas, cero parciales y cero bloqueadas. El resto del inventario queda fuera de este recuento.

| Obligación | Commit de cierre | Casos vigentes | Casos del módulo anterior |
| --- | --- | ---: | ---: |
| Galicia 13 | `d15ccd1` | 1 | — |
| Madrid 19 | `2492c54` | 1 | — |
| Madrid 28 | `e6b3126` | 21 | 7 |
| Madrid 36 | `3f5799f` | 20 | 5 |
| LIRPF 40 | `8a04894` | 19 | 5 |

La [ejecución](live.jsonl) empleó `quod-loop` en `374ff51`, las herramientas de Quod en `e968414` y la rama local aislada. Se usó `run --luna --watch --drain --sync --scopes estatal,galicia,madrid --tax-year 2026 --max-articles-per-unit 1 --max-units 1 --poll-seconds 2` con la cola copiada y el directorio de datos en `a3d1526`. Cada residual pasó las seis puertas en una sesión independiente de Luna al primer intento. No hubo reparaciones ni escaladas en esta fase.

- El [informe de cierre](report-live.json) recoge las cinco evidencias vigentes. Se comprobaron los hashes de [manifiestos](manifests/) y [puertas](gates/), las fuentes, los alcances y la ascendencia de cada integración. Las evidencias de las dos unidades ya completas están en la [fase anterior](../manifests/).
- El [reinicio](replay.jsonl) sobre la misma cola solo sincronizó y drenó. No creó unidades, intentos ni integraciones. El [informe resultante](report-replay.json) coincide byte a byte con el de cierre. Ambos procesos devolvieron 0.
- La [prueba conjunta](cross.json) ejecutó los ocho archivos de pruebas en el commit final. Pasaron 62 casos de los cinco contratos vigentes y 17 de los tres módulos anteriores en cada uno de OCaml, Python y C. Se conservaron los 19 casos originales y sus resultados esperados.
