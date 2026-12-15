> Using Lis_taxable_base

# Tests (Oracle) — W4-IS-07 Concepto y determinación de la base imponible con certificación de completitud, imputación temporal del ordinal 2.º del art. 11.3.1.º y núcleo determinista de la renta de la operación a plazos

Escenarios independientes de los arts. 10.1, 10.3, 11.4 y 11.3.1.º LIS, calculados a mano desde
el texto fijado y la `catala-metadata` congelada del ticket en su revisión r7 (huella
`e3b42581398017f758ad01835602996486555a508c17f701a1ac22211a0d25d4`), que es la que rige el ordinal
2.º: el `scope` `LisAccountingImputation` recibe el cierre del período de cada fecha
(`accrual_period_end_date` y `accounting_record_period_end_date`), deriva de ellos el conjunto
afectado y exige que la evidencia de cuotas sea exactamente ese conjunto. La r7 sólo reescribe la
regla de pertenencia de una fecha a su período —ahora por ramas, con las tres posiciones posibles
(ADR 038 §18.1: «la comprobación es de posición»)— y no cambia ninguna declaración, ninguna entrada
ni ningún valor esperado de este fichero, que ya estaba calculado con esa lectura; el recongelado
sustituye la huella `fdd56383…` de la r6. Este fichero prueba el
contrato de los tres `scopes` con lo que la ley manda, no con la implementación del Coder: no se ha
leído el módulo ni sus tests, y ningún valor esperado sale de una ejecución. Si un caso discrepa, el
hallazgo es del módulo o de la spec y se escala con el cierre JSON; no se ajusta el caso.

Los 54 casos de la entrega anterior se han migrado a las dos entradas de cierre —desaparece
`result.affected_period_ends` del fichero— y se han añadido ocho casos ciegos: los dos hechos en un
mismo período impositivo anterior al que se calcula (el hallazgo de la revisión), el caso material de
dos períodos con una comparación de un ejercicio ajeno, la evidencia a la que le falta el período del
devengo, la que repite un período, la que sólo trae un período no afectado, los dos cierres
declarados que no son reales y un período impositivo que no coincide con el año natural. Son 62.

Texto legal de referencia: `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, norma `LIS_27_2014`
(`BOE-A-2014-12328`, commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), líneas 390 a 424 (arts. 10
y 11) y 1536 a 1542 (art. 28). La huella del `MANIFEST` es la que el ADR 038 cita para el ejercicio
2026.

## 0. Cómo se han calculado las cifras de este fichero

1. **Base imponible (art. 10.1 y 10.3).** «La base imponible estará constituida por el importe de la
   renta obtenida en el período impositivo minorada por la compensación de bases imponibles
   negativas de períodos impositivos anteriores» y, en estimación directa, «corrigiendo, mediante la
   aplicación de los preceptos establecidos en esta Ley, el resultado contable». La renta antes de la
   compensación es el resultado contable más la suma de las correcciones (`LisTaxAdjustment`), y la
   base es esa renta menos la compensación ya acreditada. Es una suma y una resta de `money`: no hay
   producto ni división que redondee (ADR 003 §3.c.3).
2. **Signo.** Ni el art. 10.1 ni el 26.1 autorizan a acotar la base en `$0`: el art. 26.1 habla de
   «bases imponibles negativas» y la base negativa se conserva (ADR 003 §4.1).
3. **Renta de la operación a plazos (art. 11.4, párrafo primero).** «las rentas se entenderán
   obtenidas proporcionalmente a medida que sean exigibles los correspondientes cobros». La
   proporción se forma con los cobros exigibles sobre la **contraprestación** total y se aplica a la
   **renta de la operación**, nunca a los cobros (ADR 038 §1). El acumulado es
   `renta × (exigible hasta la fecha ÷ contraprestación)`; el importe del período es la diferencia de
   dos acumulados ya redondeados y el pendiente es `renta − acumulado` (ADR 038 §4).
4. **Un solo redondeo.** El cociente se arrastra exacto y el producto `money × decimal` redondea una
   sola vez al céntimo más próximo, mitad al alza (ADR 003 §3.d, contrastado con el Manual). Por eso
   las cifras de §2 con proporciones de un tercio no son las del truncamiento: con truncamiento el
   segundo período daría `$2,333.33` y la serie no telescoparía.
5. **Delta fiscal-contable (ADR 038 §4 bis).** La renta a plazos ya está en el resultado contable:
   el ajuste es `renta fiscal del período − renta contabilizada en el período` y **nunca** la renta
   fiscal. La suma de la serie es cero cuando la renta contabilizada total iguala la fiscal, y si no
   iguala, el residuo es exactamente el ajuste de valoración de los arts. 16 a 18 (W4-IS-04), que
   tiene su propio camino y no se mezcla con este (ADR 038 §13 bis).
6. **Corte del año (art. 11.4, párrafo segundo).** «siempre que el período transcurrido entre el
   devengo y el vencimiento del último o único plazo sea superior al año» se modela como
   `vencimiento > Date.add_round_down(devengo, 1 year)`, con la comparación estricta y la reducción
   de fin de mes del ADR 003 §2.1 y §2.2 (el 29 de febrero de un bisiesto vence el 28 de febrero del
   año siguiente).
7. **Exigibilidad, no cobro.** Un vencimiento que cae exactamente en el cierre del período está
   exigible en ese período; uno que cae al día siguiente, no.
8. **Ordinal 2.º del art. 11.3.1.º (ADR 038 §8, §17.9 y §18).** La excepción solo alcanza a
   **gastos contabilizados después** de su devengo y a **ingresos contabilizados antes**, con registro
   contable efectivo, y solo si de seguir el registro contable no se deriva tributación inferior. La
   prueba se deriva de cuotas comparadas período a período: `ProofNotAvailable` no acredita nada y
   **no** se confunde con `ProvenLowerTaxation`, que es la prueba negativa y sí decide la excepción.
   Con la excepción material y la evidencia incompleta el contrato no publica cifra (§17.9 prevalece
   sobre la «lectura conservadora» de §8.c).
9. **El ordinal 2.º compara períodos impositivos, no fechas (r7).** Cada fecha entra con el cierre
   del período al que pertenece y el conjunto afectado se **deriva** de esos dos cierres: un solo
   período si son iguales, dos y sin repetir si son distintos. Con los dos cierres iguales el ítem
   está en el mismo período impositivo —no hay «un período impositivo distinto de aquel en el que
   proceda su imputación temporal», que es el supuesto del párrafo segundo—, no se pide prueba de
   cuotas y decide la regla general del apartado 1. Con cierres distintos y la dirección asimétrica
   del precepto la excepción es material y `no_lower_taxation_evidence` tiene que traer exactamente
   una comparación por cada período afectado: sin duplicados, sin ausencias y sin períodos ajenos.
   Todo lo que no sea eso es `ImputationEvidenceIncomplete` con `determination` `Absent`; la cuota de
   un ejercicio que no es de ninguna de las dos fechas no puede mover la deducción del período.
   Una fecha solo puede declarar el cierre del período al que pertenece, y del período que se calcula
   solo se conocen su cierre y el anterior, así que la comprobación es de posición y tiene tres ramas
   (r7, ADR 038 §18.1). Si la fecha cae en `(previous_period_end_date, period_end_date]`, su cierre
   es `period_end_date` **y sólo entonces**. Si cae después de `period_end_date`, su cierre es
   posterior a `period_end_date` **y sólo entonces** —es el período en el que el gasto se registra más
   tarde, el supuesto que el párrafo segundo nombra—. Y si no cae ni en el período que se calcula ni
   después de él, su cierre no es posterior a `previous_period_end_date` ni anterior a la propia
   fecha, porque un período impositivo no puede cerrar entre el cierre anterior y el que se calcula.
   De ahí que ningún cierre declarado pueda caer estrictamente entre `previous_period_end_date` y
   `period_end_date`, ni ser anterior a la fecha que lo declara. El período impositivo no tiene por
   qué coincidir con el año natural (arts. 27.2 y 28: «El impuesto se devengará el último día del
   período impositivo»), así que aquí no se supone que ningún cierre sea un 31 de diciembre.
10. **Cero no es cifra (ADR 038 §10.8 y §16.2).** En todo estado distinto de
   `BaseDeterminedFromCertifiedInputs`, `DeterministicRentComputed` e `ImputationDetermined` el bloque
   de importes es `Absent` y aquí se asevera `Absent`, nunca `$0.00`.

## 1. Base imponible: arts. 10.1 y 10.3 con certificación de completitud (ADR 038 §17.2)

La base no calcula las correcciones ni el límite del art. 26.1: los recibe y solo publica cifra si
el agregado está certificado completo y la compensación acredita su límite. Los dos estados de
denegación se prueban por separado; **la combinación de las dos certificaciones ausentes a la vez no
se prueba**, porque el contrato no declara cuál de los dos estados prevalece y el Oracle no elige por
el Planner (queda anotado en el cierre del rol).

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Certified_Positive:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Certified_Positive:
  # Art. 10.3: resultado contable $400,000.00 más las correcciones publicadas por W4-IS-03
  # (art. 15, +$30,000.00) y W4-IS-01 (art. 12, -$10,000.00) = $420,000.00 de renta del período.
  # Art. 10.1: menos la compensación ya acreditada ($50,000.00) = $370,000.00 de base imponible.
  # -- accounting_result: $400,000.00 (art. 10.3, Código de Comercio: es dato del llamador)
  # -- tax_adjustments: art. 15 (+$30,000.00) y art. 12 (-$10,000.00), cada una con su signo
  # -- prior_period_loss_offset: $50,000.00 (lo publica LisLossOffset con su límite aplicado)
  definition result.accounting_result equals $400,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $30,000.00 };
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$10,000.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $50,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $420,000.00
    -- taxable_base: $370,000.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Negative_Preserved_Zero_Offset:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Negative_Preserved_Zero_Offset:
  # Frontera $0 del art. 10.1 y del 26.1 con base negativa: -$120,000.00 + $20,000.00 - $5,000.00 =
  # -$105,000.00 de renta, y la compensación de $0.00 deja la base en -$105,000.00. No se acota en
  # cero: el art. 26.1 habla de «bases imponibles negativas» (ADR 003 §4.1).
  # -- prior_period_loss_offset: $0.00, el punto inferior del umbral del ticket: no hay compensación
  #    que reste y la base negativa se conserva entera
  definition result.accounting_result equals -$120,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $20,000.00 };
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$5,000.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: -$105,000.00
    -- taxable_base: -$105,000.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Offset_One_Cent:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Offset_One_Cent:
  # u + 0,01 del umbral $0 del art. 10.1: renta $1,000.01 menos compensación de $0.01 = $1,000.00.
  # -- prior_period_loss_offset: $0.01, el céntimo que el límite del art. 26.1 sí admite
  definition result.accounting_result equals $1,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $0.01 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.01
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $1,000.01
    -- taxable_base: $1,000.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Single_Adjustment_List:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Single_Adjustment_List:
  # empty_and_singleton_list, extremo de un elemento: un período con una sola corrección
  # (art. 13.1, -$1.00) sobre un resultado contable de $100.00 deja la renta en $99.00.
  # -- tax_adjustments: lista de un solo elemento; su suma entra con el signo del precepto
  definition result.accounting_result equals $100.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$1.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $99.00
    -- taxable_base: $99.00 }
```

