> Using Lis_taxable_base

# Tests (Oracle) — W4-IS-07 Concepto y determinación de la base imponible e imputación temporal

Escenarios independientes de los arts. 10 y 11 de la LIS 27/2014 (con el art. 26.1 y el art. 28
como remisiones), calculados a mano desde el texto fijado y la `catala-metadata` congelada
(huella `470699b87edb8971dbe8c7c90c0e683d5ea1113d9f11b43b9affd15c3423ff97`). Este fichero prueba el
contrato de los cuatro `scope` del ticket (`LisTaxableBase`, `LisDeferredPriceOperation`,
`LisDeferredInstalmentCreditImpairment` y `LisAccountingImputation`) con lo que la ley manda, no con
la implementación del Coder: si un caso falla, el hallazgo es del módulo o de la spec, y se escala
con el cierre JSON. Ningún esperado de este fichero se ha leído de una ejecución (`AGENTS.md` §5.2).

**Estado del módulo al escribir este fichero.** `src/lis/2026/lis_taxable_base.catala_en.md` es el
esqueleto del cableado: lleva la `catala-metadata` congelada y ninguna línea de código Catala. Por
eso este fichero **no compila solo**: `clerk typecheck` lo rechaza porque los cuatro `scope` no
están declarados con cuerpo. Ese es el orden previsto del cruce ciego (`AGENTS.md` §5.13): el
`clerk typecheck` y el `clerk test` de los dos ficheros los corre `cross_check_wave2.py` cuando
fusiona esta rama con la del Coder, y el cierre de la tanda depende además de W4-IS-01, W4-IS-02,
W4-IS-03 y W4-IS-05. Los importes esperados no cambian por ese orden de ejecución.

Todos los importes están en `$` (el literal `€` no parsea en `catala_en`) y ningún `money` lleva
más de dos decimales. Las citas de línea son las del fichero fijado
`sources/lis_27_2014/2026/BOE-A-2014-12328.md` (`LIS_27_2014`, `BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), comprobadas con `grep -n`; los rangos
`source_lines` del ticket van en algún apartado dos líneas por delante y aquí manda la línea real.

## 1. Texto legal de referencia

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:390-398`, el art. 10:

```text
###### Artículo 10. Concepto y determinación de la base imponible.

1\. La base imponible estará constituida por el importe de la renta obtenida en el período impositivo minorada por la compensación de bases imponibles negativas de períodos impositivos anteriores.

2\. La base imponible se determinará por el método de estimación directa, por el de estimación objetiva cuando esta Ley determine su aplicación y, subsidiariamente, por el de estimación indirecta, de conformidad con lo dispuesto en la Ley 58/2003, de 17 de diciembre, General Tributaria.

3\. En el método de estimación directa, la base imponible se calculará, corrigiendo, mediante la aplicación de los preceptos establecidos en esta Ley, el resultado contable determinado de acuerdo con las normas previstas en el Código de Comercio, en las demás leyes relativas a dicha determinación y en las disposiciones que se dicten en desarrollo de las citadas normas.
```

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:400-430`, los apartados del art. 11 que el módulo
modela y los que cita:

```text
###### Artículo 11. Imputación temporal. Inscripción contable de ingresos y gastos.

1\. Los ingresos y gastos derivados de las transacciones o hechos económicos se imputarán al período impositivo en que se produzca su devengo, con arreglo a la normativa contable, con independencia de la fecha de su pago o de su cobro, respetando la debida correlación entre unos y otros.

2\. La eficacia fiscal de los criterios de imputación temporal de ingresos y gastos, distintos de los previstos en el apartado anterior, utilizados excepcionalmente por el contribuyente para conseguir la imagen fiel del patrimonio, de la situación financiera y de los resultados, de acuerdo con lo previsto en los artículos 34.4 y 38.i) del Código de Comercio, estará supeditada a la aprobación por la Administración tributaria, en la forma que reglamentariamente se determine.

3\. 1.º No serán fiscalmente deducibles los gastos que no se hayan imputado contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas si así lo establece una norma legal o reglamentaria, a excepción de lo previsto en esta Ley respecto de los elementos patrimoniales que puedan amortizarse libremente o de forma acelerada.

Los ingresos y los gastos imputados contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas en un período impositivo distinto de aquel en el que proceda su imputación temporal, según lo previsto en los apartados anteriores, se imputarán en el período impositivo que corresponda de acuerdo con lo establecido en dichos apartados. No obstante, tratándose de gastos imputados contablemente en dichas cuentas en un período impositivo posterior a aquel en el que proceda su imputación temporal o de ingresos imputados en las mismas en un período impositivo anterior, la imputación temporal de unos y otros se efectuará en el período impositivo en el que se haya realizado la imputación contable, siempre que de ello no se derive una tributación inferior a la que hubiere correspondido por aplicación de las normas de imputación temporal prevista en los apartados anteriores.

4\. En el caso de operaciones a plazos o con precio aplazado, las rentas se entenderán obtenidas proporcionalmente a medida que sean exigibles los correspondientes cobros, excepto que la entidad decida aplicar el criterio del devengo.

Se considerarán operaciones a plazos o con precio aplazado, aquellas cuya contraprestación sea exigible, total o parcialmente, mediante pagos sucesivos o mediante un solo pago, siempre que el período transcurrido entre el devengo y el vencimiento del último o único plazo sea superior al año.

En caso de producirse el endoso, descuento o cobro anticipado de los importes aplazados, se entenderá obtenida, en dicho momento, la renta pendiente de imputación.

No resultará fiscalmente deducible el deterioro de valor de los créditos respecto de aquel importe que no haya sido objeto de integración en la base imponible por aplicación del criterio establecido en este apartado, hasta que esta se realice.

5\. No se integrará en la base imponible la reversión de gastos que no hayan sido fiscalmente deducibles.

6\. La reversión de un deterioro o corrección de valor que haya sido fiscalmente deducible, se imputará en la base imponible del período impositivo en el que se haya producido dicha reversión, sea en la entidad que practicó la corrección o en otra vinculada con ella. La misma regla se aplicará en el supuesto de pérdidas derivadas de la transmisión de elementos patrimoniales que hubieren sido nuevamente adquiridos.
```

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:1478-1482`, el art. 26.1, que es de donde viene la
compensación que este módulo solo resta:

```text
###### Artículo 26. Compensación de bases imponibles negativas.

1\. Las bases imponibles negativas que hayan sido objeto de liquidación o autoliquidación podrán ser compensadas con las rentas positivas de los períodos impositivos siguientes con el límite del 70 por ciento de la base imponible previa a la aplicación de la reserva de capitalización establecida en el artículo 25 de esta Ley y a su compensación.

En todo caso, se podrán compensar en el período impositivo bases imponibles negativas hasta el importe de 1 millón de euros.
```

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:1536-1538`, el art. 28, cuyo texto es un solo
párrafo y no contiene ninguna regla de justificación del gasto:

```text
###### Artículo 28. Devengo del impuesto.

