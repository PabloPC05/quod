> Using Lis_loss_offset

# Tests (Coder) — W4-IS-05 Compensación de bases imponibles negativas: el techo del art. 26 y la renta disponible

Cubre el único `scope` del módulo, `Lis_loss_offset.LisLossOffset`: el recorte del importe compensado
por la base imponible previa positiva (ADR 025 §2.1), el tramo de quitas y esperas y el techo del 70
por ciento y del millón del art. 26.1 (ADR 025 §2.2), el prorrateo del art. 26.2, la exención del
período de extinción del párrafo cuarto, la exención del 70 por ciento de las entidades de nueva
creación del art. 26.3 (ADR 025 §2.3), la no compensabilidad del art. 26.4 y el orden de aplicación
del saldo con su descuento único por elemento (ADR 011 §5 y ADR 025 §2.4).

Umbrales del backlog, con sus tres literales cada uno:

- **$0.** Con base imponible previa de `$0.00` no hay renta positiva con la que compensar y el importe
  compensado es `$0.00`, aunque el millón siga valiendo un millón (ADR 025 §2.1); en `$0.01` de base
  solo se compensa ese céntimo. Se prueba además con base previa negativa (`-$1,000,000.00`) y con un
  saldo pendiente negativo, que se acota en `$0` antes de sumar.
- **$1,000,000.00.** El suelo del párrafo segundo se prueba en `$999,999.99`, `$1,000,000.00` y
  `$1,000,000.01` de saldo pendiente, y en el punto en que el 70 por ciento de la base previa cruza el
  millón: `$1,428,571.42` (70 por ciento = `$999,999.99`), `$1,428,571.43` (70 por ciento =
  `$1,000,000.00`) y `$1,428,571.44` (70 por ciento = `$1,000,000.01`).
- **70 %.** `$1,399,999.99`, `$1,400,000.00` y `$1,400,000.01` de saldo pendiente contra una base
  previa de `$2,000,000.00`, cuyo 70 por ciento es `$1,400,000.00` exacto; y el tramo de quita, que
  queda fuera del porcentaje (ADR 025 §2.2).
- **25 %.** El art. 26.4.b) entra como hecho del llamador: la misma adquisición con la participación
  previa por debajo del 25 por ciento y por encima se prueba en los dos sentidos.
- **50 %, 3 meses y 2 años.** Las circunstancias del art. 26.4.c) son hechos del llamador y el módulo
  no los cuantifica: se prueban la inactividad de los 3 meses anteriores y la condición de entidad
  patrimonial, y la ausencia de toda circunstancia de la letra c), que deja la compensación en pie.
- **3 períodos.** El ordinal del art. 26.3 se prueba en 1, 3 y 4, con el período 4 ya sujeto al
  límite del 70 por ciento.

Clases de entrada del ticket:

- **`negative_money`:** base imponible previa negativa, rentas de quitas y esperas negativas y un
  saldo pendiente negativo dentro de la lista.
- **`empty_and_singleton_list`:** lista de bases pendientes vacía (también en el período de
  extinción) y lista de un solo elemento.

## 1. Art. 26.1 — el límite del 70 por ciento contado contra la base imponible previa

