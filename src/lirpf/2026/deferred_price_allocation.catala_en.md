> Module Deferred_price_allocation
> Using Fiscal_types

# ART-14-2-D — Reparto por exigibilidad del precio aplazado (art. 14.2.d) LIRPF)

- Fuente: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (LIRPF, art. 14), fijada en `sources/MANIFEST.json`.
- Contrato: `docs/ADR/060-recongelado-art-14-2-d-exigibilidad-y-redondeo-acumulado.md`, recongelado **r2.4** (r2.1 pasó
  el ejercicio de contexto a `input tax_year`, r2.2 limitó `ElectionNotAccredited` a las operaciones a plazo, r2.3
  precisó `IncomeNotDetermined`, la lista vacía y el orden de las exclusiones, y r2.4 limitó del mismo modo los dos
  supuestos del art. 14.2.d; ninguna de las cuatro tocó el bloque). El bloque `catala-metadata` de §2 es copia byte a
  byte del que congela ese ADR (`sha256`
  `2baa96cf434a8a68d5d94f5769f6999b0353b630050871161f604e0849dfbb53`) y no se edita.
- Todo el texto en español de §1 es copia literal del BOE: no se resume ni se parafrasea (`AGENTS.md` §1.1). Las
  explicaciones propias van como viñetas.
- Este *scope* **no publica cuota**: reparte una renta ya determinada por otro contrato (`Capital_gains_rules`,
  art. 37.1.b, o el *scope* de la renta de que se trate) entre los ejercicios en que el precio se hace exigible. La base
  del ahorro y el tramo son de `Tax_bases_integration` y `State_gross_tax`.

## 1. Texto literal (copia del BOE fijado; no se resume)

###### Artículo 14. Imputación temporal.

1\. Regla general.

c) Las ganancias y pérdidas patrimoniales se imputarán al período impositivo en que tenga lugar la alteración patrimonial.

2\. Reglas especiales.

d) En el caso de operaciones a plazos o con precio aplazado, el contribuyente podrá optar por imputar proporcionalmente las rentas obtenidas en tales operaciones, a medida que se hagan exigibles los cobros correspondientes. Se considerarán operaciones a plazos o con precio aplazado aquellas cuyo precio se perciba, total o parcialmente, mediante pagos sucesivos, siempre que el período transcurrido entre la entrega o la puesta a disposición y el vencimiento del último plazo sea superior al año.

Cuando el pago de una operación a plazos o con precio aplazado se hubiese instrumentado, en todo o en parte, mediante la emisión de efectos cambiarios y éstos fuesen transmitidos en firme antes de su vencimiento, la renta se imputará al período impositivo de su transmisión.

En ningún caso tendrán este tratamiento, para el transmitente, las operaciones derivadas de contratos de rentas vitalicias o temporales. Cuando se transmitan bienes y derechos a cambio de una renta vitalicia o temporal, la ganancia o pérdida patrimonial para el rentista se imputará al período impositivo en que se constituya la renta.

3\. En el supuesto de que el contribuyente pierda su condición por cambio de residencia, todas las rentas pendientes de imputación deberán integrarse en la base imponible correspondiente al último período impositivo que deba declararse por este impuesto, en las condiciones que se fijen reglamentariamente, practicándose, en su caso, autoliquidación complementaria, sin sanción ni intereses de demora ni recargo alguno.

Cuando el traslado de residencia se produzca a otro Estado miembro de la Unión Europea, el contribuyente podrá optar por imputar las rentas pendientes conforme a lo dispuesto en el párrafo anterior, o por presentar a medida en que se vayan obteniendo cada una de las rentas pendientes de imputación, una autoliquidación complementaria sin sanción, ni intereses de demora ni recargo alguno, correspondiente al último período que deba declararse por este Impuesto. La autoliquidación se presentará en el plazo de declaración del período impositivo en el que hubiera correspondido imputar dichas rentas en caso de no haberse producido la pérdida de la condición de contribuyente.

## 2. La `catala-metadata` congelada por el ADR 060 (r2.4)

- Se reproduce tal cual. El ejercicio que se liquida entra como `input tax_year content integer`: el período impositivo
  no se redeclara aquí, igual que en `Exemptions_and_accrual.TemporalImputation`.

