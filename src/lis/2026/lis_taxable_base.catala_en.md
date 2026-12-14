> Module Lis_taxable_base
> Using Fiscal_types

# W4-IS-07 — Ley 27/2014 (LIS) — Artículos 10 y 11: base imponible e imputación temporal

Texto literal copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (norma
`LIS_27_2014` del `sources/MANIFEST.json`: `BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, líneas 390 a 398 para los cuatro apartados del
art. 10, líneas 400 a 424 para los apartados 1 a 6 del art. 11 y línea 1538 para el art. 28, que
solo se cita). El art. 26.1 entra como contrato de `prior_period_loss_offset` y no se transcribe:
su cálculo es del módulo `Lis_loss_offset` (W4-IS-05).

El ticket modela la base imponible de la estimación directa (art. 10.1 y 10.3) y los apartados del
art. 11 que deciden cuándo un gasto o un ingreso entra en la base (11.3.1.º, 11.4, 11.5 y 11.6), en
cuatro *scopes* que no se llaman entre sí salvo por el contrato congelado: `LisTaxableBase` recibe
las correcciones ya agregadas y la compensación de `LisLossOffset`; `LisDeferredPriceOperation`
decide si la renta de una operación a plazos se imputa por cobros y qué parte corresponde;
`LisDeferredInstalmentCreditImpairment` recorta el deterioro de los créditos aplazados; y
`LisAccountingImputation` resuelve la inscripción contable y la reversión.

Decisiones de modelado que la letra de los artículos no cierra sola y que se aplican aquí:

1. **La base imponible es una suma y una resta de importes legales.** El art. 10.3 dice que la base
   «se calculará, corrigiendo … el resultado contable»: el resultado contable entra del llamador
   (art. 10.3 remite al Código de Comercio, que no está fijado en `sources/`), las correcciones
   entran como lista `LisTaxAdjustment` con el signo que les da el precepto que las produce y la
   compensación entra del módulo del art. 26. Las tres operaciones son sumas de `money`, que son
   exactas y no redondean (ADR 003 §3.c.3): la única conversión es la del resultado de la lista.
2. **La base imponible se conserva negativa y no se acota en `$0`.** El art. 10.1 no autoriza a
   acotarla y el art. 26.1 habla de «bases imponibles negativas de períodos impositivos
   anteriores», que solo existen si la base del período puede serlo (ADR 003 §4.1). El signo se ve:
   una base de `-$82,000.00` es una base negativa del período, no un error.
3. **La compensación no se recalcula aquí.** El art. 10.1 minora la renta «por la compensación de
   bases imponibles negativas de períodos impositivos anteriores» y ese importe lo publica
   `LisLossOffset.applied_loss_offset` (W4-IS-05), que es quien aplica el límite del 70 por ciento,
   el del millón de euros, el prorrateo del art. 26.2 y el suelo de `$0`. Este módulo solo resta.
   Duplicar el límite aquí lo aplicaría dos veces.
4. **`prior_period_loss_offset` es una precondición del llamador** (ADR 003 §4.4): su contrato es
   «lo que publica `LisLossOffset.applied_loss_offset`», un importe no negativo. Un valor
   negativo de entrada es un dato fuera de dominio y el *scope* no lo corrige: convertirlo en `$0`
   escondería un error de quien llama y restar un importe negativo sumaría una compensación que
   ningún precepto autoriza.
5. **Los métodos de estimación objetiva e indirecta quedan fuera** (art. 10.2 y 10.4). El módulo
   modela la estimación directa del art. 10.3, que es el método general; los signos, índices o
   módulos del art. 10.4 no están fijados en el texto como tablas y su desarrollo reglamentario no
   está en `sources/`.
6. **El único requisito de registro que impone el texto fijado es el art. 11.3.1.º** («No serán
   fiscalmente deducibles los gastos que no se hayan imputado contablemente en la cuenta de
   pérdidas y ganancias o en una cuenta de reservas …, a excepción de lo previsto en esta Ley
   respecto de los elementos patrimoniales que puedan amortizarse libremente o de forma
   acelerada»). Se modela con las dos condiciones del precepto y sin añadir ninguna otra: la
   exigencia de prueba es un hecho probatorio del llamador y la regla que la regula (art. 106.4 de
   la Ley 58/2003) no está fijada en `sources/` (ADR 011 §3).
7. **El gasto no imputado y el activo amortizable libre o acelerado se encadenan como regla general
   y excepciones**, en el orden del precepto: la regla general es que el gasto no imputado no es
   deducible, la primera excepción son los elementos que pueden amortizarse libremente o de forma
   acelerada y la segunda es el gasto sí imputado contablemente (ADR 003 §4.3, AGENTS.md §1.2: el
   encadenamiento evita que dos supuestos concurrentes levanten `Conflict`).
8. **El corte del año del art. 11.4 se computa con `Date.add_round_down` y comparación estricta.**
   «siempre que el período transcurrido entre el devengo y el vencimiento del último o único plazo
   sea superior al año» es `vencimiento > add_round_down(devengo, 1 año)` (ADR 003 §2.1), no una
   suma de meses: un devengo el 31 de enero vence el 31 de enero del año siguiente y no hay
   `ambiguous date computation`, y el 29 de febrero se recorta al 28 (ADR 003 §2.2).
9. **La excepción del criterio del devengo es una excepción del precepto, no una condición
   negativa.** «excepto que la entidad decida aplicar el criterio del devengo» se modela como una
   regla de mayor prioridad que la regla general del criterio de cobro (ADR 003 §4.3), de modo que
   `deferral_applies` publica la procedencia del criterio de cobro y la entidad que opta por el
   devengo lo desactiva.
10. **La renta imputable se compone en `decimal` y se aplica una sola vez a la renta.** «las rentas
    se entenderán obtenidas proporcionalmente a medida que sean exigibles los correspondientes
    cobros» es la proporción entre los cobros exigibles y la contraprestación total, y esa
    proporción se aplica a la renta con un único redondeo al céntimo (ADR 003 §3.c.1 y §3.d). Los
    cobros son los **exigibles**, no los cobrados: el precepto dice «a medida que sean exigibles
    los correspondientes cobros», de modo que la entrada es la lista de cobros ya exigibles en el
    período y no la de cobros ya percibidos. La distinción es la misma del art. 11.1 («con
    independencia de la fecha de su pago o de su cobro»): ingreso no es cobro.
11. **Cuando la entidad aplica el criterio del devengo —o cuando la operación no es a plazos porque
    el período no supera el año— la renta imputable al período es la contraprestación íntegra**,
    porque fuera del criterio de cobro rige el devengo del art. 11.1 y la renta se entiende
    obtenida en el período en que se devenga. `imputable_income` publica la renta imputable al
    período, no la parte aplazada ni el saldo pendiente.
12. **El divisor cero del ticket es `total_consideration`.** La proporción divide por la
    contraprestación total, así que la definición de `collected_share` la acota: con
    `total_consideration` de `$0.00` la proporción es `0.0` y no se divide, porque una operación
    sin contraprestación no tiene renta que imputar y el resultado (`$0.00`) es el mismo sin
    inventar una proporción. Un importe negativo o unos cobros que superen la contraprestación son
    datos fuera de dominio del llamador (ADR 003 §4.4) y no se corrigen. La lectura del ADR 003
    §3.e.4 —devolver `optional of …` con `Absent` en lugar de un cero— no está disponible aquí: la
    `catala-metadata` congelada tipa `collected_share` como `decimal` e `imputable_income` como
    `money`, ninguno opcional, y con contraprestación cero la renta imputable es `$0.00` en las dos
    ramas del criterio, de modo que el `0.0` no afirma ningún gravamen. Adoptarla exige recongelar
    el tipo, y eso es del Planner.
13. **El deterioro de los créditos aplazados se recorta, no se reparte.** El párrafo cuarto del
    art. 11.4 dice que «No resultará fiscalmente deducible el deterioro de valor de los créditos
    respecto de aquel importe que no haya sido objeto de integración en la base imponible … hasta
    que esta se realice»: la parte deducible es el exceso del deterioro sobre la renta no integrada
    y el suelo de `$0` impide que el supuesto se convierta en una deducción negativa (ADR 003
    §4.1). El deterioro se integra cuando la renta se integra, y ese momento no es de este *scope*.
14. **Las dos reversiones del art. 11 tienen signo distinto y no se compensan entre sí.** El
    art. 11.5 excluye de la base «la reversión de gastos que no hayan sido fiscalmente deducibles»
    y el art. 11.6 imputa al período «la reversión de un deterioro o corrección de valor que haya
    sido fiscalmente deducible». El *scope* publica un solo importe, el integrable, y deja en `$0`
    el de la reversión no deducible; el gasto no deducible que la genera no se toca aquí.
15. **Fuera y documentado en el ADR 011:** art. 11.2 (criterios de imputación excepcionales,
    sujetos a aprobación administrativa), art. 11.3.2.º (cargos y abonos a reservas por cambios de
    criterio contable), art. 11.7 (eliminación de provisiones, que pertenece al módulo del
    art. 13), art. 11.8 (seguros de vida con riesgo de inversión), arts. 11.9 y 11.10 (rentas
    negativas intragrupo), art. 11.12 (límite del 70 por ciento de las dotaciones con activos por
    impuesto diferido) y art. 11.13 (quitas y esperas concursales).
16. **El devengo no se recalcula: se cita.** El art. 28 tiene un solo párrafo —«El impuesto se
    devengará el último día del período impositivo»— y no existe un art. 28.2 (ADR 011 §3). La
    fecha de devengo entra como `accrual_date` del llamador, que es la que el contrato congelado
    fija para el cómputo del art. 11.4, y el *scope* no la vuelve a declarar (ADR 003 §2.4).

Supuestos del art. 11 que el contrato congelado **no** puede expresar (gap para el Planner y el
ADR, sin cambio unilateral de la `catala-metadata`):

- **Precio aplazado sobre deuda remuneratoria.** El art. 11.4 llama «rentas» a lo que se imputa
  proporcionalmente a los cobros exigibles, y el texto fijado no dice cómo se separa, dentro de un
  precio aplazado que devenga intereses, la parte que es precio de la parte que es componente
  financiero. El contrato solo trae `total_consideration` (nominal) y `collected_instalments`, de
  modo que la proporción se aplica al nominal íntegro y la renta imputable queda sobrestimada en
  el componente financiero, que además se devenga por el paso del tiempo y no por el cobro
  (art. 11.1). Expresarlo exige una entrada nueva —el componente financiero implícito de los
  plazos, o el valor actual de la contraprestación— y una decisión de Planner sobre si la renta
  del art. 11.4 se entrega ya neta o se reparte aquí. No se implementa: inventar el reparto sería
  añadir una regla que el texto fijado no tiene (`AGENTS.md` §1.1).
- **Endoso, descuento o cobro anticipado (art. 11.4, párrafo tercero).** «se entenderá obtenida, en
  dicho momento, la renta pendiente de imputación» exige un hecho —la fecha del endoso, del
  descuento o del cobro anticipado— que el contrato no tiene: `collected_instalments` es una lista
  de importes sin fecha y no distingue el cobro anticipado del exigible. Propuesta para el ADR:
  una entrada `early_collection_date` opcional (o un *scope* propio de la operación) que fuerce la
  imputación del saldo pendiente en esa fecha.
- **La renta no es la contraprestación.** El párrafo primero habla de «las rentas» de la operación y
  el contrato no recibe esa renta: el *scope* usa `total_consideration` como renta, de modo que
  cuando la contraprestación incluye partidas que no son renta del período —el componente financiero
  del apartado anterior es el caso más claro— la igualdad falla. Sobre deuda remuneratoria, además,
  el nombre `collected_instalments` describe cobros cuando el precepto dice «exigibles»: el contrato
  del campo declara que el llamador solo entrega importes ya exigibles, y esa precondición hay que
  respetarla porque la lista no lleva fechas de vencimiento. Expresarlo con una renta propia y con
  cobros fechados exige recongelar el contrato; aquí solo queda escrito.
- **Gastos e ingresos imputados contablemente en un período posterior (art. 11.3.1.º, párrafo
  segundo).** El precepto reenvía al período de la imputación contable «siempre que de ello no se
  derive una tributación inferior»; el contrato solo distingue «imputado» de «no imputado» y no
  lleva ni el período de la imputación contable ni el juicio de tributación inferior, que es una
  comparación entre dos liquidaciones. Se cita y no se modela.
- **Criterios de imputación excepcionales (art. 11.2).** Su eficacia fiscal está supeditada a la
  aprobación de la Administración tributaria, que no es un dato del contribuyente (ADR 011 §3).

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/sociedades.json`,
ticket `W4-IS-07`, huella `470699b87edb8971dbe8c7c90c0e683d5ea1113d9f11b43b9affd15c3423ff97`). No
se modifica sin pasar por el Planner.