Base previa de `$2,000,000.00`, cuyo 70 por ciento es `$1,400,000.00` y supera el millón, con el saldo
pendiente en el umbral y a un céntimo de cada lado. La compensación se acota después por la renta
positiva del período (ADR 025 §2.1), que aquí es mayor que el techo y no recorta.

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_70_Por_Ciento_Exacto:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_70_Por_Ciento_Exacto:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,400,000.00 }]
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_70_Por_Ciento_Menos_Un_Centimo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_70_Por_Ciento_Menos_Un_Centimo:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,399,999.99 }]
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $1,399,999.99
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_70_Por_Ciento_Mas_Un_Centimo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_70_Por_Ciento_Mas_Un_Centimo:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,400,000.01 }]
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Base_Previa_Cero:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Base_Previa_Cero:
  # ADR 025 §2.1: «compensadas con las rentas positivas»; sin renta positiva no se compensa nada.
  definition result.prior_taxable_base equals $0.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $0.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Base_Previa_Un_Centimo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Base_Previa_Un_Centimo:
  definition result.prior_taxable_base equals $0.01
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]
  assertion result.applied_loss_offset = $0.01
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $4,999,999.99 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Base_Previa_Negativa:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Base_Previa_Negativa:
  definition result.prior_taxable_base equals -$1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $2,000,000.00 }]
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $0.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $2,000,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Recorte_Por_La_Base_Previa_Positiva:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Recorte_Por_La_Base_Previa_Positiva:
  # ADR 025 §2.1: base previa de $500,000.00 con techo de $1,000,000.00 → se compensan $500,000.00.
  definition result.prior_taxable_base equals $500,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $2,000,000.00 }]
  assertion result.applied_loss_offset = $500,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,500,000.00 }]
```

## 2. Art. 26.1, párrafo segundo — el importe de 1 millón de euros

Base previa de `$1,000,000.00`, cuyo 70 por ciento (`$700,000.00`) queda por debajo del millón: el
techo aplicable es el millón y la frontera se prueba en el céntimo anterior, en el importe exacto y en
el céntimo siguiente.

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Millon_Menos_Un_Centimo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Millon_Menos_Un_Centimo:
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2019 -- pending_amount: $999,999.99 }]
  assertion result.applied_loss_offset = $999,999.99
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2019 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Millon_Exacto:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Millon_Exacto:
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2019 -- pending_amount: $1,000,000.00 }]
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2019 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Millon_Mas_Un_Centimo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Millon_Mas_Un_Centimo:
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2019 -- pending_amount: $1,000,000.01 }]
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2019 -- pending_amount: $0.01 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Cruce_Del_Setenta_Por_Ciento_Por_Debajo_Del_Millon:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Cruce_Del_Setenta_Por_Ciento_Por_Debajo_Del_Millon:
  definition result.prior_taxable_base equals $1,428,571.42
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $4,000,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Cruce_Del_Setenta_Por_Ciento_Exacto:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Cruce_Del_Setenta_Por_Ciento_Exacto:
  definition result.prior_taxable_base equals $1,428,571.43
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]
  assertion result.applied_loss_offset = $1,000,000.00

#[test]
declaration scope Test_Lis_Loss_Offset_Cruce_Del_Setenta_Por_Ciento_Por_Encima_Del_Millon:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Cruce_Del_Setenta_Por_Ciento_Por_Encima_Del_Millon:
  definition result.prior_taxable_base equals $1,428,571.44
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]
  assertion result.applied_loss_offset = $1,000,000.01
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $3,999,999.99 }]
```

## 3. Art. 26.2 — prorrateo del millón por la duración del período impositivo

El millón se multiplica por la proporción entre la duración del período y el año, con 365 días de
denominador (ADR 011 §7): 182 días dan `$498,630.14`. La base previa se elige de modo que el
porcentaje no alcance nunca el millón prorrateado, para que la frontera que se prueba sea la del
apartado 2.

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Periodo_De_182_Dias_Limita_El_Millon:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Periodo_De_182_Dias_Limita_El_Millon:
  definition result.prior_taxable_base equals $500,000.00
  definition result.tax_period_days equals 182
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $498,630.14
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $501,369.86 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Periodo_De_182_Dias_Manda_El_Setenta_Por_Ciento:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Periodo_De_182_Dias_Manda_El_Setenta_Por_Ciento:
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.tax_period_days equals 182
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]
  assertion result.applied_loss_offset = $700,000.00