El impuesto se devengará el último día del período impositivo.
```

## 2. Reglas que se deducen del texto (y de los ADR que las cierran)

1. **La base es una suma y una resta, con el signo de cada sumando (art. 10.1 y 10.3).** La renta
   del período se corrige «mediante la aplicación de los preceptos establecidos en esta Ley» y se
   minora «por la compensación de bases imponibles negativas». En la interfaz congelada la renta
   entra por `accounting_result` y las correcciones por `tax_adjustments`, cada una con su importe
   y su signo (`adjustment_amount`): una corrección que aumenta la base es positiva y una que la
   disminuye es negativa. La base es `accounting_result + Σ adjustment_amount` y después
   `− prior_period_loss_offset`.
2. **La base imponible se conserva negativa y no se acota en `$0` (ADR 003 §4.1).** El art. 26.1
   habla de «bases imponibles negativas» como magnitud que nace y se compensa en períodos
   siguientes, y el art. 10.1 no manda acotarla: el suelo `$0` del ADR 003 §4.1 alcanza a las
   deducciones **en cuota**, y la base no lo es (ADR 023 §2.2). Un `accounting_result` de
   −$1,000.00 sin correcciones da una base de −$1,000.00.
3. **La compensación no se recalcula aquí (art. 10.1 en relación con el art. 26.1).** El importe
   compensado lo publica `LisLossOffset` (W4-IS-05), con su límite del 70 por ciento y su millón;
   este módulo lo recibe por `prior_period_loss_offset` y **solo lo resta**. La compensación se hace
   «con las rentas positivas», así que el llamador no puede entregar un importe mayor que la renta
   previa positiva (ADR 025 §2.1): un `prior_period_loss_offset` superior a
   `income_before_loss_offset` es un dato fuera de dominio del llamador (ADR 003 §4.4) y lo que
   ocurre en ese supuesto no se asevera aquí. Lo que sí se prueba es la frontera: compensación igual
   a la renta previa (base $0.00) y un céntimo por debajo (base $0.01).
4. **«Superior al año» es una comparación estricta contra el aniversario (art. 11.4, párrafo
   segundo, y ADR 003 §2.1).** La operación es a plazos cuando «el período transcurrido entre el
   devengo y el vencimiento del último o único plazo sea superior al año», que se modela como
   `last_or_only_instalment_due_date > Date.add_round_down of accrual_date, 1 year`. Un vencimiento
   exactamente en el aniversario **no** es superior al año y no abre el criterio de cobro; un día
   más sí. La suma se hace con `Date.add_round_down` y no con `+ 1 year`, para que el 29 de febrero y
   el fin de mes no lancen `ambiguous date computation` (ADR 003 §2.2): el aniversario de
   |2024-02-29| es |2025-02-28|.
5. **Las rentas se entienden obtenidas «proporcionalmente a medida que sean exigibles los
   correspondientes cobros», salvo criterio de devengo (art. 11.4, párrafo primero).** El reparto se
   compone en `decimal` (cobros exigibles ÷ contraprestación total) y se aplica **una sola vez** a la
   renta, con un único redondeo (nota de redondeo del ticket y ADR 003 §3.c.1). En esta interfaz la
   única magnitud de renta es `total_consideration`, que es además el denominador, de modo que la
   parte imputable coincide con la suma de los cobros exigibles; con `entity_applies_accrual_criterion`
   o con una operación que no llega a un año, la renta entera se imputa al devengo («con
   independencia de la fecha de su pago o de su cobro», art. 11.1) y `imputable_income` es
   `total_consideration` aunque no se haya cobrado nada.
6. **El deterioro de los créditos de una operación a plazos no es deducible en la parte no integrada
   (art. 11.4, párrafo cuarto).** El precepto excluye de la deducción «aquel importe que no haya sido
   objeto de integración en la base imponible … hasta que esta se realice», de modo que el importe
   deducible es la pérdida por deterioro menos la parte no integrada. La parte no integrada no puede
   exceder el propio deterioro (es «aquel importe» del deterioro): el exceso es dato fuera de
   dominio del llamador (ADR 003 §4.4). La frontera se prueba donde el texto la fija, en `$0.00`
   (todo el deterioro no integrado) y en `$0.01` (un céntimo deducible).
7. **Sin registro contable no hay gasto deducible, salvo la excepción de la amortización libre o
   acelerada (art. 11.3.1.º).** «No serán fiscalmente deducibles los gastos que no se hayan imputado
   contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas …, a excepción de
   lo previsto en esta Ley respecto de los elementos patrimoniales que puedan amortizarse libremente
   o de forma acelerada». Son las dos entradas booleanas de `LisAccountingImputation`:
   `expense_recorded_in_profit_and_loss_account` y `freely_or_accelerated_depreciable_asset`. Con la
   primera en `false` y la segunda en `false`, `deductible_expense` es `$0.00`; con cualquiera de las
   dos en `true`, es el gasto entero con su signo.
8. **La reversión se parte en dos supuestos que el texto separa (arts. 11.5 y 11.6).** «No se
   integrará en la base imponible la reversión de gastos que no hayan sido fiscalmente deducibles»
   (11.5) frente a «la reversión de un deterioro o corrección de valor que haya sido fiscalmente
   deducible, se imputará en la base imponible del período impositivo en el que se haya producido
   dicha reversión» (11.6). `reversal_of_non_deductible_expense` es el hecho que el llamador
   califica; en `true` la reversión no se integra (`$0.00`) y en `false` se integra por su importe.
9. **Remuneraciones atrasadas: lo que la interfaz puede expresar y lo que no.** El requisito que la
   LIS fijada impone es el del art. 11.3.1.º, párrafo primero: una remuneración devengada y **no
   contabilizada** no es deducible en el período, y una remuneración devengada y contabilizada sí lo
   es, con independencia de que se pague más tarde (art. 11.1: «con independencia de la fecha de su
   pago o de su cobro»). Las dos polaridades se prueban aquí (`Remuneration_Accrued_Not_Recorded` y
   `Remuneration_Recorded_After_Accrual`). El **párrafo segundo** del art. 11.3.1.º —gasto
   contabilizado en un período posterior al del devengo, que se imputa en el período de la
   imputación contable «siempre que de ello no se derive una tributación inferior»— **no es
   expresable**: la interfaz recibe un hecho booleano del período y no hay entrada para «devengado
   en un período anterior y contabilizado en este», ni para la comparación de tributaciones, que
   exige la cuota de dos escenarios. Se escala como duda D-4 y no se asevera.
10. **El devengo llega como dato (art. 28).** «El impuesto se devengará el último día del período
    impositivo»: la fecha del devengo entra por `accrual_date` ya determinada por el llamador (el
    art. 27 fija el período y el art. 28 su último día, y el texto del art. 28 no tiene apartados ni
    regla de justificación del gasto, ADR 011 §3). El módulo no la calcula.

## 3. Tabla de los casos y cálculo a mano

Los importes de la columna «cálculo» son sumas y restas de céntimos exactos, sin producto ni
división, salvo en las operaciones a plazos, donde el reparto se hace en `decimal` y se redondea una
sola vez (ADR 003 §3.c.1 y §3.d).

### 3.1 `LisTaxableBase` (arts. 10.1, 10.3 y 26.1)

| Caso | `accounting_result` | `tax_adjustments` | `prior_period_loss_offset` | cálculo | esperado |
| :--- | ---: | :--- | ---: | :--- | ---: |
| Sin correcciones | 120.000,00 | `[]` | 0,00 | 120.000,00 | 120.000,00 |
| Correcciones de los dos signos | 100.000,00 | +50.000,00; −20.000,00; −500,00 | 0,00 | 100.000,00 + 29.500,00 | 129.500,00 |
| Una sola corrección desde cero | 0,00 | +5.000,00 | 0,00 | 0,00 + 5.000,00 | 5.000,00 |
| Pérdida con corrección negativa | −10.000,00 | −2.000,00 | 0,00 | −10.000,00 − 2.000,00 | −12.000,00 |
| Base negativa sin acotar | −1.000,00 | `[]` | 0,00 | −1.000,00 | −1.000,00 |
| Frontera del `$0`: u − 0,01 | 10.000,00 | −10.000,01 | 0,00 | 10.000,00 − 10.000,01 | −0,01 |
| Frontera del `$0`: u | 1.000,00 | −1.000,00 | 0,00 | 1.000,00 − 1.000,00 | 0,00 |
| Frontera del `$0`: u + 0,01 | 20.000,01 | `[]` | 20.000,00 | 20.000,01 − 20.000,00 | 0,01 |
| Compensación igual a la renta | 50.000,00 | `[]` | 50.000,00 | 50.000,00 − 50.000,00 | 0,00 |
| Compensación que deja un céntimo | 50.000,00 | `[]` | 49.999,99 | 50.000,00 − 49.999,99 | 0,01 |
| Compensación parcial tras correcciones | 500.000,00 | −100.000,00 | 100.000,00 | 400.000,00 − 100.000,00 | 300.000,00 |

### 3.2 `LisDeferredPriceOperation` (art. 11.4, párrafos primero a cuarto)

`deferral_applies` es `true` solo si la entidad **no** aplica el criterio del devengo y el
vencimiento del último o único plazo es **posterior** al aniversario del devengo.
`imputable_income` es `total_consideration × (Σ cobros ÷ total_consideration)` cuando el criterio de
cobro procede, y `total_consideration` en los demás casos.

| Caso | `accrual_date` | vencimiento | ¿aplica devengo? | `total_consideration` | cobros | cálculo | `deferral_applies` | `imputable_income` |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- | ---: |
| Vencimiento el día del aniversario (u) | 2026-01-15 | 2027-01-15 | no | 12.000,00 | [6.000,00] | no es «superior al año»: renta entera al devengo | false | 12.000,00 |
| Un día después (u + 1 día) | 2026-01-15 | 2027-01-16 | no | 12.000,00 | [6.000,00] | 6.000,00 ÷ 12.000,00 = 0,5 | true | 6.000,00 |
| Un día antes (u − 1 día) | 2026-01-15 | 2027-01-14 | no | 12.000,00 | [6.000,00] | renta entera al devengo | false | 12.000,00 |
| Devengo a fin de mes, aniversario exacto | 2026-01-31 | 2027-01-31 | no | 12.000,00 | [6.000,00] | 31-01 + 1 año = 31-01; igual, no superior | false | 12.000,00 |
| Devengo a fin de junio, un día más | 2026-06-30 | 2027-07-01 | no | 12.000,00 | [6.000,00] | superior al aniversario | true | 6.000,00 |
| 29 de febrero, aniversario recortado | 2024-02-29 | 2025-02-28 | no | 12.000,00 | [6.000,00] | 29-02 + 1 año = 28-02; igual, no superior | false | 12.000,00 |
| 29 de febrero, día siguiente | 2024-02-29 | 2025-03-01 | no | 12.000,00 | [3.000,00] | superior al 28-02 | true | 3.000,00 |
| Año bisiesto de por medio (366 días reales) | 2027-03-15 | 2028-03-15 | no | 10.000,00 | [3.000,00] | 366 días reales y aun así no supera el año: manda el aniversario | false | 10.000,00 |
| Criterio del devengo elegido | 2026-01-15 | 2028-01-15 | sí | 24.000,00 | [6.000,00] | art. 11.4, párrafo primero, exceptúa el devengo | false | 24.000,00 |
| Dos cobros parciales | 2026-03-01 | 2028-03-01 | no | 12.000,00 | [3.000,00; 1.000,00] | 4.000,00 ÷ 12.000,00 = 1/3 | true | 4.000,00 |
| Ningún cobro | 2026-03-01 | 2028-03-01 | no | 12.000,00 | `[]` | 0,00 ÷ 12.000,00 = 0 | true | 0,00 |
| Un solo cobro | 2026-03-01 | 2028-03-01 | no | 8.000,00 | [1.000,00] | 1.000,00 ÷ 8.000,00 = 0,125 | true | 1.000,00 |
| Cobrado del todo | 2026-03-01 | 2028-03-01 | no | 12.000,00 | [12.000,00] | 12.000,00 ÷ 12.000,00 = 1 | true | 12.000,00 |
| Contraprestación cero | 2026-03-01 | 2028-03-01 | no | 0,00 | [0,00] | la renta entera es 0,00 sea cual sea el reparto | true | 0,00 |
| Operación de menos de un año con cobros | 2026-01-01 | 2026-12-31 | no | 20.000,00 | [5.000,00] | art. 11.1: devengo, no cobro | false | 20.000,00 |

### 3.3 `LisDeferredInstalmentCreditImpairment` (art. 11.4, párrafo cuarto)

| Caso | `impairment_loss_amount` | `income_not_yet_integrated` | cálculo | esperado |
| :--- | ---: | ---: | :--- | ---: |
| Deterioro íntegro deducible | 100.000,00 | 0,00 | 100.000,00 − 0,00 | 100.000,00 |
| Parte no integrada parcial | 100.000,00 | 40.000,00 | 100.000,00 − 40.000,00 | 60.000,00 |
| Todo el deterioro no integrado (u) | 100.000,00 | 100.000,00 | 100.000,00 − 100.000,00 | 0,00 |
| Un céntimo deducible (u + 0,01 del deducible) | 100.000,00 | 99.999,99 | 100.000,00 − 99.999,99 | 0,01 |
| Sin deterioro | 0,00 | 0,00 | 0,00 − 0,00 | 0,00 |

### 3.4 `LisAccountingImputation` (arts. 11.3.1.º, 11.5 y 11.6)

| Caso | `expense_amount` | contabilizado | amortización libre | `reversal_amount` | reversión no deducible | esperado `deductible_expense` | esperado `imputable_reversal_income` |
| :--- | ---: | :--- | :--- | ---: | :--- | ---: | ---: |
| Gasto contabilizado, sin excepción | 10.000,00 | true | false | 0,00 | false | 10.000,00 | 0,00 |
| Gasto no contabilizado (control negativo) | 10.000,00 | false | false | 0,00 | false | 0,00 | 0,00 |
| Gasto no contabilizado, amortizable libre | 10.000,00 | false | true | 0,00 | false | 10.000,00 | 0,00 |
| Gasto contabilizado y amortizable libre | 10.000,00 | true | true | 0,00 | false | 10.000,00 | 0,00 |
| Remuneración atrasada no contabilizada | 4.500,00 | false | false | 0,00 | false | 0,00 | 0,00 |
| Remuneración atrasada contabilizada | 4.500,00 | true | false | 0,00 | false | 4.500,00 | 0,00 |
| Reversión de gasto no deducible (11.5) | 0,00 | true | false | 7.000,00 | true | 0,00 | 0,00 |
| Reversión de deterioro deducible (11.6) | 0,00 | true | false | 7.000,00 | false | 0,00 | 7.000,00 |
| Reversión de un céntimo | 0,00 | true | false | 0,01 | false | 0,00 | 0,01 |
| Gasto con signo negativo (reversión de un gasto) | −1.234,56 | true | false | 0,00 | false | −1.234,56 | 0,00 |
| Gasto nulo no contabilizado | 0,00 | false | false | 0,00 | false | 0,00 | 0,00 |

## 4. Base imponible: la frontera del `$0` y el signo (arts. 10.1 y 10.3)

La frontera del `$0` tiene los tres literales que pide `AGENTS.md` §3 —`-$0.01`, `$0.00` y
`$0.01`— y se alcanza por dos caminos distintos: con las correcciones del art. 10.3 y con el orden
`renta − compensación` del art. 10.1. Los negativos son el caso que distingue una base con signo de
una base acotada.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS07_Base_Without_Adjustments:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Base_Without_Adjustments:
  # La renta del período sin ninguna corrección: la suma de una lista vacía es cero y la base es la
  # renta entera (art. 10.1 y 10.3).
  # -- accounting_result: $120,000.00 (art. 10.3: resultado contable del Código de Comercio, dato del llamador)
  # -- tax_adjustments: [] (ninguna corrección de los arts. 12 a 18)
  # -- prior_period_loss_offset: $0.00 (art. 10.1 y 26.1: sin bases negativas pendientes)
  definition result.accounting_result equals $120,000.00
  definition result.tax_adjustments equals []
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = $120,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Base_Adjustments_Both_Signs:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Base_Adjustments_Both_Signs:
  # Correcciones de los dos signos: una positiva que aumenta la base, dos negativas que la
  # disminuyen (art. 10.3: «corrigiendo … el resultado contable», con el signo del precepto que la
  # produce).
  # -- accounting_result: $100,000.00
  # -- tax_adjustments: +$50,000.00 (gasto no deducible del art. 15), -$20,000.00 (exceso de
  #    amortización sobre el coeficiente del art. 12) y -$500.00 (corrección negativa del art. 13)
  # -- prior_period_loss_offset: $0.00
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment {
      -- adjustment_amount: $50,000.00
    };
    Lis_taxable_base.LisTaxAdjustment {
      -- adjustment_amount: -$20,000.00
    };
    Lis_taxable_base.LisTaxAdjustment {
      -- adjustment_amount: -$500.00
    }]
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = $129,500.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Base_Singleton_Adjustment:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Base_Singleton_Adjustment:
  # Lista de una sola corrección desde un resultado contable nulo: el otro extremo del recorrido de
  # la lista (clase `empty_and_singleton_list`).
  # -- accounting_result: $0.00
  # -- tax_adjustments: una única entrada de $5,000.00
  # -- prior_period_loss_offset: $0.00
  definition result.accounting_result equals $0.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment {
      -- adjustment_amount: $5,000.00
    }]
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = $5,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Base_Loss_With_Negative_Adjustment:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Base_Loss_With_Negative_Adjustment:
  # Pérdida contable más una corrección negativa: la base es negativa y no se acota (ADR 003 §4.1;
  # el art. 26.1 habla de «bases imponibles negativas»).
  # -- accounting_result: -$10,000.00 (art. 10.3)
  # -- tax_adjustments: una corrección negativa de -$2,000.00
  # -- prior_period_loss_offset: $0.00 (sin rentas positivas no hay nada que compensar)
  definition result.accounting_result equals -$10,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment {
      -- adjustment_amount: -$2,000.00
    }]
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = -$12,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Base_Negative_Result_Not_Floored:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Base_Negative_Result_Not_Floored:
  # Una base de -$1,000.00 es una base imponible negativa del art. 26.1 y se conserva: el suelo $0
  # del ADR 003 §4.1 solo alcanza a las deducciones en cuota.
  # -- accounting_result: -$1,000.00
  # -- tax_adjustments: []
  # -- prior_period_loss_offset: $0.00
  definition result.accounting_result equals -$1,000.00
  definition result.tax_adjustments equals []
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = -$1,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Base_Minus_One_Cent:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Base_Minus_One_Cent:
  # u - 0,01 del umbral $0: una corrección negativa que se lleva la base un céntimo por debajo de
  # cero, y el signo se conserva.
  # -- accounting_result: $10,000.00
  # -- tax_adjustments: -$10,000.01
  # -- prior_period_loss_offset: $0.00
  definition result.accounting_result equals $10,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment {
      -- adjustment_amount: -$10,000.01
    }]
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = -$0.01

#[test]
declaration scope Test_Oracle_IS_W4IS07_Base_Exactly_Zero:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Base_Exactly_Zero:
  # u: base exactamente nula por correcciones del art. 10.3. No es una base negativa y no queda renta
  # que compensar con ella en el período siguiente.
  # -- accounting_result: $1,000.00
  # -- tax_adjustments: -$1,000.00
  # -- prior_period_loss_offset: $0.00
  definition result.accounting_result equals $1,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment {
      -- adjustment_amount: -$1,000.00
    }]
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Base_One_Cent:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Base_One_Cent:
  # u + 0,01 del umbral $0, alcanzado por la compensación del art. 10.1 y no por las correcciones.
  # -- accounting_result: $20,000.01
  # -- tax_adjustments: []
  # -- prior_period_loss_offset: $20,000.00 (art. 10.1; el importe lo publica W4-IS-05)
  definition result.accounting_result equals $20,000.01
  definition result.tax_adjustments equals []
  definition result.prior_period_loss_offset equals $20,000.00
  assertion result.taxable_base = $0.01
```

