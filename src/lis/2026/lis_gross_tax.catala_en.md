> Module Lis_gross_tax
> Using Fiscal_math
> Using Lis_taxable_base
> Using Lis_tax_rate

# Cuota íntegra del Impuesto sobre Sociedades: el tipo del art. 29 aplicado a la base del art. 10

Este módulo no transcribe ningún precepto nuevo salvo el art. 30.1 de la LIS: encadena la base
imponible (`LisTaxableBase`, W4-IS-07) y el tipo de gravamen (`LisTaxRate`, W4-IS-06) para publicar
la cuota íntegra del Impuesto sobre Sociedades del período. Es un adaptador, no un ticket del
Planner: no sustituye a los módulos que invoca, no eleva a `auditado` ninguno de ellos y no declara
nada ante la AEAT.

La cuota **íntegra** es la del art. 30.1: la cantidad resultante de aplicar a la base imponible el
tipo de gravamen. La cuota **líquida** es la del art. 30.2 —la cuota íntegra minorada en las
bonificaciones y deducciones de la normativa del Impuesto— y **no se calcula aquí**: ninguna de esas
bonificaciones ni deducciones está modelada, y este módulo no publica ninguna magnitud que pueda
confundirse con ellas. Un consumidor que necesite la cuota líquida tiene que obtenerla del módulo
que la determine; la ausencia no se rellena con la cuota íntegra.

| Paso | Precepto | Módulo invocado |
| :--- | :--- | :--- |
| Base imponible | Arts. 10.1 y 10.3 | `LisTaxableBase` (W4-IS-07) |
| Tipo de gravamen y escala | Art. 29.1 y DT 44.ª.2 | `LisTaxRate` (W4-IS-06) |
| Cuota íntegra | Art. 30.1 | este módulo, con `Fiscal_math.ProgressiveScale` |
| Cuota líquida | Art. 30.2 | fuera de alcance: no se calcula ni se aproxima |

## 1. Artículo 30. Cuota íntegra y cuota líquida

Texto literal copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (Ley 27/2014,
de 27 de noviembre, del Impuesto sobre Sociedades, BOE-A-2014-12328, texto consolidado fijado en
`sources/MANIFEST.json` con el commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), líneas
1634-1642:

###### Artículo 30. Cuota íntegra y cuota líquida.

1\. Se entenderá por cuota íntegra la cantidad resultante de aplicar a la base imponible el tipo de gravamen.

En el supuesto de entidades que apliquen lo dispuesto en el artículo 105 de esta Ley, la cuota íntegra vendrá determinada por el resultado de aplicar el tipo de gravamen a la base imponible minorada o incrementada, según corresponda, por las cantidades derivadas del citado artículo 105.

2\. Sobre la cuota íntegra se aplicarán las bonificaciones y deducciones que procedan previstas en la normativa del Impuesto dando lugar a la cuota líquida del mismo que, en ningún caso, podrá ser negativa.

El tipo de gravamen que el apartado 1 manda aplicar es el del art. 29.1 en la redacción de los
períodos impositivos que se inicien dentro de 2026 (`LisTaxRate`, líneas 1544-1588 del texto fijado,
con las especialidades de la DT 44.ª.2 en las líneas 4916-4928). `LisTaxRate` publica esa regla de dos
formas excluyentes: un **tipo único** (`single_tax_rate` con `single_tax_rate_applies`) o una
**escala por tramos** (`applicable_scale` con `scale_applies`). Este adaptador no reimplementa ni la
tabla ni los tipos: elige la salida del `scope` del art. 29 que corresponde y aplica la base.

## 2. Contrato