#[test]
declaration scope Test_Lis_Loss_Offset_Periodo_De_Un_Dia:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Periodo_De_Un_Dia:
  # Base de $3,000.00 (70 por ciento = $2,100.00, por debajo de un día de millón = $2,739.73).
  definition result.prior_taxable_base equals $3,000.00
  definition result.tax_period_days equals 1
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000.00 }]
  assertion result.applied_loss_offset = $2,739.73
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $2,260.27 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Divisor_Dias_Cero:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Divisor_Dias_Cero:
  definition result.prior_taxable_base equals $100,000.00
  definition result.tax_period_days equals 0
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $200,000.00 }]
  assertion result.applied_loss_offset = $70,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $130,000.00 }]
```

## 4. Art. 26.1, párrafo tercero — el tramo de quitas y esperas

Las dos frases del párrafo tercero (ADR 025 §2.2): la quita se compensa sin el 70 por ciento y sin el
millón, y el millón queda entero para el resto de la base, de modo que el techo es
`quita + max(70 % del resto, millón)`, acotado después por la base previa y por el saldo pendiente.

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Quitas_Y_Esperas_Fuera_De_La_Base_Sujeta:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Quitas_Y_Esperas_Fuera_De_La_Base_Sujeta:
  # ADR 025 §2.2: quita de $1,000,000.00 y resto de $1,000,000.00 → 1.000.000 + max(700.000, 1.000.000).
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $1,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,500,000.00 }]
  assertion result.applied_loss_offset = $1,500,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Quitas_No_Consumen_El_Millon:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Quitas_No_Consumen_El_Millon:
  # ADR 025 §2.2: 1.000.000 + max(140.000, 1.000.000) = 2.000.000, acotado en la base de $1,200,000.00.
  definition result.prior_taxable_base equals $1,200,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $1,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $2,000,000.00 }]
  assertion result.applied_loss_offset = $1,200,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $800,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Quitas_Iguales_A_La_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Quitas_Iguales_A_La_Base:
  # ADR 025 §2.2: la base íntegra es quita → se compensa la base entera, no el millón.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $2,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $3,000,000.00 }]
  assertion result.applied_loss_offset = $2,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Quitas_Superiores_A_La_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Quitas_Superiores_A_La_Base:
  definition result.prior_taxable_base equals $500,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $800,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,200,000.00 }]
  assertion result.applied_loss_offset = $500,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $700,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Quitas_Negativas:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Quitas_Negativas:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals -$500,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]
  assertion result.applied_loss_offset = $1,400,000.00
```

## 5. Art. 26.1, párrafo cuarto — extinción de la entidad

En el período de extinción no hay techo porcentual ni millón, pero la compensación sigue acotada por la
renta positiva del período (ADR 025 §2.1).

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Extincion_Compensa_Todo_El_Saldo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Extincion_Compensa_Todo_El_Saldo:
  definition result.prior_taxable_base equals $5,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2018 -- pending_amount: $2,000,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
  assertion result.offset_limit_applies = false
  assertion result.applied_loss_offset = $3,000,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2018 -- pending_amount: $0.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Extincion_Acotada_Por_La_Base_Previa:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Extincion_Acotada_Por_La_Base_Previa:
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2018 -- pending_amount: $2,000,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2018 -- pending_amount: $1,000,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Extincion_Sin_Bases_Pendientes:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Extincion_Sin_Bases_Pendientes:
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    []
  assertion result.offset_limit_applies = false
  assertion result.applied_loss_offset = $0.00
  assertion result.remaining_negative_bases = []
```

## 6. Art. 26.3 — entidades de nueva creación

La exención del apartado tres alcanza solo al 70 por ciento: en los 3 primeros períodos con base
positiva el techo es el millón, y a partir del cuarto vuelve el límite porcentual (ADR 025 §2.3).

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Nueva_Creacion_Primer_Periodo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Nueva_Creacion_Primer_Periodo:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 1
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,500,000.00 }]
  assertion result.offset_limit_applies = false
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $500,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Nueva_Creacion_Tercer_Periodo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Nueva_Creacion_Tercer_Periodo:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 3
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,500,000.00 }]
  assertion result.offset_limit_applies = false
  assertion result.applied_loss_offset = $1,000,000.00

#[test]
declaration scope Test_Lis_Loss_Offset_Nueva_Creacion_Cuarto_Periodo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Nueva_Creacion_Cuarto_Periodo:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 4
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,500,000.00 }]
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $100,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Ordinal_Tres_Sin_Ser_Entidad_De_Nueva_Creacion:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Ordinal_Tres_Sin_Ser_Entidad_De_Nueva_Creacion:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 3
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,500,000.00 }]
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $1,400,000.00
```

