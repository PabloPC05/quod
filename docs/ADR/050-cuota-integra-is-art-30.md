# ADR-050: Cuota íntegra del Impuesto sobre Sociedades (art. 30.1 LIS) como adaptador de composición

- **Fecha:** 2026-12-15
- **Estado:** Aceptado. Lo motiva la revisión `6358193668` de la PR #65 («Falta scope Catala de cuota
  íntegra LIS (art30, tipos art29 y escalas DT44), con tests de tarifa por tramo, base negativa/cero
  y redondeo, sin sustituir por tipo fijo»). El número 050 estaba libre: el ADR más alto del
  repositorio es el 046 y no existe `docs/ADR/047`, `048` ni `049`.
- **Ámbito:** LIS 27/2014, art. 30.1; en relación con el art. 29.1 y la disposición transitoria 44.ª.2,
  ya modelados por `LisTaxRate` (W4-IS-06), y con los arts. 10.1 y 10.3, ya modelados por
  `LisTaxableBase` (W4-IS-07). Añade **un** módulo adaptador, `Lis_gross_tax`, y no modifica ningún
  `.catala_en.md` existente ni la congelación de ningún ticket.
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`. Art. 30.1 en las líneas 1634-1642; art. 29.1 en las
    líneas 1544-1588; DT 44.ª.2 en las líneas 4916-4928; art. 105 en la línea 3300 y siguientes.
  - `docs/ADR/003-convenciones-de-modelado.md` §3.d (redondeo único), §3.e.2 (tipos como fracción en
    `[0, 1]`), §4.1 (el signo de una base) y §4.4 (datos fuera de dominio del llamador).
  - `docs/ADR/011-dudas-planner-sociedades.md` §1 (redacción vigente en 2026) y
    `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §10.8, §16.2 y §17.2 (forma de una salida
    discriminada: estado más bloque opcional, para que una cifra suelta no se lea como determinada).
  - `docs/GLOSSARY.md` (la cuota de una escala se llama `scale_gross_tax`; la cuota íntegra estatal del
    IRPF, `state_gross_tax`) y `docs/COVERAGE.md` (estado de los dos módulos compuestos).

## 1. El hueco que cierra

La ruta vertical publicaba la base imponible del art. 10 y el tipo del art. 29 ejecutados en Catala,
pero **ningún** `scope` multiplicaba la una por el otro: la cuota del Impuesto sobre Sociedades se
publicaba `unavailable` y el total del actor sociedad era `Absent`. El hueco estaba bien acotado, pero
tenía dos consecuencias que la revisión de la PR #65 señaló:

1. La ruta no podía distinguir «falta la cuota» de «la cuota es cero», y cualquier consumidor que
   necesitara la cifra la habría reimplementado en Python —un tipo fijo— fuera del control del
   proyecto.
2. El contrato del puerto nombraba `W4-IS-07` como bloqueo de la cuota íntegra, y `W4-IS-07` es la
   base del art. 10 y la renta del art. 11, no la cuota. Un `blocked_by` falso se lee como si el
   ticket existiera y estuviera pendiente de auditoría.

El art. 30.1 es una sola frase —«Se entenderá por cuota íntegra la cantidad resultante de aplicar a
la base imponible el tipo de gravamen»— y no crea ninguna cifra: la base y el tipo ya están
publicados y auditados por sus módulos. Por eso la pieza que falta es un **adaptador**, no un ticket
nuevo del Planner: no hay hechos nuevos que congelar ni umbrales que el Planner deba fijar.

## 2. Decisión

Se añade `src/lis/2026/lis_gross_tax.catala_en.md` (`> Module Lis_gross_tax`, scope `LisGrossTax`),
que compone los tres `scope` ya existentes y publica **una** magnitud de cuota:

| Entrada o salida | Origen | Precepto |
| :--- | :--- | :--- |
| Base imponible | `Lis_taxable_base.LisTaxableBase` (subscope) | arts. 10.1 y 10.3 |
| Tipo único y escala | `Lis_tax_rate.LisTaxRate` (subscope) | art. 29.1 y DT 44.ª.2 |
| Cálculo por tramos | `Fiscal_math.ProgressiveScale` (subscope) | aritmética común, ADR 003 §3.d |
| Cuota íntegra | `LisGrossTax.outcome.gross_tax` | art. 30.1, párrafo primero |

Reglas de la decisión, todas verificables en el módulo y en sus tests:

1. **Cuota íntegra, no líquida.** El art. 30.2 y sus bonificaciones y deducciones quedan fuera. El
   módulo no tiene ninguna salida de cuota líquida, y su nombre no usa la palabra «cuota» para que
   ninguna cifra se rotule como una magnitud que no determina.
2. **Sin tipo fijo.** El adaptador no escribe ningún porcentaje: usa el tipo único o la lista de
   tramos que publica `LisTaxRate`. Un cambio de la DT 44.ª se propaga sin tocar el adaptador.
3. **Tipo único y escala son excluyentes y se comprueban.** `rate_regime_is_unambiguous` exige que
   exactamente uno de los dos booleanos del art. 29 sea cierto; con los dos ciertos o los dos falsos
   el estado es `TaxRateRegimeIndeterminate` y no hay importe. Cuando rige la escala, el 25 por ciento
   que `LisTaxRate` conserva en `single_tax_rate` es un valor testigo y **no** se publica como tipo
   determinante de la cuota.