```catala-metadata
declaration enumeration LisGrossTaxStatus:
  # Art. 30.1: hay cuota íntegra publicable. La base está determinada por `LisTaxableBase`, no es
  # negativa, la entidad no aplica el art. 105 y el régimen de tipos del art. 29 es uno solo.
  -- GrossTaxDetermined
  # Art. 10.1 y 10.3: la base no se publica (correcciones sin certificar completas o límite del
  # art. 26.1 sin acreditar). Una ausencia no es una base cero y no hay cuota que calcular.
  -- TaxableBaseNotDetermined
  # Art. 10.1: la base imponible es negativa. El art. 30.1 no publica una cuota para una base que no
  # se grava —la base negativa se compensa en períodos siguientes (art. 26)— y un `$0.00` la
  # confundiría con una cuota cero determinada.
  -- TaxableBaseNotPositive
  # Art. 30.1, párrafo segundo, y art. 105: la entidad aplica la reserva de nivelación y la cuota
  # íntegra se calcula sobre la base minorada o incrementada por las cantidades del art. 105, que
  # ningún `scope` publica. Se declara fuera de alcance en vez de aplicar el tipo a la base del
  # art. 10, que no es la base de este supuesto.
  -- Article105AdjustmentNotModeled
  # Art. 29.1 y DT 44.ª.2: el régimen de tipos no llega con un único booleano verdadero. El tipo
  # único y la escala son excluyentes, así que dos verdaderos o dos falsos no determinan la cuota.
  -- TaxRateRegimeIndeterminate

declaration structure LisGrossTaxOutcome:
  # Art. 30.1: `gross_tax` es `Absent` en todo estado distinto del determinado. No hay campo de
  # cuota líquida: el art. 30.2 queda fuera de alcance y su ausencia no se cubre con esta cifra.
  data gross_tax_status content LisGrossTaxStatus
  data gross_tax content optional of money

declaration scope LisGrossTax:
  # Base imponible (W4-IS-07): las cinco entradas del `scope` de la base, tal cual. El adaptador no
  # calcula correcciones, no compensa pérdidas y no certifica nada.
  input accounting_result content money
  input tax_adjustments content list of Lis_taxable_base.LisTaxAdjustment
  input adjustments_certification content Lis_taxable_base.LisAdjustmentsCertification
  input prior_period_loss_offset content money
  input loss_offset_limit_certification content Lis_taxable_base.LisLossOffsetLimitCertification
  # Tipo de gravamen (W4-IS-06): las seis entradas del `scope` del art. 29. `tax_period_days` viaja
  # porque el tramo prorrateado del 19 por ciento lo consume `LisTaxRate`, no este módulo.
  input net_turnover_previous_period content money
  input entity_meets_article_101 content boolean
  input entity_is_newly_created content boolean
  input positive_base_period_ordinal_as_new_entity content integer
  input entity_is_asset_holding_entity content boolean
  input tax_period_days content integer
  # Art. 30.1, párrafo segundo: hecho del llamador. Si es cierto, la base de la cuota no es la del
  # art. 10 y este adaptador no la reconstruye.
  input entity_applies_article_105 content boolean
  internal taxable_base_when_determined content money
  internal base_amount_is_published content boolean
  internal rate_regime_is_unambiguous content boolean
  internal gross_tax_status content LisGrossTaxStatus
  internal gross_tax_amount content optional of money
  base_scope scope Lis_taxable_base.LisTaxableBase
  rate_scope scope Lis_tax_rate.LisTaxRate
  scale_scope scope Fiscal_math.ProgressiveScale
  output outcome content LisGrossTaxOutcome
  # Art. 29.1: régimen de tipos que el adaptador encontró, publicado tal cual para que un consumidor
  # distinga el tipo único aplicable del valor testigo que `LisTaxRate` conserva cuando rige la
  # escala. Los dos booleanos son excluyentes cuando el régimen es determinable.
  output single_tax_rate_applies content boolean
  output scale_applies content boolean
```

## 3. Implementación