```catala-metadata
declaration structure LisTaxAdjustment:
  # Art. 10.3: corrección del resultado contable por aplicación de los preceptos de esta Ley, con
  # el signo que resulte (positiva si aumenta la base imponible, negativa si la disminuye).
  data adjustment_amount content money

declaration scope LisTaxableBase:
  # Art. 10.1 y 10.3: la base imponible es la renta obtenida en el período minorada por la
  # compensación de bases imponibles negativas de períodos anteriores.
  input accounting_result content money
  input tax_adjustments content list of LisTaxAdjustment
  input prior_period_loss_offset content money
  internal income_before_loss_offset content money
  output taxable_base content money

declaration scope LisDeferredPriceOperation:
  # Art. 11.4: operaciones a plazos o con precio aplazado.
  input total_consideration content money
  input collected_instalments content list of money
  input accrual_date content date
  input last_or_only_instalment_due_date content date
  input entity_applies_accrual_criterion content boolean
  internal deferred_price_period_exceeds_one_year content boolean
  internal collected_share content decimal
  output deferral_applies content boolean
  output imputable_income content money

declaration scope LisDeferredInstalmentCreditImpairment:
  # Art. 11.4, párrafo cuarto: el deterioro de los créditos no es deducible en la parte no
  # integrada en la base imponible por aplicación del criterio de cobro.
  input impairment_loss_amount content money
  input income_not_yet_integrated content money
  output deductible_impairment_loss content money

declaration scope LisAccountingImputation:
  # Art. 11.3.1.º, 11.5 y 11.6: inscripción contable de ingresos y gastos y reversión de gastos y
  # deterioros.
  input expense_amount content money
  input expense_recorded_in_profit_and_loss_account content boolean
  input freely_or_accelerated_depreciable_asset content boolean
  input reversal_amount content money
  input reversal_of_non_deductible_expense content boolean
  output deductible_expense content money
  output imputable_reversal_income content money
```

