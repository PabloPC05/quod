# Ronda de Madrid · 22 de diciembre de 2026

El supervisor independiente de quod-loop `d571e4e` usó Quod `99b1abb`, la rama local `pilot/ronda-madrid` y una cola SQLite nueva. Se congelaron dos unidades T2 y trece casos en `f6f97c7` sobre `61a09f7`. El primer arranque sin inicializar la cola salió con código 2 antes de llamar a Luna. Tras ejecutar `init` se completó el ciclo con un despacho por lote.

| Unidad | Commit | Estado | Intentos |
| --- | --- | --- | --- |
| Madrid 35 | afdbdac | FORMALIZED | 1 |
| Madrid 37 | 7f829fa | FORMALIZED | 1 |

Los [resultados](round.jsonl) incluyen seis comprobaciones superadas por unidad. Los [manifiestos](manifests/) concuerdan con los [registros de verificación](gates/) y los commits encadenados. El [reinicio](replay.jsonl) mantuvo el mismo HEAD sin crear unidades. Pasaron [96 casos en cada motor](cross.json), 83 anteriores y 13 nuevos. El cierre es técnico y limitado al plan. No acredita contraste con la AEAT.

La rama [pilot/ronda-madrid](https://github.com/PabloPC05/quod/tree/pilot/ronda-madrid) contiene el [plan y las pruebas](https://github.com/PabloPC05/quod/commit/f6f97c7), la [integración de Madrid 35](https://github.com/PabloPC05/quod/commit/afdbdac) y la [integración de Madrid 37](https://github.com/PabloPC05/quod/commit/7f829fa).