## 7. Art. 26.4 — bases imponibles negativas no compensables

Concurren la adquisición de la mayoría del capital después del cierre del período (`a`), la
participación previa inferior al 25 por ciento (`b`) y alguna circunstancia de la letra `c`: las bases
no se compensan. Si falta cualquiera de las tres, la compensación sigue su curso.

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Art_26_4_Concurren_Las_Tres:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Art_26_4_Concurren_Las_Tres:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals true
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $0.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Art_26_4_Entidad_Patrimonial:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Art_26_4_Entidad_Patrimonial:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals true
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
  assertion result.applied_loss_offset = $0.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Art_26_4_Participacion_No_Inferior_Al_25_Por_Ciento:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Art_26_4_Participacion_No_Inferior_Al_25_Por_Ciento:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals true
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Art_26_4_Sin_Adquisicion_Posterior:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Art_26_4_Sin_Adquisicion_Posterior:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals true
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
  assertion result.applied_loss_offset = $1,000,000.00

#[test]
declaration scope Test_Lis_Loss_Offset_Art_26_4_Sin_Circunstancia_De_La_Letra_C:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Art_26_4_Sin_Circunstancia_De_La_Letra_C:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]
```

## 8. Art. 26.1 con el art. 26.5 — orden de aplicación y forma del saldo (ADR 011 §5 y ADR 025 §2.4)

Las bases de generación más antigua se compensan primero, sea cual sea el orden en que las entregue el
llamador; el saldo se devuelve con una entrada por elemento y en el mismo orden de entrada, con el
ejercicio consumido en `$0.00`, y el importe compensado se descuenta una sola vez por elemento, también
cuando dos bases comparten ejercicio.

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Orden_Por_Antiguedad:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Orden_Por_Antiguedad:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $800,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $800,000.00 }]
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $200,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Orden_Por_Antiguedad_Lista_Ordenada:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Orden_Por_Antiguedad_Lista_Ordenada:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $1,000,000.00 }]
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $600,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Saldo_Negativo_En_La_Lista:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Saldo_Negativo_En_La_Lista:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: -$500,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $1,000,000.00 }]
  # El saldo negativo entra acotado en `$0` (nota 10) y el cálculo sigue leyéndose, pero el dato es
  # incoherente y el módulo lo declara antes del consumo (nota 14): con `Present`, el saldo por
  # elemento no es una cifra acreditada y el llamador debe corregir el importe entregado.
  assertion result.pending_base_defect = Present content NegativePendingAmount
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Dos_Bases_Del_Mismo_Ejercicio_Compensacion_Total:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Dos_Bases_Del_Mismo_Ejercicio_Compensacion_Total:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 }]
  # Dos entradas del mismo ejercicio: el reparto del saldo del año entre sus elementos no está
  # modelado y el estado lo declara aunque aquí el año quede consumido y las dos entradas valgan
  # `$0.00` (nota 14).
  assertion result.pending_base_defect = Present content DuplicatedGenerationYear
  assertion result.applied_loss_offset = $800,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Dos_Bases_Del_Mismo_Ejercicio_Compensacion_Parcial:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Dos_Bases_Del_Mismo_Ejercicio_Compensacion_Parcial:
  # ADR 025 §2.4: con [$400,000.00; $400,000.00] y $400,000.00 compensados, el saldo total es $400,000.00,
  # no $0.00: el importe compensado se descuenta una sola vez. El reparto de ese saldo entre las dos
  # entradas del mismo ejercicio es el dominio no modelado y el estado lo declara antes del consumo
  # (nota 14); las dos cifras de `remaining_negative_bases` son la prorrata de la nota 9, que ADR 025
  # §2.4.3 no confirma (con `$0.00` y `$400,000.00` mandaría el ADR) y que por eso no se acredita.
  definition result.prior_taxable_base equals $400,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 }]
  assertion result.pending_base_defect = Present content DuplicatedGenerationYear
  assertion result.applied_loss_offset = $400,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $200,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $200,000.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Dos_Ejercicios_Con_Compensacion_Parcial:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Dos_Ejercicios_Con_Compensacion_Parcial:
  # Base de $500,000.00 y $600,000.00 pendientes: se compensan $500,000.00, primero el ejercicio más antiguo.
  definition result.prior_taxable_base equals $500,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $300,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $300,000.00 }]
  assertion result.applied_loss_offset = $500,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $100,000.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]
```