El caso del ADR 038 §4 bis y §13.5, con sus tres cifras y sin escalarlas: resultado contable de
`$400.00` en Y y `$0.00` en Y+1, renta fiscal de la operación a plazos de `$200.00` en cada período.

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Delta_First_Period:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Delta_First_Period:
  # ADR 038 §4 bis, período Y: el resultado contable es $400.00 y la renta fiscal del art. 11.4 es
  # $200.00, así que el ajuste es -$200.00 (delta, no renta fiscal: +$200.00 duplicaría la renta).
  # Renta = $400.00 - $200.00 = $200.00 y base = $200.00 con compensación $0.00.
  # -- tax_adjustments: [-$200.00], el `tax_adjustment_amount` que publica LisDeferredPriceOperation
  definition result.accounting_result equals $400.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$200.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $200.00
    -- taxable_base: $200.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Delta_Second_Period:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Delta_Second_Period:
  # ADR 038 §4 bis, período Y+1: resultado contable $0.00 y renta fiscal $200.00, ajuste +$200.00.
  # La suma de los ajustes de la serie Y + Y+1 es -$200.00 + $200.00 = $0.00: la renta total
  # contabilizada iguala la fiscal y no hay residuo (ADR 038 §13.5).
  # -- tax_adjustments: [+$200.00]
  definition result.accounting_result equals $0.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $200.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $200.00
    -- taxable_base: $200.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Valuation_Adjustment_Residual:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Valuation_Adjustment_Residual:
  # ADR 038 §13.5: aquí la renta contabilizada iguala la fiscal (delta $0.00) y el residuo de la
  # serie es exactamente el ajuste de valoración de los arts. 16 a 18 que publica W4-IS-04
  # (+$50.00), no el delta. Renta = $400.00 + $0.00 + $50.00 = $450.00.
  # -- tax_adjustments: [$0.00 delta de imputación; +$50.00 ajuste de valoración]
  definition result.accounting_result equals $400.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $0.00 };
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $50.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $450.00
    -- taxable_base: $450.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Adjustments_Not_Certified:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Adjustments_Not_Certified:
  # ADR 038 §17.2: las mismas cifras del primer caso, con el agregado sin certificar. La aritmética
  # es posible y aun así no hay base publicable: con `AdjustmentsCertifiedIncomplete` el bloque es
  # `Absent` y no existe el `$0.00` que un consumidor pueda leer como base.
  # -- adjustments_certification: AdjustmentsCertifiedIncomplete (falta una corrección de
  #    W4-IS-01 a W4-IS-04 en el agregado)
  definition result.accounting_result equals $400,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$10,000.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedIncomplete
  definition result.prior_period_loss_offset equals $50,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.AdjustmentsNotCertifiedComplete
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Base_Loss_Offset_Not_Certified:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Oracle_W4IS07_Base_Loss_Offset_Not_Certified:
  # Art. 26.1 y ADR 038 §17.2: el agregado sí está certificado, pero la compensación no acredita
  # que su límite del 70 por ciento venga aplicado por su dueño (W4-IS-05). No hay cifra: la base
  # no recalcula el límite ni presume que se respetó.
  # -- loss_offset_limit_certification: LossOffsetLimitNotCertified
  definition result.accounting_result equals $400,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $30,000.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $50,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitNotCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.LossOffsetLimitNotCertified
  assertion result.outcome.amounts = Absent