## Artículo 10. Concepto y determinación de la base imponible

###### Artículo 10. Concepto y determinación de la base imponible.

1\. La base imponible estará constituida por el importe de la renta obtenida en el período impositivo minorada por la compensación de bases imponibles negativas de períodos impositivos anteriores.

2\. La base imponible se determinará por el método de estimación directa, por el de estimación objetiva cuando esta Ley determine su aplicación y, subsidiariamente, por el de estimación indirecta, de conformidad con lo dispuesto en la Ley 58/2003, de 17 de diciembre, General Tributaria.

3\. En el método de estimación directa, la base imponible se calculará, corrigiendo, mediante la aplicación de los preceptos establecidos en esta Ley, el resultado contable determinado de acuerdo con las normas previstas en el Código de Comercio, en las demás leyes relativas a dicha determinación y en las disposiciones que se dicten en desarrollo de las citadas normas.

4\. En el método de estimación objetiva la base imponible se podrá determinar total o parcialmente mediante la aplicación de los signos, índices o módulos a los sectores de actividad que determine esta Ley.

El apartado uno fija la magnitud —la renta del período minorada por la compensación— y el tres
el método con el que se calcula: corregir el resultado contable con los preceptos de la Ley. Los
apartados dos y cuatro son los métodos de estimación objetiva e indirecta, que quedan fuera del
modelo (nota 5).

