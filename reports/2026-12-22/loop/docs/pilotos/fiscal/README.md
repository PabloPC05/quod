# Piloto fiscal del 21 y 22 de diciembre de 2026

El inventario de Quod en `e968414` contiene cinco candidatas sin módulo, ticket ni cierre heredado. Las cinco fuentes coinciden con el manifiesto. El diseño usa una obligación por unidad y una sesión de Luna independiente por unidad. Los niveles y la completitud se fijaron en el plan `49d9aea` antes de abrir la cola. Ninguna fila constituye una validación fiscal.

## Resultado y límites de la primera fase

Se integraron las cinco unidades en la rama local aislada `pilot/fiscal`. El primer ciclo terminó con dos bloqueos. Para completar el plan hubo que mejorar las instrucciones de sintaxis y reabrir dos unidades con `retry`. Los 19 casos pasaron en los candidatos finales. Las tres unidades parciales dejaron residuales en `READY`. El [cierre de las residuales](cierre/README.md) documenta la segunda fase y el estado vigente de las cinco obligaciones.

| Unidad | Estado final | Casos | Commit | Recorrido |
| --- | --- | ---: | --- | --- |
| Galicia 13 | FORMALIZED | 1 | `d15ccd1` | Primer turno |
| Madrid 19 | FORMALIZED | 1 | `2492c54` | Reparación automática tras reproducir el error en Catala |
| Madrid 28 | PARTIAL | 7 | `5e080ff` | Dos fallos de sintaxis, reapertura manual y un turno nuevo |
| Madrid 36 | PARTIAL | 5 | `851e7c0` | Timeout, reintento automático, dos fallos de sintaxis, reapertura manual y un turno nuevo |
| LIRPF 40 | PARTIAL | 5 | `3af1840` | Primer turno |

- **[Primer ciclo](live.jsonl)** con `quod-loop 4eb5fcf`. Partió de SQLite vacía, leyó 5.920 obligaciones y creó 5.316 unidades. Se limitaron los despachos al plan. Hubo tres segundos turnos en contexto. Madrid 19 se reparó con éxito. Las dos salidas decimales opcionales fallaron por omitir `content` en `Present content`. El [informe inicial](report-live.json) registra la salida con dos escaladas de código y el proceso devolvió 4.
- **[Reaperturas](retries.jsonl) y [segundo ciclo](second.jsonl)** con `70b17f9`. Se añadió una pauta de sintaxis de Catala 1.3.2 y se reabrieron Madrid 28 y 36. Los nuevos borradores pasaron a la primera. El [informe acumulado](report-second.json) conserva los once intentos y la versión de cada uno. El proceso devolvió 0.
- **[Reinicio](replay.jsonl)** con la misma cola. Solo se ejecutaron la sincronización y el drenaje, con salida 0. El [informe tras el reinicio](report-replay.json) coincide byte a byte con el segundo informe. Los [manifiestos](manifests/) y [registros de puertas](gates/) se verificaron por su SHA-256 canónico, referencia de Git, alcance y fuente. Las pruebas, el plan y las fuentes no cambiaron durante las integraciones.

Los dos cierres completos se limitan a los parámetros autonómicos. La cobertura global permanece incompleta. No se observó un límite de cuota real ni se ejecutó una nueva corrida íntegra desde cero con el mensaje actualizado.

## Unidades seleccionadas