## 5. Compensación de bases imponibles negativas (art. 10.1, con el art. 26.1)

La compensación entra ya calculada desde `LisLossOffset` (W4-IS-05) y aquí solo se resta. La
frontera útil es la que agota la renta del período sin pasarse: compensación igual a la renta previa
y un céntimo por debajo. El exceso no se asevera: la compensación se hace «con las rentas positivas»
(art. 26.1 y ADR 025 §2.1), de modo que un importe mayor es un dato fuera de dominio del llamador
(ADR 003 §4.4).

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS07_Offset_Consumes_Income:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Offset_Consumes_Income:
  # Compensación igual a la renta del período: la base queda en $0.00 y no en negativa, porque la
  # compensación se hace «con las rentas positivas» (art. 26.1) y el llamador no puede entregar más.
  # -- accounting_result: $50,000.00
  # -- tax_adjustments: []
  # -- prior_period_loss_offset: $50,000.00
  definition result.accounting_result equals $50,000.00
  definition result.tax_adjustments equals []
  definition result.prior_period_loss_offset equals $50,000.00
  assertion result.taxable_base = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Offset_Leaves_One_Cent:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Offset_Leaves_One_Cent:
  # Un céntimo de renta sin compensar: la base del período es positiva por $0.01.
  # -- accounting_result: $50,000.00
  # -- tax_adjustments: []
  # -- prior_period_loss_offset: $49,999.99
  definition result.accounting_result equals $50,000.00
  definition result.tax_adjustments equals []
  definition result.prior_period_loss_offset equals $49,999.99
  assertion result.taxable_base = $0.01