```

## 2. Renta de la operación a plazos: art. 11.4 (ADR 038 §1 a §7 y §10)

### 2.1 Varios períodos, coste distinto del precio y telescopaje

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Period_One_Half_Share:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Period_One_Half_Share:
  # Coste distinto del precio (obligatorio, ADR 038 §13.5): contraprestación $100,000.00 y renta
  # $30,000.00. Art. 11.4 ¶1: exigible hasta |2026-12-31| sólo el primer plazo de $50,000.00, la
  # proporción es 50,000 ÷ 100,000 = 50 % y la renta acumulada 30,000 × 0,5 = $15,000.00.
  # Art. 11.4 ¶2: el último plazo (|2028-03-31|) supera |2027-02-10| (devengo + 1 año) → a plazos.
  # Delta (ADR 038 §4 bis): contabilizada $30,000.00, renta del período $15,000.00 → -$15,000.00.
  # -- total_consideration: $100,000.00, denominador de la proporción, no la renta
  # -- operation_rent: $30,000.00 (renta fiscal sin componente financiero)
  # -- accounting_rent_in_period: $30,000.00, renta contabilizada EN el período
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $30,000.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.imputation_criterion = Lis_taxable_base.LisImputationCriterion.DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $15,000.00
    -- pending_rent_not_integrated: $15,000.00
    -- tax_adjustment_amount: -$15,000.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Period_Two_No_New_Due_Instalment:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Period_Two_No_New_Due_Instalment:
  # Mismo contrato, período Y+1 (cierre |2027-12-31|): no vence ningún plazo nuevo, así que el
  # acumulado sigue en $15,000.00 y el importe del período es $15,000.00 - $15,000.00 = $0.00.
  # El pendiente no se mueve y el delta tampoco: contabilizada $0.00 (ADR 038 §4 bis).
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: $15,000.00
    -- tax_adjustment_amount: $0.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Period_Three_Closes_Series:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Period_Three_Closes_Series:
  # Período Y+2 (cierre |2028-12-31|): exigido todo, acumulado $30,000.00 e importe del período
  # $30,000.00 - $15,000.00 = $15,000.00; pendiente $0.00 y delta +$15,000.00. Los tres importes de
  # período ($15,000.00 + $0.00 + $15,000.00) telescopan al último acumulado sin céntimos sueltos y
  # los tres deltas (-$15,000.00 + $0.00 + $15,000.00) suman $0.00 (ADR 038 §10.3 y §13.5).
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2028-12-31|
  definition result.previous_period_end_date equals |2027-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $15,000.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $15,000.00 }
```

Las tres cifras que siguen son el mismo contrato con proporciones de un tercio: el punto donde el
redondeo por acumulado y la resta de acumulados dan la serie exacta.

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Third_Share_First_Period:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Third_Share_First_Period:
  # Contraprestación $30,000.00 y renta $7,000.00. Exigible hasta |2026-12-31| un tercio:
  # 7,000 × (10,000 ÷ 30,000) = 2.333,333… → $2,333.33 con un solo redondeo al céntimo más próximo
  # (ADR 003 §3.d). Pendiente 7,000.00 - 2,333.33 = $4,666.67. Delta 2,333.33 - 2,500.00 =
  # -$166.67.
  definition result.total_consideration equals $30,000.00
  definition result.operation_rent equals $7,000.00
  definition result.accounting_rent_in_period equals $2,500.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2026-04-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2027-04-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2028-04-30|
    }]
  definition result.operation_accrual_date equals |2026-01-20|
  definition result.last_or_only_instalment_due_date equals |2028-04-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $2,333.33
    -- pending_rent_not_integrated: $4,666.67
    -- tax_adjustment_amount: -$166.67 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Third_Share_Second_Period:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Third_Share_Second_Period:
  # Dos tercios exigidos: 7,000 × (20,000 ÷ 30,000) = 4.666,666… → $4,666.67. Importe del período
  # 4,666.67 - 2,333.33 = $2,333.34: el céntimo que el acumulado ganó al redondear no se pierde, se
  # imputa en la resta, y la suma de la serie sigue telescopando (ADR 038 §10.2 y §10.3).
  # Pendiente 7,000.00 - 4,666.67 = $2,333.33.
  definition result.total_consideration equals $30,000.00
  definition result.operation_rent equals $7,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2026-04-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2027-04-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2028-04-30|
    }]
  definition result.operation_accrual_date equals |2026-01-20|
  definition result.last_or_only_instalment_due_date equals |2028-04-30|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $2,333.34
    -- pending_rent_not_integrated: $2,333.33
    -- tax_adjustment_amount: $2,333.34 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Third_Share_Last_Period:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Third_Share_Last_Period:
  # Cierre de la serie: exigido todo, acumulado $7,000.00 e importe del período
  # 7,000.00 - 4,666.67 = $2,333.33. La serie 2,333.33 + 2,333.34 + 2,333.33 = $7,000.00, exacta.
  definition result.total_consideration equals $30,000.00
  definition result.operation_rent equals $7,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2026-04-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2027-04-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2028-04-30|
    }]
  definition result.operation_accrual_date equals |2026-01-20|
  definition result.last_or_only_instalment_due_date equals |2028-04-30|
  definition result.period_end_date equals |2028-12-31|
  definition result.previous_period_end_date equals |2027-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $2,333.33
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $2,333.33 }
```

### 2.2 Pérdidas: la renta negativa se imputa con su signo

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Loss_No_Due_Instalment:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Loss_No_Due_Instalment:
  # negative_money y frontera $0 de «cobros exigibles» en el período: la renta es una pérdida de
  # -$8,000.00 con un solo plazo de $20,000.00 que vence en |2027-06-30|. En |2026-12-31| no hay
  # nada exigible, la proporción es 0 y el importe del período es $0.00; el pendiente conserva el
  # signo: -$8,000.00 (ADR 003 §4.1 y ADR 038 §10.4).
  definition result.total_consideration equals $20,000.00
  definition result.operation_rent equals -$8,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $20,000.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2026-03-01|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: -$8,000.00
    -- tax_adjustment_amount: $0.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Loss_Whole_Rent_Imputed:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Loss_Whole_Rent_Imputed:
  # Misma pérdida, período |2027-12-31|: el único plazo está exigido, la proporción es 100 % y el
  # importe del período es la pérdida entera, -$8,000.00 (nunca un cero que disfrace el signo). El
  # delta es -$8,000.00 porque no hay renta contabilizada en el período.
  definition result.total_consideration equals $20,000.00
  definition result.operation_rent equals -$8,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $20,000.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2026-03-01|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: -$8,000.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: -$8,000.00 }
```

### 2.3 El corte del cierre: exigible el día del cierre, no el siguiente

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Instalment_Due_On_Period_End:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Instalment_Due_On_Period_End:
  # boundary_dates: el vencimiento cae exactamente en el cierre |2026-12-31|. Art. 11.4 ¶1: la
  # exigibilidad se mide hasta el cierre, así que está exigido y la proporción es
  # 5,000 ÷ 15,000 = un tercio: 6,000 × (1/3) = $2,000.00, pendiente $4,000.00.
  definition result.total_consideration equals $15,000.00
  definition result.operation_rent equals $6,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $5,000.00
      -- instalment_due_date: |2026-12-31|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2028-06-30|
    }]
  definition result.operation_accrual_date equals |2026-01-10|
  definition result.last_or_only_instalment_due_date equals |2028-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $2,000.00
    -- pending_rent_not_integrated: $4,000.00
    -- tax_adjustment_amount: $2,000.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Instalment_Due_Day_After_Period_End:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Instalment_Due_Day_After_Period_End:
  # El mismo vencimiento un día después del cierre, |2027-01-01|: no está exigido en el período y
  # el importe del período es $0.00 con el pendiente entero, $6,000.00. Este caso y el anterior
  # fijan el corte del cierre por los dos lados.
  definition result.total_consideration equals $15,000.00
  definition result.operation_rent equals $6,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $5,000.00
      -- instalment_due_date: |2027-01-01|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2028-06-30|
    }]
  definition result.operation_accrual_date equals |2026-01-10|
  definition result.last_or_only_instalment_due_date equals |2028-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: $6,000.00
    -- tax_adjustment_amount: $0.00 }