## Artículo 11. Imputación temporal. Inscripción contable de ingresos y gastos

###### Artículo 11. Imputación temporal. Inscripción contable de ingresos y gastos.

1\. Los ingresos y gastos derivados de las transacciones o hechos económicos se imputarán al período impositivo en que se produzca su devengo, con arreglo a la normativa contable, con independencia de la fecha de su pago o de su cobro, respetando la debida correlación entre unos y otros.

2\. La eficacia fiscal de los criterios de imputación temporal de ingresos y gastos, distintos de los previstos en el apartado anterior, utilizados excepcionalmente por el contribuyente para conseguir la imagen fiel del patrimonio, de la situación financiera y de los resultados, de acuerdo con lo previsto en los artículos 34.4 y 38.i) del Código de Comercio, estará supeditada a la aprobación por la Administración tributaria, en la forma que reglamentariamente se determine.

3\. 1.º No serán fiscalmente deducibles los gastos que no se hayan imputado contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas si así lo establece una norma legal o reglamentaria, a excepción de lo previsto en esta Ley respecto de los elementos patrimoniales que puedan amortizarse libremente o de forma acelerada.

Los ingresos y los gastos imputados contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas en un período impositivo distinto de aquel en el que proceda su imputación temporal, según lo previsto en los apartados anteriores, se imputarán en el período impositivo que corresponda de acuerdo con lo establecido en dichos apartados. No obstante, tratándose de gastos imputados contablemente en dichas cuentas en un período impositivo posterior a aquel en el que proceda su imputación temporal o de ingresos imputados en las mismas en un período impositivo anterior, la imputación temporal de unos y otros se efectuará en el período impositivo en el que se haya realizado la imputación contable, siempre que de ello no se derive una tributación inferior a la que hubiere correspondido por aplicación de las normas de imputación temporal prevista en los apartados anteriores.