## 9. Clase empty_and_singleton_list — listas de bases pendientes

Los dos extremos del recorrido: sin bases pendientes y con una sola base.

```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Sin_Bases_Pendientes:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Sin_Bases_Pendientes:
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    []
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $0.00
  assertion result.remaining_negative_bases = []

#[test]
declaration scope Test_Lis_Loss_Offset_Una_Sola_Base_Pendiente:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Una_Sola_Base_Pendiente:
  definition result.prior_taxable_base equals $1,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000.00 }]
  assertion result.applied_loss_offset = $1,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]
```

## 10. Prueba de la corrección — saldo del ejercicio por resta exacta y 70 por ciento en `decimal`

Prueba separada de la corrección de las notas 4 y 9 del módulo. El contrato de
`pending_negative_bases` es «saldo pendiente de compensación por ejercicio de generación»: con un
elemento por ejercicio el saldo no lleva producto ni división y se obtiene con la resta
`pendiente − compensado del ejercicio`, que es lo que la nota de redondeo congelada del ticket
describe como «solo suma y resta: no añade redondeos». Los dos primeros casos son de una entrada por
ejercicio y de céntimos, donde la resta se lee a mano; el tercero es el contraejemplo controlado de
dos entradas del mismo año que sí caben en céntimos enteros.

**Límite declarado, rechazado antes del consumo.** Cuando el llamador entrega varias entradas del
mismo ejercicio, el importe del año se reparte a prorrata y ese reparto puede redondear por elemento,
de modo que el total del ejercicio **no siempre se conserva**. El contraejemplo que fija el límite:
tres bases de `$0.01` del mismo año y `$0.01` compensado dejan un saldo exacto de `$0.02`, mientras
que las tres entradas redondeadas a prorrata suman `$0.03` (`0,01 × 0,666… = 0,0066…` en cada una).
Ese saldo **no se acredita**: el módulo no aborta —una `assertion` no deja leer ninguna salida ni dice
qué defecto la provoca— y publica `pending_base_defect = Present content DuplicatedGenerationYear`
antes de consumir la lista (nota 14 del módulo), de modo que el llamador agrupa las bases por año de
generación antes de consumirlas. La duda sigue en el cierre con severidad `alta` y `needs_adr`: el
reparto a prorrata de la nota 9 no es el orden «de la lista» que fija ADR 025 §2.4.3, y mientras no se
reconcilien ADR, lenguaje y esperados del Oracle, el saldo multientrada no es una cifra acreditada.
Los casos de esta sección aseveran el estado; solo los dos de una entrada por ejercicio aseveran el
saldo.