#[test]
declaration scope Test_Oracle_IS_W4IS07_Offset_Partial_After_Adjustments:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_IS_W4IS07_Offset_Partial_After_Adjustments:
  # El orden de las operaciones: primero las correcciones del art. 10.3 y después la compensación
  # del art. 10.1, que se calcula sobre la base previa (art. 26.1).
  # -- accounting_result: $500,000.00
  # -- tax_adjustments: -$100,000.00 (base previa $400,000.00)
  # -- prior_period_loss_offset: $100,000.00
  definition result.accounting_result equals $500,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment {
      -- adjustment_amount: -$100,000.00
    }]
  definition result.prior_period_loss_offset equals $100,000.00
  assertion result.taxable_base = $300,000.00
```

## 6. Operación a plazos: la frontera del año (art. 11.4, párrafo segundo)

«El período transcurrido entre el devengo y el vencimiento del último o único plazo sea superior al
año» es una comparación **estricta** contra el aniversario del devengo, calculado con
`Date.add_round_down` (ADR 003 §2.1 y §2.2). Los tres literales de la frontera son el vencimiento en
el aniversario, un día después y un día antes. El 29 de febrero de 2024 y el fin de mes cubren la
clase `boundary_dates`: el aniversario de |2024-02-29| es |2025-02-28| y el de |2026-01-31| es
|2027-01-31|.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Due_Exactly_One_Year:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Due_Exactly_One_Year:
  # u: el último plazo vence exactamente el día del aniversario. «Superior al año» no se cumple, así
  # que la operación no es a plazos, no hay criterio de cobro y la renta se imputa entera al devengo
  # (art. 11.1 y 11.4, párrafo primero: el criterio de cobro es la excepción).
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$6,000.00] (cobrado a medias, y da igual: rige el devengo)
  # -- accrual_date: |2026-01-15| (art. 28: último día del período impositivo)
  # -- last_or_only_instalment_due_date: |2027-01-15| = add_round_down(|2026-01-15|, 1 year)
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$6,000.00]
  definition result.accrual_date equals |2026-01-15|
  definition result.last_or_only_instalment_due_date equals |2027-01-15|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Due_One_Day_After:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Due_One_Day_After:
  # u + 1 día: el vencimiento es posterior al aniversario y la operación sí es a plazos. La renta
  # imputable es la parte exigible: 6.000,00 ÷ 12.000,00 = 0,5, aplicada una sola vez a la renta.
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$6,000.00]
  # -- accrual_date: |2026-01-15|
  # -- last_or_only_instalment_due_date: |2027-01-16|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$6,000.00]
  definition result.accrual_date equals |2026-01-15|
  definition result.last_or_only_instalment_due_date equals |2027-01-16|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $6,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Due_One_Day_Before:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Due_One_Day_Before:
  # u - 1 día: por debajo de la frontera tampoco procede el criterio de cobro.
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$6,000.00]
  # -- accrual_date: |2026-01-15|
  # -- last_or_only_instalment_due_date: |2027-01-14|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$6,000.00]
  definition result.accrual_date equals |2026-01-15|
  definition result.last_or_only_instalment_due_date equals |2027-01-14|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Month_End_Anniversary:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Month_End_Anniversary:
  # Devengo el último día de enero: el aniversario es |2027-01-31| y el vencimiento cae justo ahí,
  # así que no es superior al año. El cómputo se hace con Date.add_round_down (ADR 003 §2.2) y no
  # con + 1 year, que con el día 31 lanzaría ambiguous date computation.
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$6,000.00]
  # -- accrual_date: |2026-01-31|
  # -- last_or_only_instalment_due_date: |2027-01-31|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$6,000.00]
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-01-31|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Month_End_One_Day_After:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Month_End_One_Day_After:
  # Devengo el último día de junio y vencimiento un día después del aniversario: la operación es a
  # plazos y la renta imputable es la mitad exigible.
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$6,000.00]
  # -- accrual_date: |2026-06-30|
  # -- last_or_only_instalment_due_date: |2027-07-01|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$6,000.00]
  definition result.accrual_date equals |2026-06-30|
  definition result.last_or_only_instalment_due_date equals |2027-07-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $6,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Leap_Day_Anniversary:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Leap_Day_Anniversary:
  # Devengo el 29 de febrero de 2024: el aniversario es el 28 de febrero de 2025 (ADR 003 §2.2
  # recorta al último día del mes de vencimiento), y el vencimiento cae justo en él, así que no es
  # superior al año.
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$6,000.00]
  # -- accrual_date: |2024-02-29|
  # -- last_or_only_instalment_due_date: |2025-02-28|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$6,000.00]
  definition result.accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-02-28|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Leap_Day_One_Day_After:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Leap_Day_One_Day_After:
  # Un día después del aniversario recortado del 29 de febrero: la operación es a plazos y la renta
  # imputable es la cuarta parte cobrada.
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$3,000.00]
  # -- accrual_date: |2024-02-29|
  # -- last_or_only_instalment_due_date: |2025-03-01|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$3,000.00]
  definition result.accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-03-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $3,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Leap_Year_Between:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Leap_Year_Between:
  # Discriminador de la regla del aniversario frente a un conteo de 365 días: entre |2027-03-15| y
  # |2028-03-15| median 366 días reales (2028 es bisiesto) y, sin embargo, el período no es
  # «superior al año», porque el art. 11.4 se computa de fecha a fecha contra el aniversario
  # (ADR 003 §2.1). Una implementación que comparase «vencimiento − devengo > 365 días» daría true
  # aquí y false en el caso del aniversario exacto: se equivocaría en los dos extremos.
  # -- total_consideration: $10,000.00
  # -- collected_instalments: [$3,000.00]
  # -- accrual_date: |2027-03-15|
  # -- last_or_only_instalment_due_date: |2028-03-15| (= add_round_down(|2027-03-15|, 1 year))
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $10,000.00
  definition result.collected_instalments equals [$3,000.00]
  definition result.accrual_date equals |2027-03-15|
  definition result.last_or_only_instalment_due_date equals |2028-03-15|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $10,000.00
```