```

### 2.4 Pago anticipado: el total imputa la renta pendiente, el parcial no se inventa

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Early_Realisation_Period_Of_Event:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Early_Realisation_Period_Of_Event:
  # Art. 11.4 ¶3: «se entenderá obtenida, en dicho momento, la renta pendiente de imputación». El
  # suceso total de |2027-05-20| lleva el acumulado al 100 % de la renta ($30,000.00) en ese
  # período: importe 30,000.00 - 15,000.00 = $15,000.00, pendiente $0.00. Sin el suceso el período
  # no tendría nada nuevo exigido y su importe sería $0.00.
  # -- early_realisation_covers_all_deferred_amounts: true (el suceso alcanza a todos los aplazados)
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2027-05-20|
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $15,000.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $15,000.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Early_Realisation_Period_After:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Early_Realisation_Period_After:
  # Período posterior al suceso: nada queda pendiente, así que el importe del período es $0.00 y
  # el pendiente $0.00. La renta no se imputa dos veces (ADR 038 §10.3 y §13.5).
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2028-12-31|
  definition result.previous_period_end_date equals |2027-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2027-05-20|
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $0.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Early_Realisation_Partial:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Early_Realisation_Partial:
  # O-4 / D-10: el endoso, descuento o cobro anticipado que no alcanza a todos los importes
  # aplazados no tiene reparto fijado en el texto, así que el contrato publica
  # `PartialEarlyRealisationNotDeterminable` y ningún importe. No se ofrece ni la renta entera ni la
  # parte proporcional al importe anticipado (ADR 038 §6 y §12 O-4).
  # -- early_realisation_covers_all_deferred_amounts: false (el suceso es parcial)
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2027-05-20|
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.PartialEarlyRealisationNotDeterminable
  assertion result.outcome.amounts = Absent
```

### 2.5 Frontera «superior al año»: el día exacto queda fuera

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Exactly_One_Year_Not_Deferred:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Exactly_One_Year_Not_Deferred:
  # u del umbral «superior al año» (art. 11.4 ¶2): devengo |2026-03-15| y último plazo
  # |2027-03-15|, que es exactamente devengo + 1 año. La comparación es estricta (ADR 003 §2.1),
  # así que el año exacto no es «superior» y la operación no es a plazos: sin cifra.
  definition result.total_consideration equals $10,000.00
  definition result.operation_rent equals $4,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2027-03-15|
    }]
  definition result.operation_accrual_date equals |2026-03-15|
  definition result.last_or_only_instalment_due_date equals |2027-03-15|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.imputation_criterion = Lis_taxable_base.LisImputationCriterion.AccrualNotADeferredOperation
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_One_Year_And_One_Day_Is_Deferred:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_One_Year_And_One_Day_Is_Deferred:
  # u + 1 día: con el último plazo en |2027-03-16| el período transcurrido ya es superior al año
  # (el «u + 0,01» del umbral de fechas) y la operación es a plazos. Nada exigible en el período: el
  # importe es $0.00 y el pendiente $4,000.00.
  definition result.total_consideration equals $10,000.00
  definition result.operation_rent equals $4,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2027-03-16|
    }]
  definition result.operation_accrual_date equals |2026-03-15|
  definition result.last_or_only_instalment_due_date equals |2027-03-16|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: $4,000.00
    -- tax_adjustment_amount: $0.00 }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Leap_Day_Reduces_To_Month_End:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Leap_Day_Reduces_To_Month_End:
  # boundary_dates: devengo el 29 de febrero de un año bisiesto, |2024-02-29|. El año vence el
  # |2025-02-28| porque no hay día equivalente y el art. 5.1 CC manda expirar el último del mes
  # (ADR 003 §2.2). Un último plazo en |2025-02-28| es el año exacto: no es a plazos y no hay cifra.
  definition result.total_consideration equals $10,000.00
  definition result.operation_rent equals $4,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2025-02-28|
    }]
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-02-28|
  definition result.period_end_date equals |2024-12-31|
  definition result.previous_period_end_date equals |2023-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Leap_Day_Plus_One_Day_Is_Deferred:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Leap_Day_Plus_One_Day_Is_Deferred:
  # El día siguiente al vencimiento recortado, |2025-03-01|, ya supera el año del devengo
  # |2024-02-29| y la operación es a plazos. Sin exigibilidad en el período: $0.00 y pendiente
  # $4,000.00.
  definition result.total_consideration equals $10,000.00
  definition result.operation_rent equals $4,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $10,000.00
      -- instalment_due_date: |2025-03-01|
    }]
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-03-01|
  definition result.period_end_date equals |2024-12-31|
  definition result.previous_period_end_date equals |2023-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: $4,000.00
    -- tax_adjustment_amount: $0.00 }
```

### 2.6 Exclusiones con estado propio: componente financiero, opción por el devengo y divisor cero

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Financial_Component:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Financial_Component:
  # O-1 / D-7 (ADR 038 §7 y §12): con componente financiero el núcleo no reparte nada y no publica
  # cifra. El estado lo dice y no se sustituye por un cero que pasaría por renta.
  # -- deferred_price_has_financial_component: true
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $100,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals true
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.FinancialComponentNotSeparable
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Accrual_Election:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Accrual_Election:
  # O-3 / D-9 (ADR 038 §5 y §12): la forma, el plazo y la irrevocabilidad de la opción por el
  # criterio del devengo no están en el texto fijado. Con el hecho a `true` el núcleo no presume la
  # opción: estado propio y sin importe.
  # -- entity_applies_accrual_criterion: true
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $100,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals true
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.AccrualElectionNotAccredited
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Zero_Consideration_Zero_Divisor:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Zero_Consideration_Zero_Divisor:
  # Frontera $0 y zero_divisor del único divisor del ticket (`total_consideration`): con
  # contraprestación $0.00 no hay cobros que repartir y el estado es NotADeferredPriceOperation
  # (ADR 038 §10.5). La lista de vencimientos vacía es el extremo empty_and_singleton_list y su
  # suma ($0.00) coincide con la contraprestación. Ninguna cifra se publica.
  definition result.total_consideration equals $0.00
  definition result.operation_rent equals $0.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals []
  definition result.operation_accrual_date equals |2026-01-10|
  definition result.last_or_only_instalment_due_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.amounts = Absent
```

### 2.7 Calendario incoherente: el estado lo publica en vez de taparlo

Cada caso rompe **una sola** condición —el contrato vence en más de un año, así que la única causa del
estado es la incoherencia declarada— y ninguno publica importe.

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Incoherent_Instalments_Sum:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Incoherent_Instalments_Sum:
  # Los vencimientos suman $90,000.00 y la contraprestación es $100,000.00: el 10 % no vencería
  # nunca y la proporción mentiría. El tope del 100 % no lo detectaría: lo taparía (ADR 038 §3).
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $40,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Incoherent_Last_Instalment:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Incoherent_Last_Instalment:
  # El «último o único plazo» declarado (|2028-03-31|) no es el máximo de los vencimientos
  # (|2028-06-30|), que es la fecha que el art. 11.4 ¶2 usa para el corte del año.
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $40,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $60,000.00
      -- instalment_due_date: |2028-06-30|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Incoherent_Instalment_Before_Accrual:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Incoherent_Instalment_Before_Accrual:
  # Un vencimiento de |2025-12-31| es anterior al devengo de la operación (|2026-02-10|): una
  # exigibilidad anterior al hecho que genera la renta no describe una operación a plazos.
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2025-12-31|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Incoherent_Period_Closes:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Incoherent_Period_Closes:
  # El cierre del período anterior (|2027-12-31|) es posterior al del período que se calcula
  # (|2026-12-31|): los dos extremos de la diferencia de acumulados estarían invertidos.
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2027-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Incoherent_Negative_Instalment:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Incoherent_Negative_Instalment:
  # Un vencimiento de -$1,000.00 compensado con otro de $101,000.00 suma la contraprestación y
  # respeta el máximo, pero un cobro negativo no es una contraprestación exigible (negative_money).
  # El estado lo publica en vez de repartir una proporción imposible.
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: -$1,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $101,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Deferred_Incoherent_Early_Realisation_Before_Accrual:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Oracle_W4IS07_Deferred_Incoherent_Early_Realisation_Before_Accrual:
  # El endoso de |2026-01-05| es anterior al devengo de la operación (|2026-02-10|): no puede
  # imputarse una renta pendiente que aún no existe. Sin cifra.
  definition result.total_consideration equals $100,000.00
  definition result.operation_rent equals $30,000.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $50,000.00
      -- instalment_due_date: |2028-03-31|
    }]
  definition result.operation_accrual_date equals |2026-02-10|
  definition result.last_or_only_instalment_due_date equals |2028-03-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2026-01-05|
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