| Obligación | Nivel | Alcance congelado | Fuente fijada en Quod |
| --- | --- | --- | --- |
| `CCAA_GALICIA:2026:art-13` | T1 | Completo para el importe autonómico | [Galicia, art. 13](https://github.com/PabloPC05/quod/blob/e968414/sources/ccaa/2026/galicia/BOE-A-2011-18161.md#L1222-L1227) |
| `CCAA_MADRID:2026:art-19` | T1 | Completo para el importe autonómico | [Madrid, art. 19](https://github.com/PabloPC05/quod/blob/e968414/sources/ccaa/2026/madrid/BOCM-m-2010-90068.md#L867-L872) |
| `CCAA_MADRID:2026:art-28` | T2 | Parcial para el tipo general de inmuebles | [Madrid, art. 28](https://github.com/PabloPC05/quod/blob/e968414/sources/ccaa/2026/madrid/BOCM-m-2010-90068.md#L1186-L1191) |
| `CCAA_MADRID:2026:art-36` | T2 | Parcial para la regla residual de documentos notariales | [Madrid, art. 36](https://github.com/PabloPC05/quod/blob/e968414/sources/ccaa/2026/madrid/BOCM-m-2010-90068.md#L1382-L1387) |
| `LIRPF_35_2006:2026:art-40` | T2 | Parcial para la selección del criterio de valoración del apartado 2 | [LIRPF, art. 40](https://github.com/PabloPC05/quod/blob/e968414/sources/lirpf_35_2006/2026/BOE-A-2006-20764.md#L1684-L1689) |

## Contratos y pruebas congelados

Los [19 casos de entrada](casos-propuestos.json) identifican cada fuente por SHA-256. Cada fila contiene las entradas y a continuación las salidas esperadas en el orden declarado. Las cadenas decimales expresan importes en euros o tipos en tanto por uno. Una tasa `null` representa una regla inaplicable. Estos vectores son material de preparación de pruebas y no deben incluirse en las instrucciones de Luna.

1. **Galicia 13 y Madrid 19.** Dos módulos independientes sin entradas, cada uno con una salida `regional_minimum_amount` de tipo `money`. Comparar en cada módulo con el importe literal de su fuente, al céntimo. La aplicación del mínimo en la liquidación estatal pertenece a `IpExemptMinimum` y `IpLiquidableBase`, con ticket W5-IP-16 pendiente. No duplicar esa lógica.
2. **Madrid 28.** Distinguir transmisión de inmueble, constitución o cesión de derecho real inmobiliario, garantía y existencia de un régimen especial aplicable. Verificar por separado las tres operaciones admitidas, la garantía excluida, una operación ajena al ámbito y la prioridad del régimen especial. Indicar si se aplica la regla y devolver su tipo decimal cuando corresponda. La clasificación de los regímenes especiales queda fuera.
3. **Madrid 36.** Comprobar primera copia, escritura o acta y exclusión por artículos anteriores. Incluir escritura y acta admisibles, copia ulterior, documento distinto y operación cubierta por una disposición anterior. No resolver dentro del módulo los artículos anteriores ni calcular la cuota. En ambas unidades de Madrid una regla inaplicable debe distinguirse de un tipo tributario cero.
4. **LIRPF 40.** Dada la inclusión en el art. 6.5 y la clasificación de la operación, seleccionar si procede el criterio del interés legal al último día del período. Probar préstamo, captación de capital ajeno, utilización de capital ajeno, operación ordinaria y exclusión del art. 6.5. La determinación del valor de mercado, la prueba en contrario y la consulta del tipo vigente quedan fuera.

## Protocolo del ensayo

- Congelar el plan y las pruebas antes del primer despacho. Registrar las huellas individuales de las fuentes, los módulos, el alcance y las invariantes. Conservar los casos reservados fuera del contexto del redactor.
- Inicializar SQLite vacía y sincronizar con `--watch --drain --sync --scopes estatal,galicia,madrid --tax-year 2026 --max-articles-per-unit 1`. Limitar el despacho a las cinco entradas congeladas.
- Comprobar cada manifiesto y cada integración en Git. Una unidad parcial debe dejar residual. La marca `FORMALIZED` requiere evidencia completa y no implica contraste con la AEAT.
- Reiniciar sobre la misma cola y comparar intentos, evidencias y referencia. La reconstrucción sin historial queda fuera del ensayo porque la API solo reconoce evidencia del commit exacto.
- Registrar reparación real únicamente si el compilador reproduce un error local y Luna recibe el segundo turno. Si todo pasa a la primera, dejar esa vía sin validar. No insertar errores en las fuentes, modificar las expectativas ni forzar una cuota.