## 7. Operación a plazos: criterio del devengo, cobros parciales y contraprestación cero

El párrafo primero del art. 11.4 exceptúa «que la entidad decida aplicar el criterio del devengo»:
elegido el devengo, el criterio de cobro no procede aunque la operación dure más de un año, y los
cobros no alteran la renta imputable. El reparto por cobros se compone en `decimal` y se aplica una
sola vez (ADR 003 §3.c.1): con dos cobros y una contraprestación de $12,000.00, la parte imputable
son los $4,000.00 exigibles, no un porcentaje redondeado por tramos. La contraprestación de $0.00 es
el campo declarado en `zero_divisor_fields` del ticket: con renta nula la parte imputable es `$0.00`
sea cual sea el reparto, que es el único valor que ninguna lectura discute.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Accrual_Criterion_Chosen:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Accrual_Criterion_Chosen:
  # La operación dura más de dos años, pero la entidad decide aplicar el criterio del devengo (art.
  # 11.4, párrafo primero, y art. 11.1: «con independencia de la fecha de su pago o de su cobro»).
  # La renta imputable es la contraprestación entera y los cobros no la recortan.
  # -- total_consideration: $24,000.00
  # -- collected_instalments: [$6,000.00]
  # -- accrual_date: |2026-01-15|
  # -- last_or_only_instalment_due_date: |2028-01-15|
  # -- entity_applies_accrual_criterion: true
  definition result.total_consideration equals $24,000.00
  definition result.collected_instalments equals [$6,000.00]
  definition result.accrual_date equals |2026-01-15|
  definition result.last_or_only_instalment_due_date equals |2028-01-15|
  definition result.entity_applies_accrual_criterion equals true
  assertion result.deferral_applies = false
  assertion result.imputable_income = $24,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Two_Partial_Collections:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Two_Partial_Collections:
  # Dos cobros exigibles en el período: 4.000,00 ÷ 12.000,00 = 1/3 de la renta. El reparto se
  # compone en decimal y se aplica una sola vez, de modo que la parte imputable son los 4.000,00
  # cobrados (ADR 003 §3.c.1; nota de redondeo del ticket).
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$3,000.00; $1,000.00]
  # -- accrual_date: |2026-03-01|
  # -- last_or_only_instalment_due_date: |2028-03-01|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$3,000.00; $1,000.00]
  definition result.accrual_date equals |2026-03-01|
  definition result.last_or_only_instalment_due_date equals |2028-03-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $4,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_No_Collections:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_No_Collections:
  # Operación a plazos sin ningún cobro exigible en el período (lista vacía): no hay renta que
  # imputar y todo el beneficio queda pendiente de los cobros futuros.
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [] (ningún plazo exigible en el período)
  # -- accrual_date: |2026-03-01|
  # -- last_or_only_instalment_due_date: |2028-03-01|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals []
  definition result.accrual_date equals |2026-03-01|
  definition result.last_or_only_instalment_due_date equals |2028-03-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Singleton_Collection:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Singleton_Collection:
  # Un solo cobro exigible: 1.000,00 ÷ 8.000,00 = 0,125 de la renta, que es el mismo importe
  # cobrado.
  # -- total_consideration: $8,000.00
  # -- collected_instalments: [$1,000.00]
  # -- accrual_date: |2026-03-01|
  # -- last_or_only_instalment_due_date: |2028-03-01|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $8,000.00
  definition result.collected_instalments equals [$1,000.00]
  definition result.accrual_date equals |2026-03-01|
  definition result.last_or_only_instalment_due_date equals |2028-03-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $1,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Fully_Collected:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Fully_Collected:
  # Cobrada la contraprestación entera: el reparto vale 1 y la renta imputable es la totalidad.
  # -- total_consideration: $12,000.00
  # -- collected_instalments: [$12,000.00]
  # -- accrual_date: |2026-03-01|
  # -- last_or_only_instalment_due_date: |2028-03-01|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$12,000.00]
  definition result.accrual_date equals |2026-03-01|
  definition result.last_or_only_instalment_due_date equals |2028-03-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Zero_Consideration:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Zero_Consideration:
  # Contraprestación de $0.00 (campo de `zero_divisor_fields` del ticket): el reparto no está
  # definido, pero la renta entera es cero, así que la parte imputable es $0.00 sea cual sea el
  # valor del reparto. El scope tiene que blindar el divisor y no abortar.
  # -- total_consideration: $0.00
  # -- collected_instalments: [$0.00]
  # -- accrual_date: |2026-03-01|
  # -- last_or_only_instalment_due_date: |2028-03-01|
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $0.00
  definition result.collected_instalments equals [$0.00]
  definition result.accrual_date equals |2026-03-01|
  definition result.last_or_only_instalment_due_date equals |2028-03-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Deferred_Not_A_Deferred_Operation:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_IS_W4IS07_Deferred_Not_A_Deferred_Operation:
  # Venta con un plazo cómodo pero dentro del año y con un cobro parcial: no es operación a plazos
  # del art. 11.4 y rige el devengo del art. 11.1, de modo que la renta entera se imputa al período
  # aunque falte por cobrar. Control negativo del criterio de cobro.
  # -- total_consideration: $20,000.00
  # -- collected_instalments: [$5,000.00]
  # -- accrual_date: |2026-01-01|
  # -- last_or_only_instalment_due_date: |2026-12-31| (dentro del año)
  # -- entity_applies_accrual_criterion: false
  definition result.total_consideration equals $20,000.00
  definition result.collected_instalments equals [$5,000.00]
  definition result.accrual_date equals |2026-01-01|
  definition result.last_or_only_instalment_due_date equals |2026-12-31|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $20,000.00