4. **Base cero y base negativa son estados distintos.** Base `$0.00` da cuota `$0.00` determinada;
   base negativa da `TaxableBaseNotPositive` y ningún importe, porque el art. 26 la compensa en
   períodos siguientes y un `$0.00` la haría indistinguible de una cuota cero.
5. **Base no determinada no es base cero.** Si `LisTaxableBase` no publica importes, el estado es
   `TaxableBaseNotDetermined` y la cuota es `Absent` (ADR 038 §10.8 y §16.2).
6. **Art. 105 fuera de alcance, con estado propio.** El párrafo segundo del art. 30.1 calcula la cuota
   sobre la base minorada o incrementada por las cantidades de la reserva de nivelación. El hecho
   entra como `entity_applies_article_105`; si es cierto, el estado es
   `Article105AdjustmentNotModeled` y no hay importe. No se modela el art. 105 ni se aproxima.
7. **Un solo redondeo.** Con tipo único, un producto `decimal × money`; con escala, la cuota de
   `Fiscal_math.ProgressiveScale`, cuyo redondeo por tramo está documentado y probado en su §4. El
   adaptador no vuelve a redondear.
8. **Períodos cortos sin duplicar la proporción.** El prorrateo del primer tramo
   (`tax_period_days` sobre 365) lo aplica `LisTaxRate` antes de publicar la lista; el adaptador no
   recibe el año ni la fecha de cierre.

## 3. Comprobación de conflictos antes de escribir

- **LGT (Ley 58/2003).** El art. 58 LGT llama «deuda tributaria» a la cuota más los recargos, intereses
  y sanciones. Los módulos de `src/lgt/2026/` implementan prescripción, recargos, intereses y
  sanciones (`Lgt_late_payment_interest`, `Lgt_late_filing_surcharge`, `Lgt_penalty_*`, …) y **ninguno**
  publica una cuota íntegra de un impuesto. No hay colisión de nombres (`Lgt*` frente a `Lis*`) ni de
  conceptos: este módulo no calcula recargos, intereses ni sanciones, y su cuota no es una deuda
  tributaria.
- **LSC (Ley 1/2010).** Los módulos de `src/lsc/2026/` implementan capital mínimo, reserva legal,
  dividendos, autocartera y remuneraciones del órgano de administración. Ninguno publica una cuota
  impositiva. `LscProfitSharingRemuneration` y `LscDirectorRemuneration` calculan importes de
  retribución societaria, no bases ni tipos del IS; este adaptador no los invoca ni los duplica.
- **Ámbito del IS ya modelado.** `LisTaxRate` (W4-IS-06) cubre el art. 29.1 y la DT 44.ª.2;
  `LisTaxableBase` (W4-IS-07) cubre los arts. 10.1, 10.3 y 11. El adaptador no reabre ninguno de los
  dos ni corrige sus estados de cobertura.

## 4. Alternativas descartadas

1. **Multiplicar en `engine/vertical_ports.py` (Python).** Es reimplementar una regla fiscal fuera de
   Catala, contra la política de verificación vigente (Catala es la única formalización) y contra
   `AGENTS.md` §1.3 y §5.5. Descartada.
2. **Añadirlo como ticket nuevo del Planner (`W4-IS-12`).** No hay hechos que congelar: la base y el
   tipo son entradas ya publicadas. Un ticket exigiría `planner_freeze`, huella y un Oracle sobre una
   interfaz que ya existe, y el Planner no puede congelar una composición sin duplicar los contratos
   de W4-IS-06 y W4-IS-07. Descartada.
3. **Aplicar el 25 por ciento como tipo por defecto cuando rige la escala.** Es exactamente el tipo
   fijo que la revisión prohíbe y produciría una cuota un 6 por ciento más alta en la escala de 2026.
   Descartada.
4. **Publicar `$0.00` cuando la base es negativa.** Convierte una base compensable en una cuota cero
   determinada. Descartada por ADR 003 §4.1 y §4.4.
5. **Calcular también la cuota líquida.** Exigiría modelar bonificaciones y deducciones que ningún
   ticket ha congelado; sería inventar preceptos. Descartada.

## 5. Consecuencias

- `docs/COVERAGE.md` registra `Lis_gross_tax` como fila de adaptador en estado `pendiente`: implementar
  y cruzar no es auditar, no hay golden AEAT, no hay fuzzing y no hay auditor independiente. La fila
  de `W4-IS-06` y la de `W4-IS-07` **no cambian**.
- El puerto del IS de la ruta vertical puede consumir el nuevo `scope` en una PR posterior; este ADR
  no cablea `engine/`.
- El Oracle del adaptador es ciego y sus casos se deducen del BOE, no de la implementación; su cierre
  y el del Coder quedan en `docs/ticket_reports/W4-IS-30__{coder,oracle}.json`. Un cierre de Oracle no
  es una auditoría: el adaptador sigue sin sello `auditado`.
- Nada de esto declara nada ante la AEAT ni abre la puerta de ADR 010 §6.