```catala
#[test]
declaration scope Test_Lis_Loss_Offset_Correccion_Saldo_Por_Ejercicio_Con_Centimos:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Correccion_Saldo_Por_Ejercicio_Con_Centimos:
  # Período de extinción: el techo es la base previa positiva. Con base de `$3.33` y un saldo de
  # `$10.00` del ejercicio 2020 se compensan `$3.33` y el saldo es `10,00 − 3,33 = $6.67`, una resta
  # exacta sobre `money`, sin producto ni división (nota 9). Una entrada por ejercicio: la lista está
  # acreditada y `pending_base_defect` es `Absent` (nota 14).
  definition result.prior_taxable_base equals $3.33
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $10.00 }]
  assertion result.pending_base_defect = Absent
  assertion result.applied_loss_offset = $3.33
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $6.67 }]
```

```catala
#[test]
declaration scope Test_Lis_Loss_Offset_Correccion_Saldo_De_Un_Centimo_Por_Ejercicio:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Correccion_Saldo_De_Un_Centimo_Por_Ejercicio:
  # Frontera de `$0`: base previa de `$0.01` en extinción con un saldo de `$0.03` compensa ese céntimo
  # y el saldo exacto es `0,03 − 0,01 = $0.02`. El importe entregado se conserva: 0,01 + 0,02 = 0,03.
  definition result.prior_taxable_base equals $0.01
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.03 }]
  assertion result.pending_base_defect = Absent
  assertion result.applied_loss_offset = $0.01
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.02 }]
```

```catala
#[test]
declaration scope Test_Lis_Loss_Offset_Correccion_Dos_Entradas_Del_Mismo_Ejercicio_No_Acreditadas:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Correccion_Dos_Entradas_Del_Mismo_Ejercicio_No_Acreditadas:
  # Dos entradas del mismo ejercicio: fuera del contrato del campo, y el estado lo declara antes del
  # consumo aunque el reparto de este caso sí quepa en céntimos enteros. `[$0.01; $0.02]` con `$0.01`
  # compensado deja un saldo de `$0.02` que se reparte en `$0.01 + $0.01`. La cifra no queda
  # acreditada: si las dos entradas fueran desiguales y la compensación no agotara el año, el reparto
  # de ADR 025 §2.4.3 («en el orden de la lista») y el de la nota 9 (a prorrata) darían importes
  # distintos, y esa conciliación es la duda `alta` del cierre.
  definition result.prior_taxable_base equals $0.01
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.02 }]
  assertion result.pending_base_defect = Present content DuplicatedGenerationYear
  assertion result.applied_loss_offset = $0.01
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }]
```

```catala
#[test]
declaration scope Test_Lis_Loss_Offset_Correccion_Tres_Entradas_Del_Mismo_Ejercicio:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Correccion_Tres_Entradas_Del_Mismo_Ejercicio:
  # El contraejemplo de la nota 9, ahora como caso del fichero en lugar de control negativo retirado:
  # tres bases de `$0.01` del mismo ejercicio con `$0.01` compensado dejan un saldo exacto del año de
  # `$0.02`, pero las tres entradas redondeadas a prorrata suman `$0.03`. El caso asevera el rechazo
  # —`DuplicatedGenerationYear`— y el importe compensado, que no depende del reparto; **no** asevera
  # `remaining_negative_bases`, porque el reparto no está modelado y aseverarlo sería certificar la
  # prorrata que ADR 025 §2.4.3 no admite.
  definition result.prior_taxable_base equals $0.01
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }]
  assertion result.pending_base_defect = Present content DuplicatedGenerationYear
  assertion result.applied_loss_offset = $0.01
```

```catala
#[test]
declaration scope Test_Lis_Loss_Offset_Correccion_Saldo_Negativo_No_Acreditado:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Correccion_Saldo_Negativo_No_Acreditado:
  # Importe incoherente: un saldo negativo no es una base imponible negativa pendiente de
  # compensación. El suelo de `$0` de la nota 10 lo dejaría en cero sin decirlo, así que el estado lo
  # declara antes de consumir la lista y tiene precedencia sobre el ejercicio duplicado (nota 14).
  definition result.prior_taxable_base equals $100,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: -$1,000.00 }]
  assertion result.pending_base_defect = Present content NegativePendingAmount
  assertion result.applied_loss_offset = $0.00
```