## 3. Ordinal 2.º del art. 11.3.1.º: registro contable y período de imputación

El precepto compara **períodos impositivos**, no fechas: «Los ingresos y los gastos imputados
contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas en un período
impositivo distinto de aquel en el que proceda su imputación temporal, según lo previsto en los
apartados anteriores, se imputarán en el período impositivo que corresponda de acuerdo con lo
establecido en dichos apartados. No obstante, tratándose de gastos imputados contablemente en dichas
cuentas en un período impositivo posterior a aquel en el que proceda su imputación temporal o de
ingresos imputados en las mismas en un período impositivo anterior, la imputación temporal de unos y
otros se efectuará en el período impositivo en el que se haya realizado la imputación contable,
siempre que de ello no se derive una tributación inferior» (art. 11.3.1.º, párrafo segundo, BOE líneas
406 y 408). Por eso cada fecha entra con el cierre del período al que pertenece
(`accrual_period_end_date` y `accounting_record_period_end_date`) y el conjunto afectado se deriva de
los dos cierres —uno si son iguales, dos sin repetir si no lo son—: el llamador ya no lo declara.

Los casos del par asimétrico se prueban **dos veces**: en el período del devengo y en el del registro
contable. El importe aparece en exactamente uno de los dos, que es la prueba de que no hay doble
imputación. Las cuotas comparadas son datos del llamador con evidencia de cálculo; el `scope` deriva
la prueba de ellas, nunca de las fechas.

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Expense_Later_Accrual_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Expense_Later_Accrual_Period:
  # Art. 11.3.1.º ¶2: gasto de $10,000.00 devengado el |2026-11-30|, fecha que cae en
  # (|2025-12-31|, |2026-12-31|], así que el período del devengo cierra el |2026-12-31| y sólo puede
  # declarar ese cierre. Se contabiliza el |2027-03-31| en pérdidas y ganancias: la fecha cae después
  # de |2026-12-31|, así que su cierre tiene que ser posterior al del período calculado y no anterior
  # a la propia fecha, y |2027-12-31| cumple las dos cosas (es la rama que el párrafo segundo nombra).
  # Los dos
  # cierres son distintos y la dirección es la del precepto —gasto registrado en un período posterior
  # al del devengo—, así que la excepción es material y el conjunto afectado, derivado de los dos
  # cierres, es {|2026-12-31|, |2027-12-31|}: la evidencia trae exactamente esos dos, uno por período.
  # La prueba: en 2026, $2,500.00 por los apartados anteriores contra $2,500.00 siguiendo el registro
  # contable; en 2027, $2,500.00 contra $3,500.00. Ninguna comparación tributa menos siguiendo el
  # registro contable → `ProvenNoLowerTaxation`, la excepción opera y el ítem se imputa en el período
  # del registro contable (2027). En el período que se calcula no hay importe que deducir.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $3,500.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInAnotherPeriod
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionApplied }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Expense_Later_Record_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Expense_Later_Record_Period:
  # El mismo ítem visto desde el período del registro contable, que ahora es el que se calcula:
  # |2027-12-31|, con |2026-12-31| como cierre anterior. El devengo (|2026-11-30|) no cae en el
  # período que se calcula —no está en (|2026-12-31|, |2027-12-31|]— y declara el cierre
  # |2026-12-31|: no es posterior al cierre anterior del período calculado y no es anterior a la
  # propia fecha. El registro (|2027-03-31|) sí cae en (|2026-12-31|, |2027-12-31|], así que su cierre
  # es |2027-12-31|. Conjunto afectado: los mismos dos períodos, y la evidencia los trae una sola vez
  # cada uno.
  # La prueba no cambia (2026: $2,500.00 contra $2,500.00; 2027: $2,500.00 contra $3,500.00) →
  # `ProvenNoLowerTaxation`, la excepción opera y aquí sí se deduce el gasto entero, $10,000.00, con
  # la calificación `ImputedInPeriodByAccountingRecord`. La suma de los importes de los dos períodos
  # es $10,000.00, no $20,000.00.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $3,500.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $10,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccountingRecord
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionApplied }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Expense_Lower_Taxation_Accrual_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Expense_Lower_Taxation_Accrual_Period:
  # La prueba **negativa**: en el período |2027-12-31| seguir el registro contable tributa menos
  # (cuota $2,000.00 contra $2,500.00), así que «siempre que de ello no se derive una tributación
  # inferior» no se cumple, la excepción no opera y manda la regla general del apartado 1. El gasto se
  # imputa en el período de su devengo —el que se calcula, |2026-12-31|— y en él se deduce entero. El
  # rechazo es por tributación inferior (`ProvenLowerTaxation`), no por falta de prueba.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,000.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $10,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccrual
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionRejectedLowerTaxation }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Expense_Lower_Taxation_Record_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Expense_Lower_Taxation_Record_Period:
  # El mismo ítem con la prueba negativa, evaluado en el período del registro contable (el que se
  # calcula aquí: |2027-12-31|, cierre anterior |2026-12-31|): no se deduce nada allí, porque la
  # imputación es la del devengo. El importe vuelve a aparecer una sola vez en la serie.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,000.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInAnotherPeriod
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionRejectedLowerTaxation }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Evidence_Incomplete:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Evidence_Incomplete:
  # La excepción es material —gasto registrado en un período posterior al del devengo, con registro
  # efectivo— y la evidencia solo trae la comparación de |2026-12-31|: falta el período afectado
  # |2027-12-31|, el del registro contable, y sin su cuota el expediente no permite comparar las dos
  # liquidaciones del período. Faltar no se presume: el estado es
  # `ImputationEvidenceIncomplete`, la prueba es `ProofNotAvailable` y no hay determinación. La
  # ausencia de prueba no es la prueba negativa.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Evidence_Duplicated_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Evidence_Duplicated_Period:
  # El período |2026-12-31| comparece dos veces y el |2027-12-31| ninguna. Un período repetido no es
  # una comparación más: la evidencia no cubre todos los períodos afectados y repite uno, así que el
  # estado es `ImputationEvidenceIncomplete`, sin determinación.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $3,500.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Evidence_Missing_Accrual_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Evidence_Missing_Accrual_Period:
  # Al conjunto afectado {|2026-12-31|, |2027-12-31|} le falta ahora el período **del devengo**: la
  # evidencia solo trae |2027-12-31| (con la mejor cuota posible, $1,000.00 contra $2,500.00). Una
  # comparación sola, aunque favorezca al contribuyente, no acredita la prueba del párrafo segundo: el
  # estado es `ImputationEvidenceIncomplete`, la prueba es `ProofNotAvailable` y la determinación es
  # `Absent`. No se publica cifra ni se decide la excepción con medio expediente.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $1,000.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Evidence_Unaffected_Period_Only:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Evidence_Unaffected_Period_Only:
  # Un período que no es de ninguna de las dos fechas, y solo él: la evidencia trae |2028-12-31| con
  # cuota inferior siguiendo el registro contable ($1,000.00 contra $2,500.00). No es el período del
  # devengo (|2026-12-31|) ni el del registro contable (|2027-12-31|), así que no hay ninguno de los
  # dos afectados y el estado es `ImputationEvidenceIncomplete` con la determinación `Absent`. Que el
  # ejercicio ajeno tribute menos no puede mover la deducción de este período.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2028-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $1,000.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Evidence_Unaffected_Period_In_Addition:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Evidence_Unaffected_Period_In_Addition:
  # El caso material de dos períodos —gasto devengado el |2026-11-30| (período |2026-12-31|) y
  # registrado el |2027-03-31| (período |2027-12-31|), en el período que se calcula— con la evidencia
  # completa **más** una comparación de |2028-12-31| cuya cuota siguiendo el registro contable es la
  # inferior de todas ($1,000.00 contra $2,500.00). Sobra un período: la prueba del párrafo segundo se
  # forma período a período entre los dos afectados y el ejercicio ajeno no puede decidir el período
  # del ítem. El contrato publica `ImputationEvidenceIncomplete`, `ProofNotAvailable` y
  # `determination` `Absent`, aunque las dos comparaciones que sí importan no acrediten tributación
  # inferior: la evidencia no es la que pide el precepto.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $3,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2028-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $1,000.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Evidence_Repeated_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Evidence_Repeated_Period:
  # Los dos períodos afectados están, pero |2027-12-31| comparece dos veces (la segunda con cuota
  # $1,000.00 siguiendo el registro contable). Conjunto afectado = {|2026-12-31|, |2027-12-31|}: cada
  # período comparece una sola vez y ninguna comparación sobra ni falta. Un período repetido no es una
  # comparación más y aquí, además, la repetición introduce una cuota que no existe en el expediente
  # acreditado: `ImputationEvidenceIncomplete`, sin determinación.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $3,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $1,000.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Not_Material_No_Evidence_Needed:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Not_Material_No_Evidence_Needed:
  # Gasto contabilizado **antes** de su devengo: registro el |2026-12-15| (período |2026-12-31|) y
  # devengo el |2027-02-28| (fecha posterior al período que se calcula, con cierre |2027-12-31|). Es
  # la dirección contraria a la del ¶2 —el precepto sólo alcanza a gastos registrados en un período
  # posterior—, así que no hay excepción que acreditar, los cierres son distintos pero la excepción no
  # es material y la falta de evidencia no impide determinar el período. La lista vacía es el extremo
  # `empty_and_singleton_list`: no se pide prueba de cuotas. El gasto va al período de su devengo
  # (2027) y en el que se calcula no hay importe.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2027-02-28|
  definition result.accrual_period_end_date equals |2027-12-31|
  definition result.accounting_record_date equals |2026-12-15|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInAnotherPeriod
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Same_Period_Both_Facts_Prior:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Same_Period_Both_Facts_Prior:
  # Los dos hechos del mismo período impositivo, y ese período anterior al que se calcula: gasto
  # devengado el |2024-11-15| y registrado el |2024-12-20|, los dos con cierre |2024-12-31| (las dos
  # fechas no caen en (|2025-12-31|, |2026-12-31|], sus cierres no son posteriores a |2025-12-31| y no
  # son anteriores a cada fecha). Con los dos cierres iguales el conjunto afectado se deriva como un
  # solo período y el ítem no está «imputado contablemente [...] en un período impositivo distinto de
  # aquel en el que proceda su imputación temporal», que es el supuesto del párrafo segundo del art.
  # 11.3.1.º: no hay excepción que acreditar ni comparación de cuotas que pedir.
  # Decide la regla general del apartado 1 del art. 11.1 —«se imputarán al período impositivo en que
  # se produzca su devengo»—, y el devengo es del período que cierra el |2024-12-31|. En el período
  # que se calcula (|2026-12-31|) no queda gasto deducible: $0.00 y `ImputedInAnotherPeriod`. Una
  # misma cifra de gasto no puede deducirse dos veces sólo porque su registro contable sea de un día
  # distinto del devengo.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-11-15|
  definition result.accrual_period_end_date equals |2024-12-31|
  definition result.accounting_record_date equals |2024-12-20|
  definition result.accounting_record_period_end_date equals |2024-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInAnotherPeriod
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Non_Calendar_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Non_Calendar_Period:
  # El período impositivo no tiene por qué coincidir con el año natural (art. 27.2 y art. 28: el
  # impuesto se devenga el último día del período impositivo). Aquí el período que se calcula cierra el
  # |2027-03-31| y el anterior el |2026-03-31|. El gasto se devenga el |2026-02-10|, que no cae en el
  # período que se calcula (|2026-03-31|, |2027-03-31|]: su cierre es |2026-03-31|,
  # que no es posterior al cierre anterior ni anterior a la fecha. Se registra el |2026-11-05|, que sí
  # cae en el período que se calcula, así que su cierre es |2027-03-31|.
  # Los cierres son distintos y la dirección es la del precepto (gasto registrado en un período
  # posterior al del devengo): la excepción es material y la evidencia trae una comparación por cada
  # período afectado, {|2026-03-31|, |2027-03-31|}. En el período del devengo la cuota no baja
  # siguiendo el registro contable ($2,500.00 contra $2,500.00) y en el del registro tampoco
  # ($3,000.00 contra $3,100.00) → `ProvenNoLowerTaxation`, la excepción opera y el gasto se deduce
  # entero en el período en que se contabilizó, que es el que se calcula. El corte del año natural no
  # interviene en ninguna decisión.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-02-10|
  definition result.accrual_period_end_date equals |2026-03-31|
  definition result.accounting_record_date equals |2026-11-05|
  definition result.accounting_record_period_end_date equals |2027-03-31|
  definition result.period_end_date equals |2027-03-31|
  definition result.previous_period_end_date equals |2026-03-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-03-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-03-31|
      -- quota_under_preceding_apartados: $3,000.00
      -- quota_under_accounting_record: $3,100.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $10,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccountingRecord
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionApplied }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Income_Earlier_Record_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Income_Earlier_Record_Period:
  # Ingreso de $10,000.00 devengado el |2027-04-30| (período |2027-12-31|) y contabilizado antes, el
  # |2026-12-20| (período |2026-12-31|, el que se calcula): es la otra dirección de la excepción
  # —«ingresos imputados en las mismas en un período impositivo anterior»—. Con la prueba de no
  # tributación inferior superada (2026: $2,500.00 contra $2,500.00; 2027: $2,500.00 contra
  # $3,500.00), el ingreso se integra en el período del registro contable, que es éste.
  definition result.item_is_expense equals false
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2027-04-30|
  definition result.accrual_period_end_date equals |2027-12-31|
  definition result.accounting_record_date equals |2026-12-20|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $3,500.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $10,000.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccountingRecord
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionApplied }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Income_Earlier_Accrual_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Income_Earlier_Accrual_Period:
  # El mismo ingreso en el período de su devengo (el que se calcula: |2027-12-31|, cierre anterior
  # |2026-12-31|): no se integra allí, porque la excepción lo llevó al período del registro contable.
  # Ninguna doble integración: el importe de la serie sigue siendo $10,000.00.
  definition result.item_is_expense equals false
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2027-04-30|
  definition result.accrual_period_end_date equals |2027-12-31|
  definition result.accounting_record_date equals |2026-12-20|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $3,500.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInAnotherPeriod
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionApplied }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Expense_Earlier_Record_General_Rule:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Expense_Earlier_Record_General_Rule:
  # Dirección contraria para un gasto: contabilizado el |2026-02-28| y devengado el |2026-06-30|. Las
  # dos fechas caen en (|2025-12-31|, |2026-12-31|], así que las dos declaran el mismo cierre,
  # |2026-12-31|: el ítem está en el mismo período impositivo y el supuesto del párrafo segundo —que
  # exige un período de registro distinto del del devengo— no se da. No hay prueba de cuotas que pedir
  # (lista vacía) y manda la regla general: el gasto se imputa en el período de su devengo, que es
  # este, y se deduce entero.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-02-28|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $10,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccrual
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Income_Later_Record_General_Rule:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Income_Later_Record_General_Rule:
  # La dirección contraria para un ingreso: devengado el |2026-06-30| y contabilizado después, el
  # |2026-11-30|, las dos fechas en el período que cierra el |2026-12-31|. Mismo período impositivo
  # (cierres iguales) → tampoco es el supuesto del párrafo segundo, que sólo adelanta ingresos
  # contabilizados en un período anterior: el ingreso se integra en el período de su devengo, que es
  # el que se calcula.
  definition result.item_is_expense equals false
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-11-30|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $10,000.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccrual
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Reserve_With_Norm:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Reserve_With_Norm:
  # Art. 11.3.1.º ¶1: la cuenta de reservas vale como registro «si así lo establece una norma legal o
  # reglamentaria». Con la norma acreditada, el gasto de $5,000.00 devengado y contabilizado el
  # |2026-07-31| (mismo período, cierre |2026-12-31| en las dos fechas) es deducible en el período.
  definition result.item_is_expense equals true
  definition result.item_amount equals $5,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ReserveAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-07-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $5,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccrual
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Reserve_Without_Norm:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Reserve_Without_Norm:
  # La misma reserva sin norma legal o reglamentaria que la establezca: el registro no es efectivo,
  # el requisito del ¶1 no se cumple y el gasto no es fiscalmente deducible
  # (`ExpenseNotDeductible`). No hay importe que llevar a la base.
  definition result.item_is_expense equals true
  definition result.item_amount equals $5,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ReserveAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-07-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ExpenseNotDeductible
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Expense_Not_Recorded:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Expense_Not_Recorded:
  # Gasto que no se ha imputado contablemente en ninguna de las dos cuentas del ¶1: «No serán
  # fiscalmente deducibles los gastos que no se hayan imputado contablemente…». Estado determinado con
  # la calificación `ExpenseNotDeductible` y sin importe deducible.
  # Sin registro contable la fecha de imputación contable no existe: se usa la del devengo —en el
  # período que se calcula, así que su cierre es |2026-12-31|— para no inventar una fecha ajena al
  # ítem, y las dos fechas quedan en el mismo período.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.NotRecordedInAccounts
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-05-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ExpenseNotDeductible
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Freely_Depreciable_Exception:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Freely_Depreciable_Exception:
  # La excepción del ¶1: «a excepción de lo previsto en esta Ley respecto de los elementos
  # patrimoniales que puedan amortizarse libremente o de forma acelerada». El gasto no está
  # registrado contablemente y aun así es deducible en el período de su devengo ($10,000.00), porque
  # el precepto levanta el requisito de registro para esos elementos.
  # -- freely_or_accelerated_depreciable_asset: true
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.NotRecordedInAccounts
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals true
  definition result.accrual_date equals |2026-05-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-05-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $10,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccrual
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Zero_Amount:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Zero_Amount:
  # Frontera $0 del importe del ítem: el gasto de $0.00 devengado y contabilizado el |2026-05-31| se
  # imputa en el período y su importe deducible es $0.00. El cero es la cifra legal del gasto, no un
  # estado: el estado es determinado.
  definition result.item_is_expense equals true
  definition result.item_amount equals $0.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-05-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccrual
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_One_Cent_Amount:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_One_Cent_Amount:
  # u + 0,01 del umbral $0: el mismo gasto con $0.01 se deduce por $0.01. Es la frontera que
  # distingue «no hay gasto» de «no hay cifra».
  definition result.item_is_expense equals true
  definition result.item_amount equals $0.01
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-05-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.01
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInPeriodByAccrual
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Dates_Incoherent:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Dates_Incoherent:
  # El cierre del período anterior (|2027-12-31|) es posterior al del período que se calcula
  # (|2026-12-31|): con las fechas incoherentes no se publica importe ni calificación. El estado no
  # se sustituye por un cero (ADR 038 §10.8 y §16.2).
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-05-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2027-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDatesIncoherent
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Invalid_Close_Inside_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Invalid_Close_Inside_Period:
  # Un cierre declarado que no es real: el devengo cae el |2026-05-31|, dentro de
  # (|2025-12-31|, |2026-12-31|], así que pertenece al período que se calcula y su cierre sólo puede
  # ser |2026-12-31|; declara |2026-06-30|, un cierre que no es el del período al que la fecha
  # pertenece. La fecha no puede declarar un cierre que no es el suyo: `ImputationDatesIncoherent`, y
  # la determinación es `Absent`. El registro contable (|2026-05-31|, cierre |2026-12-31|) sí es
  # coherente, y la evidencia vacía no cambia nada: primero se comprueba que las fechas pertenecen a
  # los períodos que declaran.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.accrual_period_end_date equals |2026-06-30|
  definition result.accounting_record_date equals |2026-05-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDatesIncoherent
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Invalid_Close_Before_Date:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Invalid_Close_Before_Date:
  # Un cierre anterior a la propia fecha: el registro contable es del |2027-03-31| y declara cierre
  # |2027-01-31|, un período que habría cerrado antes de que el hecho se produjera. La fecha cae
  # después de |2026-12-31|, así que la rama de posición le pide un cierre posterior al del período
  # calculado —y |2027-01-31| lo es—, pero una fecha no pertenece a un período que cerró antes que
  # ella: el cierre anterior a la propia fecha está excluido por la regla de pertenencia («una fecha
  # tiene que pertenecer de verdad al período que declara»), que es la misma condición que la tercera
  # rama escribe para el pasado. `ImputationDatesIncoherent` y determinación `Absent`, aunque la
  # evidencia traiga las dos comparaciones que serían las afectadas.
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-01-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $2,500.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-01-31|
      -- quota_under_preceding_apartados: $2,500.00
      -- quota_under_accounting_record: $3,500.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDatesIncoherent
  assertion result.outcome.determination = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS07_Imputation_Item_In_Previous_Period:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Oracle_W4IS07_Imputation_Item_In_Previous_Period:
  # ¶2: un ingreso de $10,000.00 devengado y contabilizado el |2025-11-30| pertenece al período
  # anterior al que se calcula —los dos cierres son |2025-12-31|, iguales al cierre anterior del
  # período calculado—, así que en éste no se integra nada y la calificación es
  # `ImputedInAnotherPeriod`. Mismo período impositivo → sin excepción que acreditar, la falta de
  # evidencia no bloquea.
  definition result.item_is_expense equals false
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals Lis_taxable_base.LisAccountingRecord.ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2025-11-30|
  definition result.accounting_record_period_end_date equals |2025-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: Lis_taxable_base.LisImputationOutcome.ImputedInAnotherPeriod
    -- exception_status: Lis_taxable_base.LisAccountingRecordExceptionStatus.AccountingRecordExceptionNotApplicable }