```

## 8. Deterioro de los créditos no integrado (art. 11.4, párrafo cuarto)

El precepto excluye de la deducción el deterioro «respecto de aquel importe que no haya sido objeto
de integración en la base imponible … hasta que esta se realice». La frontera es donde el deterioro
queda íntegramente no integrado (`$0.00` deducible) y un céntimo antes (`$0.01`). Que la parte no
integrada exceda el deterioro es un dato fuera de dominio del llamador (ADR 003 §4.4) y no se
asevera.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS07_Impairment_Fully_Deductible:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Oracle_IS_W4IS07_Impairment_Fully_Deductible:
  # Todo el deterioro ya se había integrado en la base: no hay parte no integrada y la pérdida es
  # deducible entera.
  # -- impairment_loss_amount: $100,000.00 (art. 11.4, párrafo cuarto: deterioro de valor de los créditos)
  # -- income_not_yet_integrated: $0.00
  definition result.impairment_loss_amount equals $100,000.00
  definition result.income_not_yet_integrated equals $0.00
  assertion result.deductible_impairment_loss = $100,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Impairment_Partially_Not_Integrated:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Oracle_IS_W4IS07_Impairment_Partially_Not_Integrated:
  # 40.000,00 del deterioro corresponden a renta no integrada: la deducción se queda en la
  # diferencia.
  # -- impairment_loss_amount: $100,000.00
  # -- income_not_yet_integrated: $40,000.00
  definition result.impairment_loss_amount equals $100,000.00
  definition result.income_not_yet_integrated equals $40,000.00
  assertion result.deductible_impairment_loss = $60,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Impairment_Fully_Not_Integrated:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Oracle_IS_W4IS07_Impairment_Fully_Not_Integrated:
  # u: el deterioro entero corresponde a renta no integrada y no hay nada deducible «hasta que esta
  # se realice» (art. 11.4, párrafo cuarto). Control negativo del importe deducible.
  # -- impairment_loss_amount: $100,000.00
  # -- income_not_yet_integrated: $100,000.00
  definition result.impairment_loss_amount equals $100,000.00
  definition result.income_not_yet_integrated equals $100,000.00
  assertion result.deductible_impairment_loss = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Impairment_One_Cent_Deductible:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Oracle_IS_W4IS07_Impairment_One_Cent_Deductible:
  # u + 0,01 del deducible: queda un céntimo de deterioro integrado en la base y por tanto
  # deducible.
  # -- impairment_loss_amount: $100,000.00
  # -- income_not_yet_integrated: $99,999.99
  definition result.impairment_loss_amount equals $100,000.00
  definition result.income_not_yet_integrated equals $99,999.99
  assertion result.deductible_impairment_loss = $0.01

#[test]
declaration scope Test_Oracle_IS_W4IS07_Impairment_Zero_Loss:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Oracle_IS_W4IS07_Impairment_Zero_Loss:
  # Sin deterioro no hay nada que deducir ni que diferir: los dos lados en $0.00.
  # -- impairment_loss_amount: $0.00
  # -- income_not_yet_integrated: $0.00
  definition result.impairment_loss_amount equals $0.00
  definition result.income_not_yet_integrated equals $0.00
  assertion result.deductible_impairment_loss = $0.00
```

## 9. Inscripción contable y reversión (arts. 11.3.1.º, 11.5 y 11.6)

