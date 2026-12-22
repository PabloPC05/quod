# Quod · ensayos de formalización de 2026

**22 de diciembre de 2026.** Archivo de resultados, código, pruebas y revisiones independientes. Las ramas de laboratorio conservan primeros intentos, correcciones y bloqueos. Ningún resultado de esta serie concede por sí solo validación AEAT.

## Qué se consiguió

| Ensayo | Resultado | Evidencia |
|---|---|---|
| Prototipos | Extracción, plantillas, modelos y compilación por lotes | [Informe inicial](https://github.com/PabloPC05/quod/blob/b59d3332925bc34c2283463f094afcccfe4163bd/docs/lab_fiscal/README.md) · [Contraste histórico e inédito](https://github.com/PabloPC05/quod/blob/b59d3332925bc34c2283463f094afcccfe4163bd/docs/lab_fiscal/segunda/README.md) |
| F50 | 45 candidatos técnicos y 5 dudas de vigencia | [Informe y tiempos](https://github.com/PabloPC05/quod/tree/6ed64b2a174d76988ffd222d5a8d8ffc427b8723/docs/fifty) · [Cuarentena](https://github.com/PabloPC05/quod/commit/b6e99c9ae26b75fa239de08a03b95eb2d1a4d104) |
| F300 | 300 cláusulas con requisitos precalificados. Cobertura de artículos completos por determinar | [Informe y mediciones](https://github.com/PabloPC05/quod/tree/325dbab4c549e3f104fde1b11e5def3c4b035af2/docs/f300) · [Cierres por rol](https://github.com/PabloPC05/quod/tree/325dbab4c549e3f104fde1b11e5def3c4b035af2/docs/ticket_reports) |
| R20 | 1 artículo íntegro según auditoría estática, 16 parciales y 3 suspendidos | [Informe](https://github.com/PabloPC05/quod/tree/a69c849328f9137eb9a5ff01706fee6ed7485dd2/docs/full20) · [Auditoría por artículo](https://github.com/PabloPC05/quod/blob/a69c849328f9137eb9a5ff01706fee6ed7485dd2/docs/full20/audit.md) · [R20-16 aislado](https://github.com/PabloPC05/quod/tree/fae9dd1c6b80f5f8c15d08e2bfbbf1967b05be7e/docs/full20) |
| A20 | 17 candidatos contrastados. Ninguno acredita toda la cadena de hechos y remisiones | [Informe final](A20/INFORME.md) · [Cobertura por artículo](A20/coverage.csv) · [Auditoría](A20/logs/results.md) |

Para decidir qué puede reutilizarse, consultar primero los límites jurídicos de R20 y A20. El número de casos correctos mide el comportamiento dentro de cada contrato. Una base liquidable o una cuota recibida como entrada todavía requiere acreditar cómo se obtuvo.

## Código y pruebas

- [Generadores y comparación de métodos](https://github.com/PabloPC05/quod/tree/325dbab4c549e3f104fde1b11e5def3c4b035af2/scripts/lab_fiscal) y [módulos y pruebas F300](https://github.com/PabloPC05/quod/tree/325dbab4c549e3f104fde1b11e5def3c4b035af2/src/f300).
- R20 conserva [Luna directa](https://github.com/PabloPC05/quod/commit/823149a8ecc7869085fb8ae2c635986a297d53eb), [primer intento híbrido](https://github.com/PabloPC05/quod/commit/531d2500fa5237fafa288492e37d575248e99466) y [revisión con incidencias abiertas](https://github.com/PabloPC05/quod/commit/a69c849328f9137eb9a5ff01706fee6ed7485dd2).
- A20 conserva [exclusiones y comprobación previa](https://github.com/PabloPC05/quod/blob/059c6cd8cbd9582f2c1ecf14c6292b31e1e1bb0c/scripts/preflight_a20.py), [17 módulos con pruebas propias](https://github.com/PabloPC05/quod/tree/6b518307506c56ecd2bdd64030abeaa46dbe3191/src/a20), [Oracle independiente](https://github.com/PabloPC05/quod/tree/1a9b999913e8e6cdcc19e267b99237fbd45ff54d/oracle_a20) y [comprobaciones de auditoría](https://github.com/PabloPC05/quod/tree/6e9f98e626f92fc38be0215f84964c98c586ded7/docs/a20-audit).
- [Inventario de revisiones](revisiones.md). Cada enlace fija el commit original. Los informes pueden mencionar rutas locales de los worktrees de ensayo.

## Resultados públicos de Quod Bench

| Lote | Informes agregados |
|---|---|
| F50 | [Desarrollo](https://github.com/PabloPC05/quod-bench/blob/2f80930986592feec3faf5e41aa384f6ad2f74fc/reports/fifty-development.json) · [Contraste ciego](https://github.com/PabloPC05/quod-bench/blob/2f80930986592feec3faf5e41aa384f6ad2f74fc/reports/fifty-final.json) |
| F300 | [Desarrollo](https://github.com/PabloPC05/quod-bench/blob/2f80930986592feec3faf5e41aa384f6ad2f74fc/reports/f300-development.json) · [Contraste ciego](https://github.com/PabloPC05/quod-bench/blob/2f80930986592feec3faf5e41aa384f6ad2f74fc/reports/f300-final.json) |
| R20 | [Desarrollo](https://github.com/PabloPC05/quod-bench/blob/2f80930986592feec3faf5e41aa384f6ad2f74fc/reports/r20-development.json) · [Contraste ciego](https://github.com/PabloPC05/quod-bench/blob/2f80930986592feec3faf5e41aa384f6ad2f74fc/reports/r20-final.json) |
| A20 | [Desarrollo](https://github.com/PabloPC05/quod-bench/blob/2f80930986592feec3faf5e41aa384f6ad2f74fc/reports/a20-development.json) · [Contraste ciego](https://github.com/PabloPC05/quod-bench/blob/2f80930986592feec3faf5e41aa384f6ad2f74fc/reports/a20-final.json) |

El archivo de informes incluye la documentación de ejecución de A20 como referencia histórica. Los comandos de Loop pertenecen a su propio repositorio. La reserva de Bench permanece separada.