```catala-metadata
declaration structure PriceInstalment:
  # Art. 14.2.d), párrafo primero: el plazo es exigible en su vencimiento, no en la fecha en que se
  # cobra.
  data due_date content date
  data instalment_amount content money

declaration structure PriceCollection:
  # Calendario de caja: hecho distinto del vencimiento y sin efecto sobre la imputación.
  data collection_date content date
  data collected_amount content money

declaration enumeration DeferredAllocationElection:
  # Art. 14.2.d): «podrá optar». `ElectionNotAccredited` es la opción desconocida y no se lee como
  # ninguna de las dos ramas.
  -- ElectionExercised
  -- ElectionNotExercised
  -- ElectionNotAccredited

declaration enumeration CashCalendarAccreditation:
  # La caja solo se publica si consta acreditada; si no consta, no se publica un cero.
  -- CashCalendarAccredited
  -- CashCalendarNotAccredited

declaration enumeration DeferredAllocationStatus:
  # Estados del art. 14.2.d). Solo `DeferredAllocationComputed` e `IncomeImputedAtAlterationYear`
  # llevan importes; el resto no es una cifra y no se puede consumir como renta.
  -- DeferredAllocationComputed
  -- IncomeImputedAtAlterationYear
  -- IncomeNotDetermined
  -- ElectionNotAccredited
  -- PriceNotPositive
  -- NoInstalment
  -- InstalmentAmountNegative
  -- TotalPriceMismatch
  -- DeliveryNotCoherent
  -- CalendarNotOrdered
  -- CashCalendarAmountNegative
  -- TemporalImputationFactsIncoherent
  -- BillsOfExchangeRuleNotModeled
  -- LifeAnnuityConsiderationNotModeled
  -- ResidencyChangeNotModeled

declaration structure DeferredAllocationAmounts:
  # Importes del período. `cash_collected_in_period` y `cash_gap_through_period` son caja y solo
  # existen si `cash_calendar` es `CashCalendarAccredited`.
  data income_imputable_to_period content money
  data income_imputable_through_period content money
  data income_pending_after_period content money
  data cash_collected_in_period content optional of money
  data cash_gap_through_period content optional of money

declaration structure DeferredAllocationOutcome:
  # Resultado discriminado: `amounts` es `Absent` en todo estado distinto de los dos que publican
  # importe.
  data allocation_status content DeferredAllocationStatus
  data amounts content optional of DeferredAllocationAmounts

declaration scope DeferredPriceIncomeAllocation:
  # Ejercicio que se liquida. Se consume como hecho y no se redeclara el período impositivo
  # (`Fiscal_types.TaxPeriod` es de `TaxPeriod`, no de este contrato), igual que en
  # `Exemptions_and_accrual.TemporalImputation`.
  input tax_year content integer
  input total_income content optional of money
  input total_price content money
  input delivery_date content date
  input temporal_imputation_imputed_tax_year content integer
  input temporal_imputation_deferral_exceeds_one_year content boolean
  input election content DeferredAllocationElection
  input instalments content list of PriceInstalment
  input cash_calendar content CashCalendarAccreditation
  input collections content list of PriceCollection
  input bills_of_exchange_transmitted_before_maturity content boolean
  input consideration_is_life_or_temporary_annuity content boolean
  input loses_residence_before_full_imputation content boolean
  output outcome content DeferredAllocationOutcome
```

## 3. Notas de modelado (propias, no son texto legal)

- **Exigible, no cobrado.** El precepto reparte «a medida que se hagan exigibles los cobros»: manda el vencimiento
  (`due_date`), no la caja. `collections` y `cash_calendar` se publican aparte y **no** mueven ni un céntimo de la renta
  imputada (invariante I7 del ADR §4).
- **Redondeo acumulado por año.** No se prorratea plazo a plazo ni se da el residuo al último año. Cada año toma la
  diferencia de dos acumulados ya redondeados: `acumulado(f) = total_income × (exigible_hasta(f) / total_price)` es un
  **único** producto `money × decimal` (ADR 003 §3.d) y el importe del período es una **resta exacta** de `money`. Así la
  serie telescopa (`Σ = total_income`) sin importes negativos (el contraejemplo del ADR §5.4: renta `$0.02`, precio
  `$0.04` en cuatro plazos de `$0.01` da 0,01 / 0,00 / 0,01 / 0,00). Es la técnica de `LisDeferredPriceOperation`
  (`src/lis/2026/lis_taxable_base.catala_en.md`, ADR 038 §10.3), no su regla: aquí la proporción es del art. 14.2.d).