```

## 4. Cobertura de las fronteras y de las clases de entrada del ticket

| Umbral del ticket | Puntos probados | Casos |
| :--- | :--- | :--- |
| `$0` (art. 10.1 base negativa, art. 26.1 límite, art. 11.4 cobros exigibles cero) | base `-$105,000.00` con compensación `$0.00`; compensación `$0.01`; cobros exigibles `$0.00` en el período; contraprestación `$0.00` con lista vacía; importe del ítem `$0.00` y `$0.01` | `Base_Negative_Preserved_Zero_Offset`, `Base_Offset_One_Cent`, `Deferred_Loss_No_Due_Instalment`, `Deferred_Zero_Consideration_Zero_Divisor`, `Imputation_Zero_Amount`, `Imputation_One_Cent_Amount` |
| `1 año` (art. 11.4 ¶2) | año exacto → no a plazos; año y un día → a plazos; 29 de febrero bisiesto → 28 de febrero (año exacto) y 1 de marzo (a plazos); vencimiento en el cierre y al día siguiente | `Deferred_Exactly_One_Year_Not_Deferred`, `Deferred_One_Year_And_One_Day_Is_Deferred`, `Deferred_Leap_Day_Reduces_To_Month_End`, `Deferred_Leap_Day_Plus_One_Day_Is_Deferred`, `Deferred_Instalment_Due_On_Period_End`, `Deferred_Instalment_Due_Day_After_Period_End` |

| Frontera del ordinal 2.º (art. 11.3.1.º ¶2; no es un umbral monetario) | Puntos probados | Casos |
| :--- | :--- | :--- |
| conjunto afectado derivado de los dos cierres | cierres iguales en el período calculado → un período y ninguna prueba de cuotas; cierres iguales en un período anterior → un período y el ítem fuera; cierres distintos con la dirección del precepto → dos períodos y evidencia exacta | `Imputation_Expense_Earlier_Record_General_Rule`, `Imputation_Income_Later_Record_General_Rule`, `Imputation_Reserve_With_Norm`, `Imputation_Zero_Amount`, `Imputation_One_Cent_Amount`, `Imputation_Same_Period_Both_Facts_Prior`, `Imputation_Item_In_Previous_Period`, `Imputation_Expense_Later_Accrual_Period`, `Imputation_Expense_Later_Record_Period`, `Imputation_Income_Earlier_Record_Period`, `Imputation_Income_Earlier_Accrual_Period`, `Imputation_Non_Calendar_Period` |
| evidencia distinta del conjunto afectado | falta el período del devengo; falta el del registro contable; período repetido (con y sin el otro); un período ajeno solo; un período ajeno además de los dos | `Imputation_Evidence_Missing_Accrual_Period`, `Imputation_Evidence_Incomplete`, `Imputation_Evidence_Duplicated_Period`, `Imputation_Evidence_Repeated_Period`, `Imputation_Evidence_Unaffected_Period_Only`, `Imputation_Evidence_Unaffected_Period_In_Addition` |
| dirección asimétrica y prueba negativa | la excepción opera y el ítem va al registro contable; la prueba negativa la rechaza y el ítem vuelve al devengo; las dos direcciones contrarias no son la excepción | `Imputation_Expense_Later_Accrual_Period`, `Imputation_Expense_Lower_Taxation_Accrual_Period`, `Imputation_Expense_Lower_Taxation_Record_Period`, `Imputation_Not_Material_No_Evidence_Needed` |
| cierre declarado que no es el del período de la fecha | fecha dentro del período calculado con otro cierre; cierre anterior a la propia fecha; cierres del período calculado invertidos | `Imputation_Invalid_Close_Inside_Period`, `Imputation_Invalid_Close_Before_Date`, `Imputation_Dates_Incoherent` |
| Clase de entrada | Evidencia |
| :--- | :--- |
| `negative_money` | `-$120,000.00` (resultado contable), `-$8,000.00` (renta), `-$1,000.00` (vencimiento), `-$1.00` y `-$10,000.00` (ajustes) |
| `zero_divisor` | `total_consideration = $0.00` con `instalments = []`; `prior_period_loss_offset = $0.00` |
| `empty_and_singleton_list` | `instalments = []`, `no_lower_taxation_evidence = []`, y listas de un solo ajuste, de un solo vencimiento y de una sola comparación |
| `boundary_dates` | `\|2026-12-31\|` como vencimiento y como cierre, `\|2024-02-29\|` (29 de febrero bisiesto), `\|2025-02-28\|`, `\|2027-01-01\|`, y en el ordinal 2.º los cierres `\|2024-12-31\|`, `\|2026-03-31\|` y `\|2027-03-31\|` (período que no es el año natural), `\|2027-12-31\|` como cierre posterior y `\|2026-06-30\|` y `\|2027-01-31\|` como cierres declarados falsos |

## 5. Límites de esta entrega

1. **No hay cifra del módulo en este fichero.** El módulo es todavía el esqueleto cableado con la
   `catala-metadata` congelada: `clerk typecheck` comprueba que estos `scopes` encajan con el
   contrato, y `clerk test` no puede dar un resultado con sentido hasta que exista implementación.
   Por eso la puerta declarada de esta entrega es el `typecheck` y el cruce real queda para la
   verificación posterior; no se declara ninguna prueba en verde que no se haya ejecutado.
2. **Lo que este fichero no prueba, y por qué.** (a) La combinación de las dos certificaciones
   ausentes en `LisTaxableBase`, porque el contrato no fija qué estado prevalece. (b) Qué
   `imputation_criterion` acompaña a los estados no deterministas del art. 11.4 —componente
   financiero, opción por el devengo, anticipo parcial e incoherencia—: solo se asevera en la
   operación no aplazada (`AccrualNotADeferredOperation`) y en la determinista
   (`DueInstalmentsOfDeferredPrice`), que son los dos únicos casos que el contrato nombra. (c) La
   reversión de los arts. 11.5 y 11.6: no es una entrada de este contrato (ADR 039 §5 y ADR 038
   §17.3) y no se puede probar aquí; que el llamador no certifique completo un agregado al que le
   falta una reversión aplicable es un hecho suyo que el `scope` no puede verificar (ADR 038
   §17.9).
3. **Lo que el contrato no fija del ordinal 2.º en r6 y r7.** (a) `lower_taxation_proof` cuando la
   excepción **no** es material: el contrato dice que no se pide prueba de cuotas y no dice qué valor
   publica el campo, que no es opcional. Aquí se asevera `ProofNotAvailable` —no se ha acreditado
   ninguna comparación, y la enumeración describe ese estado como «no acredita nada» y distinto de la
   prueba negativa—, y los casos afectados son
   `Imputation_Not_Material_No_Evidence_Needed`, `Imputation_Same_Period_Both_Facts_Prior`,
   `Imputation_Item_In_Previous_Period`, `Imputation_Expense_Earlier_Record_General_Rule`,
   `Imputation_Income_Later_Record_General_Rule` y los de registro no efectivo. (b) Qué valor publica
   `lower_taxation_proof` y `determination` cuando las fechas son incoherentes: aquí solo se asevera
   `ImputationDatesIncoherent` y `determination = Absent`. (c) La pertenencia de una fecha a su
   período: la duda que este fichero declaró con la r6 —la regla se leía como una conjunción que
   dejaba sin cierre toda fecha posterior al período calculado, contra el art. 11.3.1.º ¶2, que nombra
   los «gastos imputados contablemente en dichas cuentas en un período impositivo posterior»— quedó
   **resuelta por el Planner en la r7** (ADR 038 §18.1): la regla se declara por ramas y este fichero
   ya estaba calculado con esa lectura, así que ningún caso cambia. Los tres casos de incoherencia lo
   son ahora por razones que la r7 escribe: un cierre dentro del período calculado para una fecha que
   no cae en él (`Imputation_Invalid_Close_Inside_Period`), un cierre anterior a la propia fecha
   (`Imputation_Invalid_Close_Before_Date`) y los cierres del período calculado invertidos
   (`Imputation_Dates_Incoherent`).
4. **Ningún caso se ha ajustado a una ejecución.** Las cifras están calculadas a mano con las reglas
   del apartado 0; si al cruzarlas con la implementación discrepan, el hallazgo se escala con el
   cierre del rol.