2.º Los cargos o abonos a partidas de reservas, registrados como consecuencia de cambios de criterios contables, se integrarán en la base imponible del período impositivo en que los mismos se realicen.

No obstante, no se integrarán en la base imponible los referidos cargos y abonos a reservas que estén relacionados con ingresos o gastos, respectivamente, devengados y contabilizados de acuerdo con los criterios contables existentes en los períodos impositivos anteriores, siempre que se hubiesen integrado en la base imponible de dichos períodos. Tampoco se integrarán en la base imponible esos gastos e ingresos contabilizados de nuevo con ocasión de su devengo, de acuerdo con el cambio de criterio contable.

4\. En el caso de operaciones a plazos o con precio aplazado, las rentas se entenderán obtenidas proporcionalmente a medida que sean exigibles los correspondientes cobros, excepto que la entidad decida aplicar el criterio del devengo.

Se considerarán operaciones a plazos o con precio aplazado, aquellas cuya contraprestación sea exigible, total o parcialmente, mediante pagos sucesivos o mediante un solo pago, siempre que el período transcurrido entre el devengo y el vencimiento del último o único plazo sea superior al año.

En caso de producirse el endoso, descuento o cobro anticipado de los importes aplazados, se entenderá obtenida, en dicho momento, la renta pendiente de imputación.

No resultará fiscalmente deducible el deterioro de valor de los créditos respecto de aquel importe que no haya sido objeto de integración en la base imponible por aplicación del criterio establecido en este apartado, hasta que esta se realice.

5\. No se integrará en la base imponible la reversión de gastos que no hayan sido fiscalmente deducibles.

6\. La reversión de un deterioro o corrección de valor que haya sido fiscalmente deducible, se imputará en la base imponible del período impositivo en el que se haya producido dicha reversión, sea en la entidad que practicó la corrección o en otra vinculada con ella. La misma regla se aplicará en el supuesto de pérdidas derivadas de la transmisión de elementos patrimoniales que hubieren sido nuevamente adquiridos.