Las cuatro combinaciones de los dos booleanos del art. 11.3.1.º —contabilizado y amortizable
libremente o de forma acelerada— agotan el supuesto: sin registro contable y sin la excepción, el
gasto no es deducible. Las dos polaridades de la reversión prueban la asimetría de los arts. 11.5 y
11.6. Las dos remuneraciones atrasadas prueban lo que la interfaz puede expresar del art. 11.1: la
devengada y no contabilizada no se deduce, la contabilizada se deduce aunque se pague más tarde.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS07_Accounting_Recorded_No_Exception:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Accounting_Recorded_No_Exception:
  # Gasto contabilizado en la cuenta de pérdidas y ganancias: deducible entero (el art. 11.3.1.º
  # impone el requisito, no lo limita).
  # -- expense_amount: $10,000.00
  # -- expense_recorded_in_profit_and_loss_account: true
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $0.00 (sin reversión en el período)
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $10,000.00
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $10,000.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Accounting_Not_Recorded_No_Exception:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Accounting_Not_Recorded_No_Exception:
  # Gasto no imputado contablemente y sin la excepción de la amortización libre o acelerada: no es
  # fiscalmente deducible (art. 11.3.1.º, párrafo primero). Control negativo del requisito de
  # registro.
  # -- expense_amount: $10,000.00
  # -- expense_recorded_in_profit_and_loss_account: false
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $0.00
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $10,000.00
  definition result.expense_recorded_in_profit_and_loss_account equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $0.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Accounting_Not_Recorded_Free_Depreciation:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Accounting_Not_Recorded_Free_Depreciation:
  # La excepción del art. 11.3.1.º: «a excepción de lo previsto en esta Ley respecto de los
  # elementos patrimoniales que puedan amortizarse libremente o de forma acelerada». Sin registro
  # contable, el gasto es deducible por esta vía.
  # -- expense_amount: $10,000.00
  # -- expense_recorded_in_profit_and_loss_account: false
  # -- freely_or_accelerated_depreciable_asset: true
  # -- reversal_amount: $0.00
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $10,000.00
  definition result.expense_recorded_in_profit_and_loss_account equals false
  definition result.freely_or_accelerated_depreciable_asset equals true
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $10,000.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Accounting_Recorded_Free_Depreciation:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Accounting_Recorded_Free_Depreciation:
  # Las dos vías a la vez: el gasto está contabilizado y además es amortizable libremente. El
  # alcance del art. 11.3.1.º es una excepción al requisito y no un supuesto alternativo que excluya
  # al otro, así que la concurrencia no crea conflicto y la consecuencia es la misma.
  # -- expense_amount: $10,000.00
  # -- expense_recorded_in_profit_and_loss_account: true
  # -- freely_or_accelerated_depreciable_asset: true
  # -- reversal_amount: $0.00
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $10,000.00
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals true
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $10,000.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Remuneration_Accrued_Not_Recorded:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Remuneration_Accrued_Not_Recorded:
  # Remuneración atrasada: devengada en el período (art. 11.1) y no imputada contablemente. Sin
  # registro contable y sin la excepción del art. 11.3.1.º no hay gasto deducible, y el pago
  # posterior no cambia el resultado del período.
  # -- expense_amount: $4,500.00 (salarios devengados y pendientes de registrar)
  # -- expense_recorded_in_profit_and_loss_account: false
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $0.00
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $4,500.00
  definition result.expense_recorded_in_profit_and_loss_account equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $0.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Remuneration_Recorded_After_Accrual:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Remuneration_Recorded_After_Accrual:
  # La misma remuneración atrasada, ya imputada contablemente: es deducible con independencia de la
  # fecha de su pago (art. 11.1 y art. 11.3.1.º, párrafo primero). El párrafo segundo del art.
  # 11.3.1.º —gasto contabilizado en un período posterior al del devengo— no es expresable con esta
  # interfaz y no se asevera aquí (duda D-4 del cierre).
  # -- expense_amount: $4,500.00
  # -- expense_recorded_in_profit_and_loss_account: true
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $0.00
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $4,500.00
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $4,500.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Reversal_Of_Non_Deductible_Expense:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Reversal_Of_Non_Deductible_Expense:
  # Art. 11.5: «No se integrará en la base imponible la reversión de gastos que no hayan sido
  # fiscalmente deducibles». Control negativo de la integración de la reversión.
  # -- expense_amount: $0.00
  # -- expense_recorded_in_profit_and_loss_account: true
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $7,000.00
  # -- reversal_of_non_deductible_expense: true
  definition result.expense_amount equals $0.00
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $7,000.00
  definition result.reversal_of_non_deductible_expense equals true
  assertion result.deductible_expense = $0.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Reversal_Of_Deductible_Impairment:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Reversal_Of_Deductible_Impairment:
  # Art. 11.6: la reversión de un deterioro que fue fiscalmente deducible se imputa en el período
  # en que se produce. La misma cantidad del caso anterior, con el hecho cambiado, se integra.
  # -- expense_amount: $0.00
  # -- expense_recorded_in_profit_and_loss_account: true
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $7,000.00
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $0.00
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $7,000.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $0.00
  assertion result.imputable_reversal_income = $7,000.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Reversal_One_Cent:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Reversal_One_Cent:
  # La frontera del $0 por arriba: una reversión de un céntimo se integra entera (art. 11.6).
  # -- expense_amount: $0.00
  # -- expense_recorded_in_profit_and_loss_account: true
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $0.01
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $0.00
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.01
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $0.00
  assertion result.imputable_reversal_income = $0.01

#[test]
declaration scope Test_Oracle_IS_W4IS07_Accounting_Negative_Expense:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Accounting_Negative_Expense:
  # Un gasto con signo negativo es la reversión de un gasto dotado en un período anterior. La
  # satisfacción del requisito de registro no cambia el signo: un gasto y un componente de la base
  # conservan su signo (ADR 003 §4.1 y ADR 023 §2.2), y el art. 11.3.1.º no contiene ninguna
  # cláusula de no negatividad.
  # -- expense_amount: -$1,234.56
  # -- expense_recorded_in_profit_and_loss_account: true
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $0.00
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals -$1,234.56
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = -$1,234.56
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Oracle_IS_W4IS07_Accounting_Zero_Expense:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_IS_W4IS07_Accounting_Zero_Expense:
  # Gasto nulo y no contabilizado: el requisito del art. 11.3.1.º se cumple sobre cero y no hay
  # nada que deducir. Frontera del $0 por el lado del gasto.
  # -- expense_amount: $0.00
  # -- expense_recorded_in_profit_and_loss_account: false
  # -- freely_or_accelerated_depreciable_asset: false
  # -- reversal_amount: $0.00
  # -- reversal_of_non_deductible_expense: false
  definition result.expense_amount equals $0.00
  definition result.expense_recorded_in_profit_and_loss_account equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $0.00
  assertion result.imputable_reversal_income = $0.00