- **Precedencia de estados.** El estado se publica siempre y su orden decide cuál se nombra cuando coinciden dos
  bloqueos: (1) incoherencia con `TemporalImputation`; (2) guardas del calendario en el orden del ADR §3.3 —
  `PriceNotPositive`, `NoInstalment`, `InstalmentAmountNegative`, `TotalPriceMismatch`, `DeliveryNotCoherent`,
  `CalendarNotOrdered`, `CashCalendarAmountNegative`—; (3) `ElectionNotAccredited`, **solo si la operación es a plazo**
  (ADR 060 r2.2: sin plazo superior al año, el art. 14.2.d no llega a aplicarse, no hay opción que ejercer y manda el
  art. 14.1.c con independencia de la opción); (4) `IncomeNotDetermined`; (5) supuestos excluidos:
  `BillsOfExchangeRuleNotModeled` y `LifeAnnuityConsiderationNotModeled`, **solo si la operación es a plazo** (ADR 060
  r2.4: los dos son párrafos del art. 14.2.d y sin plazo superior al año no hay tratamiento especial que excluir), y
  `ResidencyChangeNotModeled`, que es del art. 14.3 y no depende de esa condición; (6) desenlace
  `IncomeImputedAtAlterationYear` o `DeferredAllocationComputed`.
- **Ningún estado inventa un importe.** `amounts` es `Absent` en los trece estados que no publican cifra (I8); no hay
  `$0` de relleno, ni `assertion` que sustituya un estado, ni reparto a partes iguales por número de plazos.
- **Sin vencimientos no hay condición que recalcular.** La condición del art. 14.2.d) se recalcula con
  `ultimo > Date.add_round_down of delivery_date, 1 year` sobre el máximo `due_date` de la lista; con la lista vacía no hay
  «vencimiento del último plazo» que comparar, así que la incoherencia con `TemporalImputation` se mide solo sobre el año
  de la alteración y el bloqueo que se publica es `NoInstalment` (ADR §3.3 r2.3 y §6, clase E15).
- **La renta ausente se nombra siempre.** `IncomeNotDetermined` no depende del plazo: sin renta no hay ni reparto ni
  imputación en la alteración que publicar, así que el estado es el mismo en una operación a plazo y fuera de ella
  (ADR §3.3 r2.3).
- **Caja acreditada, caja publicada.** Con `CashCalendarAccredited` se publican los dos importes de caja en los dos
  estados que llevan importes —`DeferredAllocationComputed` e `IncomeImputedAtAlterationYear`, porque la caja es un
  hecho del calendario y no un subproducto del reparto (ADR §3.6, aclarado en r2.4)—: `cash_collected_in_period` es la
  caja del ejercicio y `cash_gap_through_period` es `exigible − cobrado` hasta el cierre, con signo (positivo impago,
  negativo anticipo) y sin acotar a cero. Con `CashCalendarNotAccredited` los dos campos son `Absent`: no se publica un
  cero que nadie ha acreditado.
- **Sin variables `internal`.** El bloque `catala-metadata` congelado no declara ninguna y no se le puede añadir una
  línea, así que la aritmética se encadena con `let … in` dentro de la única definición de `outcome`. Los nombres de los
  enlaces son los del ADR §3 y del glosario propuesto (`docs/glossary_proposals/ART-14-2-D.md`). No es una omisión:
  añadir un `internal` cambiaría el `sha256` congelado y todo lo que el contrato quiere publicar ya es salida
  (ADR §3.8, añadido en r2.4).
- **Invariantes del ADR §4** que la construcción fija: I1 (la serie telescopa: `Σ` sobre los años con vencimiento más el
  año de la alteración es `total_income`), I2, I3 (la diferencia de acumulados no cambia de signo ni supera la renta),
  I4 (año sin vencimiento: acumulados iguales, importe `$0` exacto), I5 (un solo redondeo por año), I6 (la renta
  pendiente es una resta exacta y vale `$0` desde el último vencimiento), I7 (la caja no mueve la renta) e I8. Las fijan
  los tests de `src/lirpf/tests/test_deferred_price_allocation.catala_en.md`.

## 4. Implementación

- La única conversión a `money` es `determined_income * payable_share_…`; todo lo demás son sumas, restas y comparaciones
  exactas. La proporción se guarda en `decimal` y se protege con `if total_price > $0`, igual que
  `LisDeferredPriceOperation` (§10.5): la guarda `PriceNotPositive` ya impide llegar a publicar con precio no positivo.