El apartado uno fija el devengo y el tres la inscripción contable; el cuatro, las operaciones a
plazos o con precio aplazado con su excepción del devengo, el corte del año, el endoso o descuento y
el deterioro de los créditos aplazados; y los apartados cinco y seis, la reversión de los gastos no
deducibles y la de los deterioros deducibles. El apartado dos (criterios excepcionales sujetos a
aprobación) y el ordinal 2.º del apartado tres (cambios de criterio contable) se transcriben y no se
modelan (nota 15); los apartados 7 a 13 se citan y no se copian.

### Modelo del art. 10.1 y 10.3: `LisTaxableBase`

El resultado contable y las correcciones entran del llamador, porque el art. 10.3 remite al Código
de Comercio y a las correcciones que publican los módulos de los arts. 12 a 18 (W4-IS-01 a
W4-IS-04), y la compensación la publica `LisLossOffset` (W4-IS-05). El *scope* suma, resta y
conserva el signo (notas 1 a 4): no acota en `$0` ni recalcula el límite del art. 26.

```catala
scope LisTaxableBase:
  # Contrato del llamador (art. 10.3): «el resultado contable determinado de acuerdo con las
  # normas previstas en el Código de Comercio, en las demás leyes relativas a dicha determinación y
  # en las disposiciones que se dicten en desarrollo de las citadas normas». Es el resultado del
  # ejercicio antes de las correcciones fiscales; el Código de Comercio no está fijado en
  # `sources/` y por eso entra como dato, no se calcula (nota 1).
  # -- accounting_result: resultado contable del período, con su signo.
  # Contrato del llamador (art. 10.3): «corrigiendo, mediante la aplicación de los preceptos
  # establecidos en esta Ley, el resultado contable». Cada elemento es una corrección con el signo
  # que le da el precepto que la produce: positiva si aumenta la base imponible, negativa si la
  # disminuye. El llamador las agrega desde los módulos de los arts. 12 a 18 (nota 1).
  # -- tax_adjustments: correcciones del período.
  # Contrato del llamador (art. 10.1 con el art. 26.1): «la compensación de bases imponibles
  # negativas de períodos impositivos anteriores». Es `LisLossOffset.applied_loss_offset`, que ya
  # aplica el límite del 70 por ciento, el del millón y el prorrateo del art. 26.2 (notas 3 y 4).
  # -- prior_period_loss_offset: compensación aplicada en el período; nunca negativa.
  # Art. 10.1 y 10.3: renta del período después de las correcciones y antes de la compensación. Las
  # sumas de `money` son exactas y no redondean (nota 1 y ADR 003 §3.c.3); una lista vacía suma
  # `$0.00`.
  definition income_before_loss_offset equals
    accounting_result
      + (Money.sum of (map each adjustment among tax_adjustments to adjustment.adjustment_amount))

  # Art. 10.1: «minorada por la compensación de bases imponibles negativas de períodos impositivos
  # anteriores». El signo se conserva: la base negativa es una base del art. 26.1 y no un error
  # (nota 2 y ADR 003 §4.1).
  definition taxable_base equals income_before_loss_offset - prior_period_loss_offset
```

### Modelo del art. 11.4: `LisDeferredPriceOperation`

El *scope* decide si la operación es a plazos —el período entre el devengo y el vencimiento del
último o único plazo, superior al año—, si la entidad ha optado por el devengo y qué renta se imputa
al período. El corte del año se computa con `Date.add_round_down` y comparación estricta (nota 8), la
opción del devengo es la excepción del precepto (nota 9) y la renta se compone en `decimal` con un
único redondeo (nota 10). Los supuestos que el contrato no expresa —el componente financiero del
precio aplazado, el endoso o el cobro anticipado— quedan documentados arriba como gap.