```catala
scope LisGrossTax:
  # Arts. 10.1 y 10.3: la base entra por el `scope` de su ticket, sin recalcular nada.
  definition base_scope.accounting_result equals accounting_result
  definition base_scope.tax_adjustments equals tax_adjustments
  definition base_scope.adjustments_certification equals adjustments_certification
  definition base_scope.prior_period_loss_offset equals prior_period_loss_offset
  definition base_scope.loss_offset_limit_certification equals loss_offset_limit_certification

  # Art. 29.1 y DT 44.ª.2: el tipo entra por el `scope` de su ticket, sin recalcular la escala ni
  # los tipos.
  definition rate_scope.net_turnover_previous_period equals net_turnover_previous_period
  definition rate_scope.entity_meets_article_101 equals entity_meets_article_101
  definition rate_scope.entity_is_newly_created equals entity_is_newly_created
  definition rate_scope.positive_base_period_ordinal_as_new_entity equals
    positive_base_period_ordinal_as_new_entity
  definition rate_scope.entity_is_asset_holding_entity equals entity_is_asset_holding_entity
  definition rate_scope.tax_period_days equals tax_period_days

  # Art. 10.1: la base imponible determinada, o `$0.00` cuando el `scope` de la base no publica
  # importe. El cero no es una base: `base_amount_is_published` dice si hay cifra y el estado lo
  # publica; la cuota se calcula sobre `$0.00` solo para que el `scope` de la escala tenga una
  # entrada definida, y su resultado no se publica en los estados que no son determinados.
  definition taxable_base_when_determined equals
    match base_scope.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content amounts: amounts.taxable_base

  definition base_amount_is_published equals
    match base_scope.outcome.amounts with pattern
    -- Absent: false
    -- Present content amounts: true

  # Art. 29.1: régimen de tipos que publica el `scope` del artículo, sin reinterpretarlo.
  definition single_tax_rate_applies equals rate_scope.single_tax_rate_applies
  definition scale_applies equals rate_scope.scale_applies

  # Art. 29.1: tipo único y escala son excluyentes. `LisTaxRate` los publica así en las cuatro
  # ramas del artículo; el adaptador lo comprueba porque de ello depende qué magnitud se multiplica
  # y no quiere que un régimen incoherente produzca una cifra.
  definition rate_regime_is_unambiguous equals
    (single_tax_rate_applies and not scale_applies)
    or (scale_applies and not single_tax_rate_applies)

  # Art. 30.1: estado de la cuota. La base negativa se comprueba antes que el art. 105 y que el
  # régimen de tipos porque es el único supuesto en que la ley no grava la base del período.
  definition gross_tax_status equals
    if not base_amount_is_published then TaxableBaseNotDetermined
    else if taxable_base_when_determined < $0.00 then TaxableBaseNotPositive
    else if entity_applies_article_105 then Article105AdjustmentNotModeled
    else if not rate_regime_is_unambiguous then TaxRateRegimeIndeterminate
    else GrossTaxDetermined

  # Art. 29.1.a) y DT 44.ª.2.a): la escala que publica el `scope` del artículo, aplicada a la base
  # imponible. `Fiscal_math.ProgressiveScale` recorta cada tramo a la base recibida, así que el
  # tramo prorrateado del 19 por ciento nunca grava más que la base del período.
  definition scale_scope.scale_brackets equals rate_scope.applicable_scale
  definition scale_scope.base_amount equals taxable_base_when_determined

  # Art. 30.1, párrafo primero: «la cantidad resultante de aplicar a la base imponible el tipo de
  # gravamen». Con tipo único es un solo producto `decimal × money` con un solo redondeo (ADR 003
  # §3.d); con escala es la cuota que ya publica `Fiscal_math.ProgressiveScale`. El tipo único se
  # usa solo cuando `single_tax_rate_applies` es cierto: cuando rige la escala, `LisTaxRate` conserva
  # el 25 por ciento del art. 29.1 como valor testigo y no es el tipo aplicable.
  definition gross_tax_amount equals
    if gross_tax_status = GrossTaxDetermined then
      if scale_applies then Present content scale_scope.scale_gross_tax
      else Present content (rate_scope.single_tax_rate * taxable_base_when_determined)
    else Absent

  # Art. 30.1 y 30.2: lo único que se publica es la cuota íntegra. No hay salida de cuota líquida y
  # el estado distingue la ausencia de base, la base negativa y las dos ramas fuera de alcance.
  definition outcome equals
    LisGrossTaxOutcome {
      -- gross_tax_status: gross_tax_status
      -- gross_tax: gross_tax_amount
    }
```

## 4. Decisiones de modelado

1. **Cuota íntegra, no cuota líquida.** El `scope` publica una sola magnitud de cuota,
   `gross_tax`, que es la del art. 30.1. El art. 30.2 se transcribe arriba y se excluye: las
   bonificaciones y deducciones no están modeladas y una cuota líquida calculada sin ellas sería una
   cuota inventada. El nombre de la salida y el del fichero no usan «cuota» ni «líquida» para que
   ninguna cifra del IS se rotule con una magnitud que este módulo no determina.

2. **Sin tipo fijo.** El adaptador no escribe ningún tipo: ni el 25 por ciento general, ni el 19, el
   21, el 23 ni el 15. El tipo único llega de `LisTaxRate.single_tax_rate` y la escala de
   `LisTaxRate.applicable_scale`. Un cambio de la DT 44.ª se propaga sin tocar este fichero.

3. **Tipo único y escala son excluyentes, y el adaptador lo comprueba.**
   `rate_regime_is_unambiguous` exige que exactamente uno de los dos booleanos sea cierto. Con los
   dos ciertos o los dos falsos —un contrato roto, no un supuesto de la ley— el estado es
   `TaxRateRegimeIndeterminate` y no hay importe: el adaptador no elige una rama por su cuenta ni
   multiplica por el valor testigo del 25 por ciento.