```catala
scope DeferredPriceIncomeAllocation:
  # ADR 060 §3. La definición se lee de arriba abajo: cada enlace es un paso del contrato y el
  # desenlace está al final. No hay variables `internal` porque la `catala-metadata` congelada no
  # las declara y no se puede tocar.
  definition outcome equals
    # §3.1: el año de la alteración lo decide `Exemptions_and_accrual.TemporalImputation`
    # (art. 14.1.c); aquí no se recibe un año aparte, para no tener dos verdades sobre la misma
    # fecha.
    let alteration_year equals temporal_imputation_imputed_tax_year in

    # §3: `fin(y)` = 31 de diciembre de `y`, y el cierre del ejercicio anterior.
    let year_end equals Date.of_year_month_day of (tax_year, 12, 31) in
    let previous_year_end equals Date.of_year_month_day of ((tax_year - 1), 12, 31) in

    # §3.3.2: guardas del calendario, en el orden del ADR.
    let has_instalment equals number of instalments > 0 in
    let price_is_positive equals total_price > $0 in
    let instalments_total equals
      Money.sum of
        (map each instalment among instalments to instalment.instalment_amount) in
    let instalments_sum_matches_total_price equals
      instalments_total = total_price in
    let instalment_amounts_are_not_negative equals
      for all instalment among instalments we have instalment.instalment_amount >= $0 in
    let due_dates_are_not_before_delivery equals
      for all instalment among instalments we have instalment.due_date >= delivery_date in

    # ADR 038 §3 (técnica, no regla): la no decrecencia se comprueba por adyacencia sobre las
    # posiciones de la lista, porque sin posiciones una lista ordenada y su permutación son
    # indistinguibles. `List.sequence` cubre 1 … n (`[a; b)` en la biblioteca estándar), así que
    # las ramas `Absent` no son alcanzables y valen `true`; no son un fallback de la guarda.
    let due_dates_are_non_decreasing equals
      for all index among (List.sequence of 1, ((number of instalments) + 1)) we have
        match (List.nth_element of instalments, index) with pattern
        -- Absent: true
        -- Present content current_instalment:
             match (List.nth_element of instalments, (index + 1)) with pattern
             -- Absent: true
             -- Present content following_instalment:
                  current_instalment.due_date <= following_instalment.due_date in

    # §3.3.2: la caja solo se juzga si consta acreditada.
    let cash_amounts_are_not_negative equals
      cash_calendar = CashCalendarNotAccredited
      or (for all collection among collections we have collection.collected_amount >= $0) in

    # §3.2: coherencia con `TemporalImputation`. La condición del párrafo primero se recalcula
    # con la misma fórmula del módulo auditado sobre el máximo vencimiento de la lista, y se exige
    # que el año publicado sea el de la entrega. Cualquier discrepancia es error del llamador y se
    # nombra: el scope no corrige con la rama que «parezca» buena.
    let last_due_date equals
      combine all instalment among instalments in total initially delivery_date
      with Date.max of total, instalment.due_date in
    let recalculated_deferral_exceeds_one_year equals
      last_due_date > (Date.add_round_down of delivery_date, 1 year) in
    let temporal_imputation_facts_are_coherent equals
      temporal_imputation_imputed_tax_year = (Date.get_year of delivery_date)
      and (not has_instalment
           or (temporal_imputation_deferral_exceeds_one_year
                 = recalculated_deferral_exceeds_one_year)) in

    # §3.4 y §3.5: el reparto por exigibilidad solo rige con la opción ejercida y una operación a
    # plazo. Sin una de las dos, manda el art. 14.1.c).
    let deferred_allocation_applies equals
      election = ElectionExercised
      and temporal_imputation_deferral_exceeds_one_year in

    # §3: `exigible_hasta(f)` — solo vencimientos, nunca cobros.
    let due_amount_through_year_end equals
      Money.sum of
        (map each instalment among
           (list of instalment among instalments such that
              instalment.due_date <= year_end)
         to instalment.instalment_amount) in
    let due_amount_through_previous_year_end equals
      Money.sum of
        (map each instalment among
           (list of instalment among instalments such that
              instalment.due_date <= previous_year_end)
         to instalment.instalment_amount) in

    # §3.6: caja del ejercicio y caja acumulada hasta el cierre. Hecho distinto del vencimiento.
    let cash_collected_in_period_amount equals
      Money.sum of
        (map each collection among
           (list of collection among collections such that
              (Date.get_year of collection.collection_date) = tax_year)
         to collection.collected_amount) in
    let cash_collected_through_year_end equals
      Money.sum of
        (map each collection among
           (list of collection among collections such that
              collection.collection_date <= year_end)
         to collection.collected_amount) in
    let cash_gap_through_period_amount equals
      due_amount_through_year_end - cash_collected_through_year_end in

    # §3.4 y §3.5: la renta es una entrada opcional. El `$0` de la rama `Absent` no se publica
    # nunca: solo es alcanzable después de que el estado haya nombrado `IncomeNotDetermined`.
    let determined_income equals
      match total_income with pattern
      -- Absent: $0
      -- Present content income: income in

    # §3.5: `cuota_exigible(f) = exigible_hasta(f) / total_price` en `decimal`, y
    # `acumulado(f) = total_income * cuota_exigible(f)` es el único producto `money × decimal`
    # (ADR 003 §3.d).
    let payable_share_through_year_end equals
      if total_price > $0 then
        (decimal of due_amount_through_year_end) / (decimal of total_price)
      else 0% in
    let payable_share_through_previous_year_end equals
      if total_price > $0 then
        (decimal of due_amount_through_previous_year_end) / (decimal of total_price)
      else 0% in
    let income_accrued_through_year_end equals
      determined_income * payable_share_through_year_end in
    let income_accrued_through_previous_year_end equals
      determined_income * payable_share_through_previous_year_end in

    # §3.4: art. 14.1.c) — la renta entera, en el año de la alteración. §3.5: art. 14.2.d) — la
    # diferencia exacta de dos acumulados ya redondeados.
    let income_imputable_through_period_amount equals
      if deferred_allocation_applies then income_accrued_through_year_end
      else if tax_year >= alteration_year then determined_income
      else $0 in
    let income_imputable_to_period_amount equals
      if deferred_allocation_applies then
        income_accrued_through_year_end - income_accrued_through_previous_year_end
      else if tax_year = alteration_year then determined_income
      else $0 in
    let income_pending_after_period_amount equals
      determined_income - income_imputable_through_period_amount in

    # §3.3 y §9: precedencia de estados. El orden es el del ADR y el estado se publica siempre.
    let allocation_status equals
      if not temporal_imputation_facts_are_coherent then
        TemporalImputationFactsIncoherent
      else if not price_is_positive then PriceNotPositive
      else if not has_instalment then NoInstalment
      else if not instalment_amounts_are_not_negative then InstalmentAmountNegative
      else if not instalments_sum_matches_total_price then TotalPriceMismatch
      else if not due_dates_are_not_before_delivery then DeliveryNotCoherent
      else if not due_dates_are_non_decreasing then CalendarNotOrdered
      else if not cash_amounts_are_not_negative then CashCalendarAmountNegative
      # r2.2: la opción del art. 14.2.d solo se consulta si la operación es a plazo. Sin plazo
      # superior al año no hay régimen que elegir y una opción no acreditada no bloquea nada.
      else if temporal_imputation_deferral_exceeds_one_year
              and election = DeferredAllocationElection.ElectionNotAccredited then
        DeferredAllocationStatus.ElectionNotAccredited
      else if total_income = Absent then IncomeNotDetermined
      # r2.4 y §9: los dos supuestos del art. 14.2.d solo se nombran si la operación es a plazo.
      # Sin plazo superior al año no hay tratamiento especial que excluir y manda el art. 14.1.c).
      else if temporal_imputation_deferral_exceeds_one_year
              and bills_of_exchange_transmitted_before_maturity then
        BillsOfExchangeRuleNotModeled
      else if temporal_imputation_deferral_exceeds_one_year
              and consideration_is_life_or_temporary_annuity then
        LifeAnnuityConsiderationNotModeled
      # El art. 14.3 no depende de la condición de plazo.
      else if loses_residence_before_full_imputation then ResidencyChangeNotModeled
      else if deferred_allocation_applies then DeferredAllocationComputed
      else IncomeImputedAtAlterationYear in

    # §3.7 e I8: solo los dos estados con importe llevan importes; los demás no son una cifra.
    # §3.6: la caja se publica en los dos estados con importe, y solo si consta acreditada.
    DeferredAllocationOutcome {
      -- allocation_status: allocation_status
      -- amounts:
           (if allocation_status = DeferredAllocationComputed
                or allocation_status = IncomeImputedAtAlterationYear
            then Present content (DeferredAllocationAmounts {
              -- income_imputable_to_period: income_imputable_to_period_amount
              -- income_imputable_through_period: income_imputable_through_period_amount
              -- income_pending_after_period: income_pending_after_period_amount
              -- cash_collected_in_period:
                   (if cash_calendar = CashCalendarAccredited
                    then Present content cash_collected_in_period_amount
                    else Absent)
              -- cash_gap_through_period:
                   (if cash_calendar = CashCalendarAccredited
                    then Present content cash_gap_through_period_amount
                    else Absent) })
            else Absent)
    }
```