```catala
scope LisDeferredPriceOperation:
  # Contrato del llamador (art. 11.4): «aquellas cuya contraprestación sea exigible, total o
  # parcialmente, mediante pagos sucesivos o mediante un solo pago». Es la contraprestación
  # nominal de la operación y el divisor de la proporción: es el divisor cero del ticket (nota 12).
  # -- total_consideration: contraprestación total de la operación, nunca negativa.
  # Contrato del llamador (art. 11.4): «las rentas se entenderán obtenidas proporcionalmente a
  # medida que sean exigibles los correspondientes cobros». Son los cobros ya exigibles en el
  # período, no los ya percibidos (nota 10); se entregan como lista porque el precepto habla de
  # «pagos sucesivos» y la proporción es la de su suma.
  # -- collected_instalments: cobros exigibles acumulados; una lista vacía no ha devengado renta.
  # Contrato del llamador (art. 28): «El impuesto se devengará el último día del período
  # impositivo». Es la fecha de partida del cómputo del art. 11.4 (nota 16).
  # -- accrual_date: fecha de devengo del período.
  # Contrato del llamador (art. 11.4, párrafo segundo): «el vencimiento del último o único plazo».
  # -- last_or_only_instalment_due_date: fecha de vencimiento del último o único plazo.
  # Contrato del llamador (art. 11.4, párrafo primero): «excepto que la entidad decida aplicar el
  # criterio del devengo». Es una decisión del sujeto pasivo, no un dato deducible del contrato.
  # -- entity_applies_accrual_criterion: la entidad ha optado por el criterio del devengo.
  # Art. 11.4, párrafo segundo: «siempre que el período transcurrido entre el devengo y el
  # vencimiento del último o único plazo sea superior al año». Se computa con `Date.add_round_down`
  # y comparación estricta: el período de exactamente un año no es «superior al año» (nota 8 y
  # ADR 003 §2.1).
  definition deferred_price_period_exceeds_one_year equals
    last_or_only_instalment_due_date > (Date.add_round_down of accrual_date, 1 year)

  # Art. 11.4, párrafo primero: «proporcionalmente a medida que sean exigibles los correspondientes
  # cobros». La proporción se compone en `decimal` y el divisor cero del ticket se blinda en la
  # propia definición (nota 12): sin contraprestación no hay renta y la proporción es `0.0`.
  definition collected_share equals
    if total_consideration = $0 then 0.0
    else
      (decimal of (Money.sum of collected_instalments)) / (decimal of total_consideration)

  # Art. 11.4, párrafo primero, regla general: la operación a plazos imputa la renta por cobros.
  label deferred_price_operation_rule_art_11_4
  definition deferral_applies equals deferred_price_period_exceeds_one_year

  # Art. 11.4, párrafo primero, excepción: «excepto que la entidad decida aplicar el criterio del
  # devengo». Es excepción de la regla anterior, no una condición negativa de ella (nota 9 y
  # ADR 003 §4.3).
  label accrual_criterion_option_rule_art_11_4
  exception deferred_price_operation_rule_art_11_4
  definition deferral_applies
  under condition entity_applies_accrual_criterion
  consequence equals false

  # Art. 11.4 con el art. 11.1: renta imputable al período. Con el criterio de cobro es la renta
  # por la proporción exigible, con una sola conversión a `money` (nota 10 y ADR 003 §3.d); con el
  # criterio del devengo —o cuando la operación no es a plazos— es la renta íntegra del período
  # (nota 11).
  definition imputable_income equals
    if deferral_applies then total_consideration * collected_share
    else total_consideration
```

### Modelo del art. 11.4, párrafo cuarto: `LisDeferredInstalmentCreditImpairment`

El párrafo cuarto no reparte el deterioro: excluye de la deducción la parte del deterioro que
corresponde a la renta que aún no se ha integrado en la base. El *scope* publica el exceso, con suelo
de `$0` (nota 13).

```catala
scope LisDeferredInstalmentCreditImpairment:
  # Contrato del llamador (art. 11.4, párrafo cuarto): «el deterioro de valor de los créditos».
  # -- impairment_loss_amount: deterioro contabilizado de los créditos de la operación a plazos.
  # Contrato del llamador (art. 11.4, párrafo cuarto): «aquel importe que no haya sido objeto de
  # integración en la base imponible por aplicación del criterio establecido en este apartado». Es
  # la renta que el criterio de cobro todavía no ha integrado, que publica el cálculo del mismo
  # precepto (nota 13).
  # -- income_not_yet_integrated: renta de la operación pendiente de integración.
  # Art. 11.4, párrafo cuarto: deducible solo la parte del deterioro que excede de la renta no
  # integrada, «hasta que esta se realice»; el suelo de `$0` evita una deducción negativa (nota 13
  # y ADR 003 §4.1).
  definition deductible_impairment_loss equals
    Money.max of $0, (impairment_loss_amount - income_not_yet_integrated)
```