```

## 10. Cobertura de umbrales, clases de entrada y lo que no se puede probar aquí

**Umbrales del ticket.** `$0` se prueba en `-$0.01`, `$0.00` y `$0.01` en la base (§4), en la
compensación (§5), en el deterioro no integrado (§8) y en el gasto y la reversión (§9). Para un
umbral de cero, `check_boundaries.py` pide `$0.00` y `$0.01` porque el punto inferior sería un
importe negativo; aquí se añade ese punto negativo —`-$0.01`— porque es el que distingue una base
con signo de una base acotada. El umbral de «1 año» no es un importe: se prueba en el aniversario
exacto, un día antes y un día después (§6), con el fin de mes, el 29 de febrero y un año
bisiesto de por medio (366 días reales que no superan el año).

**Clases de entrada del ticket.** `negative_money`: `-$0.01`, `-$1,000.00`, `-$12,000.00` y
`-$10,000.01` en §4; `-$1,234.56` en §9. `boundary_dates`: |2026-01-31|, |2026-06-30|,
|2026-12-31|, |2024-02-29| y |2025-02-28| en §6 y §7. `empty_and_singleton_list`: la lista vacía de
§4 y §7, la de un solo elemento de §4, §7, §8 y §9, y las de dos y tres elementos de §4 y §7.
`zero_divisor`: `total_consideration` en `$0.00` en §7, sobre el campo que el ticket declara en
`zero_divisor_fields`, y `$0.00` en `impairment_loss_amount` y en `income_not_yet_integrated` en §8.

**Lo que no se puede aseverar con esta interfaz.**

- **Compensación que excede la renta previa.** El art. 26.1 compensa «con las rentas positivas»,
  de modo que el llamador no puede entregar más que la base previa positiva (ADR 025 §2.1). Un
  `prior_period_loss_offset` mayor es un dato fuera de dominio (ADR 003 §4.4) y este fichero no le
  inventa un resultado: la frontera aseverada es el agotamiento de la renta (§5).
- **Parte no integrada mayor que el deterioro.** El párrafo cuarto del art. 11.4 excluye «aquel
  importe» del deterioro; una parte no integrada superior es un dato fuera de dominio y no se
  asevera (§8).
- **Los `internal` de la spec** (`income_before_loss_offset`, `deferred_price_period_exceeds_one_year`
  y `collected_share`) no se leen desde un test de Catala: se prueban por sus consecuencias en las
  salidas.
- **Párrafo tercero del art. 11.4** (endoso, descuento o cobro anticipado): la renta pendiente se
  entiende obtenida en el momento del endoso, descuento o cobro anticipado, y la interfaz no recibe
  la fecha de cada cobro ni el hecho del endoso o del descuento. No se asevera (duda D-2).
- **Párrafo segundo del art. 11.3.1.º** (gasto contabilizado en un período posterior y la condición
  «siempre que de ello no se derive una tributación inferior»): la interfaz solo recibe el hecho del
  registro en el período, no el desfase entre devengo y registro ni la comparación de cuotas. Lo que
  sí se prueba es lo que el párrafo primero impone a una remuneración atrasada (§9; duda D-4).

**Errores que esta red evita.** Un `clerk test` sobre este fichero no puede dar «0 fallos sobre cero
casos»: los cuarenta y dos escenarios llevan el atributo exacto `#[test]` dentro de un bloque
`catala`. Ningún `money` del fichero lleva tres decimales ni el literal `€`, y ningún importe legal
se encadena: las únicas operaciones compuestas (el reparto de la operación a plazos y la resta del
deterioro) se resuelven con una sola conversión a `money` (ADR 003 §3.c.1).

## 11. Las dudas del cierre

Este fichero no reabre ninguna decisión del ADR 011, del ADR 023 ni del ADR 025; documenta las
lecturas que aplica y las que no puede probar. El detalle y la severidad están en
`docs/ticket_reports/W4-IS-07__oracle.json`.

- **D-1 (media, sin ADR).** La única magnitud de renta de la interfaz es `total_consideration`, de
  modo que el reparto del art. 11.4 se aplica a la contraprestación. Si la renta fiscal de la
  operación fuese un margen (precio menos coste) y no el precio, la interfaz no lo puede expresar:
  haría falta una entrada de renta propia. Las aserciones de §7 valen para el contrato congelado.
- **D-2 (media, sin ADR).** El párrafo tercero del art. 11.4 (endoso, descuento o cobro anticipado)
  no tiene entrada: no hay fecha por cobro ni hecho de endoso, así que la aceleración de la renta
  pendiente no es expresable.
- **D-3 (baja, resuelta por el criterio del ADR 023 §6).** `collected_share` está congelado como
  `decimal` y el ADR 003 §3.e.4 pide `optional` con `Absent` cuando el denominador puede ser cero.
  La duda no necesita ADR nuevo: el ADR 023 §6 ya fijó, para el art. 14.9, que la regla del
  `optional` protege el **tipo** que el `scope` publica como afirmación sobre el gravamen, que aquí
  la proporción es `internal` y que la salida es un importe —que sin denominador vale `$0.00`—, no
  un tipo. Con `total_consideration` en `$0.00` converge además la aritmética: la renta entera es
  cero. Lo único que se exige al módulo es blindar el divisor y no abortar (§7).
- **D-4 (media, sin ADR).** El párrafo segundo del art. 11.3.1.º no es expresable: el desfase entre
  el devengo y la imputación contable y la condición «siempre que de ello no se derive una
  tributación inferior» exigen dos hechos que la interfaz no recibe. Es el límite de las
  remuneraciones atrasadas que este fichero documenta en §9.
- **D-5 (baja, sin ADR).** El art. 28 no tiene apartados y no contiene regla de justificación del
  gasto (ADR 011 §3): la fecha del devengo entra por `accrual_date` y la prueba del gasto es un
  hecho del llamador. El art. 28 se cita, no se calcula.
- **D-6 (baja, sin ADR).** El art. 11.6 contiene una segunda regla —las pérdidas por transmisión de
  elementos readquiridos— que la interfaz no recoge: `imputable_reversal_income` modela la
  reversión de un deterioro o corrección de valor, no la transmisión.
- **D-7 (baja, sin ADR).** El signo de un gasto negativo en `deductible_expense` (§9,
  `Accounting_Negative_Expense`) se asevera por el ADR 003 §4.1 y el ADR 023 §2, no por una cláusula
  del art. 11.3.1.º, que no contiene ninguna. Si el módulo acota en `$0`, el hallazgo se escala: la
  lectura de este fichero es la conservación del signo del componente de la base.
- **D-8 (baja, sin ADR).** Los rangos `source_lines` del ticket para el art. 11.4 y para los
  apartados 11.5 y 11.6 van dos líneas por delante del fichero fijado. Las citas de este fichero se
  han comprobado con `grep -n` sobre `sources/lis_27_2014/2026/BOE-A-2014-12328.md` y son las de
  los apartados 402, 406, 408, 414, 416, 418, 420, 422 y 424.
- **D-9 (media, sin ADR).** `deferral_applies` se publica como «procede el criterio de cobro del
  art. 11.4», de modo que es `false` cuando la entidad decide aplicar el criterio del devengo
  aunque la operación cumpla el plazo del párrafo segundo. La lectura alternativa —publicar la
  calificación de la operación (que sí es a plazos) y dejar el cambio solo en `imputable_income`—
  daría `true` en ese caso: el texto no nombra la salida y la interfaz congelada no la define. Se
  asevera la primera lectura porque es la que da sentido al nombre y al párrafo primero, que
  exceptúa el criterio de cobro «excepto que la entidad decida aplicar el criterio del devengo».
  Con `collected_instalments` vacía o la contraprestación en `$0.00` el párrafo segundo tampoco
  decide la calificación —la exigibilidad se mide sobre el calendario contractual, que sí llega por
  `last_or_only_instalment_due_date`, y el apartado no la condiciona al importe ni a que ya haya
  vencido algo—, y este fichero asevera `true` en esos dos supuestos.
- **D-10 (media, sin ADR).** El campo se llama `collected_instalments` y el art. 11.4 imputa la
  renta «a medida que sean exigibles los correspondientes cobros»: si el módulo lo leyese como caja
  efectivamente recibida, un plazo vencido e impagado al cierre no se integraría, contra el texto.
  La interfaz no distingue «exigible e impagado» de «aún no vencido», así que los casos de §6 y §7
  solo son válidos bajo la lectura «exigible» —la del precepto— y el supuesto del plazo vencido e
  impagado no se asevera.