4. **El tipo testigo no se publica como tipo aplicable.** `LisTaxRate` conserva el 25 por ciento en
   `single_tax_rate` cuando rige la escala, con `single_tax_rate_applies` en falso y `scale_applies`
   en verdadero. El adaptador publica los dos booleanos para que el consumidor distinga el tipo único
   aplicable del testigo, y solo usa `single_tax_rate` en la rama del tipo único.

5. **La escala es la real, tramo a tramo.** Con `scale_applies` la cuota sale de
   `Fiscal_math.ProgressiveScale` con la lista que publica el art. 29: dos tramos en 2026, el del 19
   por ciento hasta el límite prorrateado de 50.000 euros y el del 21 por ciento sobre el resto. No
   se aproxima con un tipo medio ni se aplica un tipo plano a la base.

6. **Base cero y base negativa son estados distintos.** Con base `$0.00` la cuota es `$0.00`
   determinada: es el resultado de aplicar el tipo a una base nula, que es un supuesto legal y no una
   ausencia. Con base negativa el estado es `TaxableBaseNotPositive` y no hay importe: el art. 26
   compensa esa base en períodos siguientes y un `$0.00` la haría indistinguible de una cuota cero
   determinada (ADR 003 §4.1 y §4.4). La base negativa no se recorta a cero ni se corrige.

7. **Base no determinada no es base cero.** Si `LisTaxableBase` no publica importes —correcciones sin
   certificar completas o límite del art. 26.1 sin acreditar—, el estado es
   `TaxableBaseNotDetermined` y la cuota es `Absent`. El adaptador no sustituye la base por `$0.00`
   ni multiplica el tipo por una ausencia (ADR 038 §10.8 y §16.2).

8. **Art. 105 fuera de alcance.** El párrafo segundo del art. 30.1 calcula la cuota íntegra sobre la
   base minorada o incrementada por las cantidades derivadas del art. 105 (reserva de nivelación). El
   hecho entra como `entity_applies_article_105`; si es cierto, la base del art. 10 no es la base de
   la cuota y el estado es `Article105AdjustmentNotModeled`, sin importe. No se modela el art. 105 ni
   se aproxima su efecto.

9. **Un solo redondeo.** Con tipo único la cuota es un único producto de `decimal` por `money`, que
   redondea una vez a céntimos (ADR 003 §3.d). Con escala, la cuota es la que ya publica
   `Fiscal_math.ProgressiveScale`, cuyo redondeo por tramo está documentado y probado en
   `Fiscal_math` §4: el adaptador no vuelve a redondear ni recompone la suma.

10. **Períodos cortos.** El prorrateo del primer tramo de la escala (`tax_period_days` sobre 365) lo
    aplica `LisTaxRate` antes de publicar la lista de tramos, que es donde el art. 29.1, párrafo
    segundo, y la DT 44.ª.2.a) lo ponen. El adaptador no recibe el año ni la fecha de cierre y no
    duplica la proporción: con la lista prorrateada que recibe, aplica la base.

11. **Sin bonificaciones ni deducciones inventadas.** No hay ninguna entrada de bonificación, de
    deducción por doble imposición ni de cuota líquida mínima del art. 30 bis. Añadirlas sin su
    módulo sería inventar una regla; el art. 30 bis, además, opera sobre la cuota líquida, no sobre
    la íntegra.

## 5. Fuera de alcance

- La cuota líquida del art. 30.2 y las bonificaciones y deducciones de su normativa.
- La tributación mínima del art. 30 bis, que minora la cuota líquida.
- La reserva de nivelación del art. 105 y el párrafo segundo del art. 30.1, declarados con estado.
- La regularización de tipos por la Inspección y los regímenes especiales de los apartados 2 a 7 del
  art. 29 (cooperativas, Ley 49/2002, instituciones de inversión colectiva, Zona Especial Canaria y
  entidades de crédito e hidrocarburos), que `LisTaxRate` ya excluye.
- La determinación de la base imponible y de sus correcciones: es el contrato de `LisTaxableBase` y
  de los tickets W4-IS-01 a W4-IS-05 y W4-IS-11.
- La determinación de los hechos de la entidad (cifra de negocios, art. 101, nueva creación,
  patrimonialidad): son entradas del llamador del `scope` del art. 29.