### Modelo del art. 11.3.1.º, 11.5 y 11.6: `LisAccountingImputation`

El *scope* resuelve las dos caras del registro: el gasto que no se ha imputado contablemente no es
deducible, salvo los elementos de amortización libre o acelerada; y la reversión se integra en la
base solo si el gasto o el deterioro que revierte fue deducible. Las reglas se encadenan en el orden
de prelación del texto (notas 6, 7 y 14).

```catala
scope LisAccountingImputation:
  # Contrato del llamador (art. 11.3.1.º): «los gastos». Es el gasto del período con su signo.
  # -- expense_amount: gasto contabilizado en el período.
  # Contrato del llamador (art. 11.3.1.º): «los gastos que no se hayan imputado contablemente en la
  # cuenta de pérdidas y ganancias o en una cuenta de reservas si así lo establece una norma legal o
  # reglamentaria». Es un hecho contable del llamador.
  # -- expense_recorded_in_profit_and_loss_account: el gasto está imputado en esas cuentas.
  # Contrato del llamador (art. 11.3.1.º): «a excepción de lo previsto en esta Ley respecto de los
  # elementos patrimoniales que puedan amortizarse libremente o de forma acelerada». El régimen que
  # lo autoriza es del art. 12 y no se modela aquí.
  # -- freely_or_accelerated_depreciable_asset: el gasto corresponde a uno de esos elementos.
  # Contrato del llamador (art. 11.5 y 11.6): «la reversión de gastos» y «la reversión de un
  # deterioro o corrección de valor». Es el importe que revierte en el período.
  # -- reversal_amount: importe de la reversión del período.
  # Contrato del llamador (art. 11.5): «gastos que no hayan sido fiscalmente deducibles». Es un
  # hecho del llamador: el módulo no reconstruye la deducibilidad del gasto original.
  # -- reversal_of_non_deductible_expense: la reversión corresponde a un gasto no deducible.
  # Art. 11.3.1.º, regla general: «No serán fiscalmente deducibles los gastos que no se hayan
  # imputado contablemente» (notas 6 y 7).
  label non_deductible_expense_rule_art_11_3_1
  definition deductible_expense equals $0

  # Art. 11.3.1.º, primera excepción: «a excepción de lo previsto en esta Ley respecto de los
  # elementos patrimoniales que puedan amortizarse libremente o de forma acelerada» (nota 7).
  label freely_or_accelerated_asset_rule_art_11_3_1
  exception non_deductible_expense_rule_art_11_3_1
  definition deductible_expense
  under condition freely_or_accelerated_depreciable_asset
  consequence equals expense_amount

  # Art. 11.3.1.º: el gasto imputado contablemente sí es deducible, con las demás correcciones de
  # la Ley que aplican los otros módulos (nota 7).
  label recorded_expense_rule_art_11_3_1
  exception freely_or_accelerated_asset_rule_art_11_3_1
  definition deductible_expense
  under condition expense_recorded_in_profit_and_loss_account
  consequence equals expense_amount

  # Art. 11.6, regla general: «La reversión de un deterioro o corrección de valor que haya sido
  # fiscalmente deducible, se imputará en la base imponible del período impositivo en el que se haya
  # producido dicha reversión» (nota 14).
  label deductible_reversal_rule_art_11_6
  definition imputable_reversal_income equals reversal_amount

  # Art. 11.5, excepción: «No se integrará en la base imponible la reversión de gastos que no hayan
  # sido fiscalmente deducibles» (nota 14).
  label non_deductible_expense_reversal_rule_art_11_5
  exception deductible_reversal_rule_art_11_6
  definition imputable_reversal_income
  under condition reversal_of_non_deductible_expense
  consequence equals $0
```
