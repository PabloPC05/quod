> Using Lis_loss_offset

# Tests (Coder) — W4-IS-05 Compensación de bases imponibles negativas: límite del 70 por ciento y umbral del millón

Cubre el único `scope` del módulo, `Lis_loss_offset.LisLossOffset`: el techo del 70 por ciento y el
suelo del millón del art. 26.1, el prorrateo del art. 26.2, las rentas de quitas y esperas del
párrafo tercero, la exención del período de extinción del párrafo cuarto, la exención del 70 por
ciento de las entidades de nueva creación del art. 26.3, la no compensabilidad del art. 26.4 y el
orden de aplicación de las bases pendientes (ADR 011 §5).

Umbrales del backlog, con sus tres literales cada uno:

- **$0.** El art. 26.1 con base imponible previa de `$0.00` y de `$0.01`: el 70 por ciento de una
  base nula es `$0.00` y el techo aplicable es entonces el millón, de modo que la compensación sigue
  siendo de `$1,000,000.00`. Se prueba además con base previa negativa (`-$1,000,000.00`) y con un
  saldo pendiente negativo, que se acota en `$0` antes de sumar.
- **$1,000,000.00.** El suelo del párrafo segundo se prueba en `$999,999.99`, `$1,000,000.00` y
  `$1,000,000.01` de saldo pendiente, y en el punto en que el 70 por ciento de la base previa cruza
  el millón: `$1,428,571.42` (70 por ciento = `$999,999.99`), `$1,428,571.43` (70 por ciento =
  `$1,000,000.00`) y `$1,428,571.44` (70 por ciento = `$1,000,000.01`).
- **70 %.** `$1,399,999.99`, `$1,400,000.00` y `$1,400,000.01` de saldo pendiente contra una base
  previa de `$2,000,000.00`, cuyo 70 por ciento es `$1,400,000.00` exacto.
- **25 %.** El art. 26.4.b) entra como hecho del llamador: la misma adquisición con la participación
  previa por debajo del 25 por ciento y por encima se prueba en los dos sentidos.
- **50 %, 3 meses y 2 años.** Las circunstancias del art. 26.4.c) son hechos del llamador y el
  módulo no los cuantifica: se prueban la inactividad de los 3 meses anteriores y la condición de
  entidad patrimonial, y la ausencia de toda circunstancia de la letra c), que deja la compensación
  en pie.
- **3 períodos.** El ordinal del art. 26.3 se prueba en 1, 3 y 4, con el período 4 ya sujeto al
  límite del 70 por ciento.

Clases de entrada del ticket:

- **`negative_money`:** base imponible previa negativa, rentas de quitas y esperas negativas y un
  saldo pendiente negativo dentro de la lista.
- **`empty_and_singleton_list`:** lista de bases pendientes vacía (también en el período de
  extinción) y lista de un solo elemento.

## 1. Art. 26.1 — el límite del 70 por ciento de la base imponible previa

Base previa de `$2,000,000.00`, cuyo 70 por ciento es `$1,400,000.00` y supera el
millón, con el saldo pendiente en el umbral y a un céntimo de cada lado.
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
  assertion result.offset_limit_applies = true
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Base_Previa_Cero:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Base_Previa_Cero:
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
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $4,000,000.00 }]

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
  assertion result.applied_loss_offset = $1,000,000.00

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
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000,000.00 }]
```

## 2. Art. 26.1, párrafo segundo — el importe de 1 millón de euros

Base previa de `$1,000,000.00`, cuyo 70 por ciento (`$700,000.00`) queda por debajo
del millón: el techo aplicable es el millón y la frontera se prueba en el céntimo
anterior, en el importe exacto y en el céntimo siguiente.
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

El millón se multiplica por la proporción entre la duración del período y el año,
con 365 días de denominador (ADR 011 §7): 182 días dan `$498,630.14`.
```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Periodo_De_182_Dias_Limita_El_Millon:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Periodo_De_182_Dias_Limita_El_Millon:
  definition result.prior_taxable_base equals $0.00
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
  definition result.prior_taxable_base equals $0.00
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

## 4. Art. 26.1, párrafo tercero — rentas de quitas y esperas

Las rentas de quitas o esperas quedan fuera de la base sujeta al 70 por ciento y la
base restante se acota en `$0`.
```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Quitas_Y_Esperas_Fuera_De_La_Base_Sujeta:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Quitas_Y_Esperas_Fuera_De_La_Base_Sujeta:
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
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $500,000.00 }]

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
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $200,000.00 }]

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

En el período de extinción no hay techo: el límite aplicable es el total pendiente y
la limitación no procede.
```catala

#[test]
declaration scope Test_Lis_Loss_Offset_Extincion_Compensa_Todo_El_Saldo:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Extincion_Compensa_Todo_El_Saldo:
  definition result.prior_taxable_base equals $100,000.00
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

La exención del apartado tres alcanza solo al 70 por ciento: en los 3 primeros
períodos con base positiva el techo es el millón, y a partir del cuarto vuelve el
límite porcentual.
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

Concurren la adquisición de la mayoría del capital después del cierre del período
(`a`), la participación previa inferior al 25 por ciento (`b`) y alguna circunstancia
de la letra `c`: las bases no se compensan. Si falta cualquiera de las tres, la
compensación sigue su curso.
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

## 8. Art. 26.1 con el art. 26.5 — orden de aplicación de las bases pendientes (ADR 011 §5)

Las bases de generación más antigua se compensan primero, sea cual sea el orden en que
las entregue el llamador, y el saldo se devuelve por año con `$0.00` en el ejercicio
totalmente consumido.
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
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $0.00 }]

#[test]
declaration scope Test_Lis_Loss_Offset_Dos_Bases_Del_Mismo_Ejercicio:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Dos_Bases_Del_Mismo_Ejercicio:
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
  assertion result.applied_loss_offset = $800,000.00
  assertion result.remaining_negative_bases = [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }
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
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1,000.00 }]
  assertion result.applied_loss_offset = $1,000.00
  assertion result.remaining_negative_bases = [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }]
```
