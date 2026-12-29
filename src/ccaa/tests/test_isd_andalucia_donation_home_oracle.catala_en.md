> Using Isd_andalucia_donation_home
> Using Fiscal_types

# W8-AN-04 · Oracle · Donaciones · dinero o vivienda habitual

Ley 5/2021, arts. 2, 3, 6, 7, 26, 32, 33 y 68 y ADR 083 §3. La base previa
comprende a todos los ascendientes en dinero y a los cotitulares en especie.
Los requisitos personales y el mantenimiento se reciben acreditados.

Los máximos de base de 150.000 y 250.000 € producen reducciones de 148.500 y
247.500 €. Con edad y discapacidad concurrentes se aplica una sola reducción.

```catala
#[test]
declaration scope Test_W8AN04_CashLimits_Oracle:
  zero scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  cent scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  rate_below scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  rate_at scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  rate_above scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  below scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  equal scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  above scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  special_zero scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  special_below scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  special_equal scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  special_above scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_CashLimits_Oracle:
  definition zero.donation_amount equals $0.00
  definition zero.previous_reduction_base equals $0.00
  definition zero.from_ascendant equals true
  definition zero.donee_completed_age equals 34
  definition zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition zero.domestic_violence_victim equals false
  definition zero.terrorism_victim_or_affected equals false
  definition zero.preexisting_wealth equals $0.00
  definition zero.habitual_home_kept_three_years equals true
  definition zero.fully_applied equals true
  definition zero.home_in_andalusia equals true
  definition zero.purchase_deed_records_donation equals true
  definition zero.donation_date equals |2026-01-31|
  definition zero.home_acquisition_date equals |2026-03-31|
  definition zero.filing_deadline equals |2026-03-31|
  assertion zero.home_cash_reduction = $0.00

  definition cent.donation_amount equals $0.01
  definition cent.previous_reduction_base equals $0.00
  definition cent.from_ascendant equals true
  definition cent.donee_completed_age equals 34
  definition cent.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition cent.domestic_violence_victim equals false
  definition cent.terrorism_victim_or_affected equals false
  definition cent.preexisting_wealth equals $0.00
  definition cent.habitual_home_kept_three_years equals true
  definition cent.fully_applied equals true
  definition cent.home_in_andalusia equals true
  definition cent.purchase_deed_records_donation equals true
  definition cent.donation_date equals |2026-01-31|
  definition cent.home_acquisition_date equals |2026-03-31|
  definition cent.filing_deadline equals |2026-03-31|
  assertion cent.home_cash_reduction = $0.01

  definition rate_below.donation_amount equals $99.99
  definition rate_below.previous_reduction_base equals $0.00
  definition rate_below.from_ascendant equals true
  definition rate_below.donee_completed_age equals 34
  definition rate_below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition rate_below.domestic_violence_victim equals false
  definition rate_below.terrorism_victim_or_affected equals false
  definition rate_below.preexisting_wealth equals $0.00
  definition rate_below.habitual_home_kept_three_years equals true
  definition rate_below.fully_applied equals true
  definition rate_below.home_in_andalusia equals true
  definition rate_below.purchase_deed_records_donation equals true
  definition rate_below.donation_date equals |2026-01-31|
  definition rate_below.home_acquisition_date equals |2026-03-31|
  definition rate_below.filing_deadline equals |2026-03-31|
  assertion rate_below.home_cash_reduction = $98.99

  definition rate_at.donation_amount equals $100.00
  definition rate_at.previous_reduction_base equals $0.00
  definition rate_at.from_ascendant equals true
  definition rate_at.donee_completed_age equals 34
  definition rate_at.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition rate_at.domestic_violence_victim equals false
  definition rate_at.terrorism_victim_or_affected equals false
  definition rate_at.preexisting_wealth equals $0.00
  definition rate_at.habitual_home_kept_three_years equals true
  definition rate_at.fully_applied equals true
  definition rate_at.home_in_andalusia equals true
  definition rate_at.purchase_deed_records_donation equals true
  definition rate_at.donation_date equals |2026-01-31|
  definition rate_at.home_acquisition_date equals |2026-03-31|
  definition rate_at.filing_deadline equals |2026-03-31|
  assertion rate_at.home_cash_reduction = $99.00

  definition rate_above.donation_amount equals $100.01
  definition rate_above.previous_reduction_base equals $0.00
  definition rate_above.from_ascendant equals true
  definition rate_above.donee_completed_age equals 34
  definition rate_above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition rate_above.domestic_violence_victim equals false
  definition rate_above.terrorism_victim_or_affected equals false
  definition rate_above.preexisting_wealth equals $0.00
  definition rate_above.habitual_home_kept_three_years equals true
  definition rate_above.fully_applied equals true
  definition rate_above.home_in_andalusia equals true
  definition rate_above.purchase_deed_records_donation equals true
  definition rate_above.donation_date equals |2026-01-31|
  definition rate_above.home_acquisition_date equals |2026-03-31|
  definition rate_above.filing_deadline equals |2026-03-31|
  assertion rate_above.home_cash_reduction = $99.01

  definition below.donation_amount equals $149,999.99
  definition below.previous_reduction_base equals $0.00
  definition below.from_ascendant equals true
  definition below.donee_completed_age equals 34
  definition below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition below.domestic_violence_victim equals false
  definition below.terrorism_victim_or_affected equals false
  definition below.preexisting_wealth equals $0.00
  definition below.habitual_home_kept_three_years equals true
  definition below.fully_applied equals true
  definition below.home_in_andalusia equals true
  definition below.purchase_deed_records_donation equals true
  definition below.donation_date equals |2026-01-31|
  definition below.home_acquisition_date equals |2026-03-31|
  definition below.filing_deadline equals |2026-03-31|
  assertion below.home_cash_reduction = $148,499.99

  definition equal.donation_amount equals $150,000.00
  definition equal.previous_reduction_base equals $0.00
  definition equal.from_ascendant equals true
  definition equal.donee_completed_age equals 34
  definition equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition equal.domestic_violence_victim equals false
  definition equal.terrorism_victim_or_affected equals false
  definition equal.preexisting_wealth equals $0.00
  definition equal.habitual_home_kept_three_years equals true
  definition equal.fully_applied equals true
  definition equal.home_in_andalusia equals true
  definition equal.purchase_deed_records_donation equals true
  definition equal.donation_date equals |2026-01-31|
  definition equal.home_acquisition_date equals |2026-03-31|
  definition equal.filing_deadline equals |2026-03-31|
  assertion equal.home_cash_reduction = $148,500.00

  definition above.donation_amount equals $150,000.01
  definition above.previous_reduction_base equals $0.00
  definition above.from_ascendant equals true
  definition above.donee_completed_age equals 34
  definition above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition above.domestic_violence_victim equals false
  definition above.terrorism_victim_or_affected equals false
  definition above.preexisting_wealth equals $0.00
  definition above.habitual_home_kept_three_years equals true
  definition above.fully_applied equals true
  definition above.home_in_andalusia equals true
  definition above.purchase_deed_records_donation equals true
  definition above.donation_date equals |2026-01-31|
  definition above.home_acquisition_date equals |2026-03-31|
  definition above.filing_deadline equals |2026-03-31|
  assertion above.home_cash_reduction = $148,500.00

  definition special_zero.donation_amount equals $0.00
  definition special_zero.previous_reduction_base equals $0.00
  definition special_zero.from_ascendant equals true
  definition special_zero.donee_completed_age equals 34
  definition special_zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_zero.domestic_violence_victim equals false
  definition special_zero.terrorism_victim_or_affected equals false
  definition special_zero.preexisting_wealth equals $0.00
  definition special_zero.habitual_home_kept_three_years equals true
  definition special_zero.fully_applied equals true
  definition special_zero.home_in_andalusia equals true
  definition special_zero.purchase_deed_records_donation equals true
  definition special_zero.donation_date equals |2026-01-31|
  definition special_zero.home_acquisition_date equals |2026-03-31|
  definition special_zero.filing_deadline equals |2026-03-31|
  assertion special_zero.home_cash_reduction = $0.00

  definition special_below.donation_amount equals $249,999.99
  definition special_below.previous_reduction_base equals $0.00
  definition special_below.from_ascendant equals true
  definition special_below.donee_completed_age equals 34
  definition special_below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_below.domestic_violence_victim equals false
  definition special_below.terrorism_victim_or_affected equals false
  definition special_below.preexisting_wealth equals $0.00
  definition special_below.habitual_home_kept_three_years equals true
  definition special_below.fully_applied equals true
  definition special_below.home_in_andalusia equals true
  definition special_below.purchase_deed_records_donation equals true
  definition special_below.donation_date equals |2026-01-31|
  definition special_below.home_acquisition_date equals |2026-03-31|
  definition special_below.filing_deadline equals |2026-03-31|
  assertion special_below.home_cash_reduction = $247,499.99

  definition special_equal.donation_amount equals $250,000.00
  definition special_equal.previous_reduction_base equals $0.00
  definition special_equal.from_ascendant equals true
  definition special_equal.donee_completed_age equals 34
  definition special_equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_equal.domestic_violence_victim equals false
  definition special_equal.terrorism_victim_or_affected equals false
  definition special_equal.preexisting_wealth equals $0.00
  definition special_equal.habitual_home_kept_three_years equals true
  definition special_equal.fully_applied equals true
  definition special_equal.home_in_andalusia equals true
  definition special_equal.purchase_deed_records_donation equals true
  definition special_equal.donation_date equals |2026-01-31|
  definition special_equal.home_acquisition_date equals |2026-03-31|
  definition special_equal.filing_deadline equals |2026-03-31|
  assertion special_equal.home_cash_reduction = $247,500.00

  definition special_above.donation_amount equals $250,000.01
  definition special_above.previous_reduction_base equals $0.00
  definition special_above.from_ascendant equals true
  definition special_above.donee_completed_age equals 34
  definition special_above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_above.domestic_violence_victim equals false
  definition special_above.terrorism_victim_or_affected equals false
  definition special_above.preexisting_wealth equals $0.00
  definition special_above.habitual_home_kept_three_years equals true
  definition special_above.fully_applied equals true
  definition special_above.home_in_andalusia equals true
  definition special_above.purchase_deed_records_donation equals true
  definition special_above.donation_date equals |2026-01-31|
  definition special_above.home_acquisition_date equals |2026-03-31|
  definition special_above.filing_deadline equals |2026-03-31|
  assertion special_above.home_cash_reduction = $247,500.00
```

Un céntimo de saldo general y 5.000 € de saldo especial. Se agota cada límite.

```catala
#[test]
declaration scope Test_W8AN04_CashAggregation_Oracle:
  one_cent_left scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  exhausted scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  special_balance scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  special_exhausted scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_CashAggregation_Oracle:
  definition one_cent_left.donation_amount equals $10,000.00
  definition one_cent_left.previous_reduction_base equals ($150,000.00 + (-$0.01))
  definition one_cent_left.from_ascendant equals true
  definition one_cent_left.donee_completed_age equals 34
  definition one_cent_left.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition one_cent_left.domestic_violence_victim equals false
  definition one_cent_left.terrorism_victim_or_affected equals false
  definition one_cent_left.preexisting_wealth equals $0.00
  definition one_cent_left.habitual_home_kept_three_years equals true
  definition one_cent_left.fully_applied equals true
  definition one_cent_left.home_in_andalusia equals true
  definition one_cent_left.purchase_deed_records_donation equals true
  definition one_cent_left.donation_date equals |2026-01-31|
  definition one_cent_left.home_acquisition_date equals |2026-03-31|
  definition one_cent_left.filing_deadline equals |2026-03-31|
  assertion one_cent_left.home_cash_reduction = $0.01

  definition exhausted.donation_amount equals $10,000.00
  definition exhausted.previous_reduction_base equals $150,000.00
  definition exhausted.from_ascendant equals true
  definition exhausted.donee_completed_age equals 34
  definition exhausted.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition exhausted.domestic_violence_victim equals false
  definition exhausted.terrorism_victim_or_affected equals false
  definition exhausted.preexisting_wealth equals $0.00
  definition exhausted.habitual_home_kept_three_years equals true
  definition exhausted.fully_applied equals true
  definition exhausted.home_in_andalusia equals true
  definition exhausted.purchase_deed_records_donation equals true
  definition exhausted.donation_date equals |2026-01-31|
  definition exhausted.home_acquisition_date equals |2026-03-31|
  definition exhausted.filing_deadline equals |2026-03-31|
  assertion exhausted.home_cash_reduction = $0.00

  definition special_balance.donation_amount equals $10,000.00
  definition special_balance.previous_reduction_base equals $245,000.00
  definition special_balance.from_ascendant equals true
  definition special_balance.donee_completed_age equals 34
  definition special_balance.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition special_balance.domestic_violence_victim equals false
  definition special_balance.terrorism_victim_or_affected equals false
  definition special_balance.preexisting_wealth equals $0.00
  definition special_balance.habitual_home_kept_three_years equals true
  definition special_balance.fully_applied equals true
  definition special_balance.home_in_andalusia equals true
  definition special_balance.purchase_deed_records_donation equals true
  definition special_balance.donation_date equals |2026-01-31|
  definition special_balance.home_acquisition_date equals |2026-03-31|
  definition special_balance.filing_deadline equals |2026-03-31|
  assertion special_balance.home_cash_reduction = $4,950.00

  definition special_exhausted.donation_amount equals $10,000.00
  definition special_exhausted.previous_reduction_base equals $250,000.00
  definition special_exhausted.from_ascendant equals true
  definition special_exhausted.donee_completed_age equals 34
  definition special_exhausted.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_exhausted.domestic_violence_victim equals false
  definition special_exhausted.terrorism_victim_or_affected equals false
  definition special_exhausted.preexisting_wealth equals $0.00
  definition special_exhausted.habitual_home_kept_three_years equals true
  definition special_exhausted.fully_applied equals true
  definition special_exhausted.home_in_andalusia equals true
  definition special_exhausted.purchase_deed_records_donation equals true
  definition special_exhausted.donation_date equals |2026-01-31|
  definition special_exhausted.home_acquisition_date equals |2026-03-31|
  definition special_exhausted.filing_deadline equals |2026-03-31|
  assertion special_exhausted.home_cash_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AN04_CashWealth_Oracle:
  zero scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  below scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  equal scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  above scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_CashWealth_Oracle:
  definition zero.donation_amount equals $10,000.00
  definition zero.previous_reduction_base equals $0.00
  definition zero.from_ascendant equals true
  definition zero.donee_completed_age equals 34
  definition zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition zero.domestic_violence_victim equals false
  definition zero.terrorism_victim_or_affected equals false
  definition zero.preexisting_wealth equals $0.00
  definition zero.habitual_home_kept_three_years equals true
  definition zero.fully_applied equals true
  definition zero.home_in_andalusia equals true
  definition zero.purchase_deed_records_donation equals true
  definition zero.donation_date equals |2026-01-31|
  definition zero.home_acquisition_date equals |2026-03-31|
  definition zero.filing_deadline equals |2026-03-31|
  assertion zero.home_cash_reduction = $9,900.00

  definition below.donation_amount equals $10,000.00
  definition below.previous_reduction_base equals $0.00
  definition below.from_ascendant equals true
  definition below.donee_completed_age equals 34
  definition below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition below.domestic_violence_victim equals false
  definition below.terrorism_victim_or_affected equals false
  definition below.preexisting_wealth equals $402,678.10
  definition below.habitual_home_kept_three_years equals true
  definition below.fully_applied equals true
  definition below.home_in_andalusia equals true
  definition below.purchase_deed_records_donation equals true
  definition below.donation_date equals |2026-01-31|
  definition below.home_acquisition_date equals |2026-03-31|
  definition below.filing_deadline equals |2026-03-31|
  assertion below.home_cash_reduction = $9,900.00

  definition equal.donation_amount equals $10,000.00
  definition equal.previous_reduction_base equals $0.00
  definition equal.from_ascendant equals true
  definition equal.donee_completed_age equals 34
  definition equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition equal.domestic_violence_victim equals false
  definition equal.terrorism_victim_or_affected equals false
  definition equal.preexisting_wealth equals $402,678.11
  definition equal.habitual_home_kept_three_years equals true
  definition equal.fully_applied equals true
  definition equal.home_in_andalusia equals true
  definition equal.purchase_deed_records_donation equals true
  definition equal.donation_date equals |2026-01-31|
  definition equal.home_acquisition_date equals |2026-03-31|
  definition equal.filing_deadline equals |2026-03-31|
  assertion equal.home_cash_reduction = $9,900.00

  definition above.donation_amount equals $10,000.00
  definition above.previous_reduction_base equals $0.00
  definition above.from_ascendant equals true
  definition above.donee_completed_age equals 34
  definition above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition above.domestic_violence_victim equals false
  definition above.terrorism_victim_or_affected equals false
  definition above.preexisting_wealth equals $402,678.12
  definition above.habitual_home_kept_three_years equals true
  definition above.fully_applied equals true
  definition above.home_in_andalusia equals true
  definition above.purchase_deed_records_donation equals true
  definition above.donation_date equals |2026-01-31|
  definition above.home_acquisition_date equals |2026-03-31|
  definition above.filing_deadline equals |2026-03-31|
  assertion above.home_cash_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AN04_CashAge_Oracle:
  newborn scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  under scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  birthday scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  over scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  wrong_direction scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  affected scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  concurrent scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_CashAge_Oracle:
  definition newborn.donation_amount equals $10,000.00
  definition newborn.previous_reduction_base equals $0.00
  definition newborn.from_ascendant equals true
  definition newborn.donee_completed_age equals 0
  definition newborn.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition newborn.domestic_violence_victim equals false
  definition newborn.terrorism_victim_or_affected equals false
  definition newborn.preexisting_wealth equals $0.00
  definition newborn.habitual_home_kept_three_years equals true
  definition newborn.fully_applied equals true
  definition newborn.home_in_andalusia equals true
  definition newborn.purchase_deed_records_donation equals true
  definition newborn.donation_date equals |2026-01-31|
  definition newborn.home_acquisition_date equals |2026-03-31|
  definition newborn.filing_deadline equals |2026-03-31|
  assertion newborn.home_cash_reduction = $9,900.00

  definition under.donation_amount equals $10,000.00
  definition under.previous_reduction_base equals $0.00
  definition under.from_ascendant equals true
  definition under.donee_completed_age equals 34
  definition under.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition under.domestic_violence_victim equals false
  definition under.terrorism_victim_or_affected equals false
  definition under.preexisting_wealth equals $0.00
  definition under.habitual_home_kept_three_years equals true
  definition under.fully_applied equals true
  definition under.home_in_andalusia equals true
  definition under.purchase_deed_records_donation equals true
  definition under.donation_date equals |2026-01-31|
  definition under.home_acquisition_date equals |2026-03-31|
  definition under.filing_deadline equals |2026-03-31|
  assertion under.home_cash_reduction = $9,900.00

  definition birthday.donation_amount equals $10,000.00
  definition birthday.previous_reduction_base equals $0.00
  definition birthday.from_ascendant equals true
  definition birthday.donee_completed_age equals 35
  definition birthday.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition birthday.domestic_violence_victim equals false
  definition birthday.terrorism_victim_or_affected equals false
  definition birthday.preexisting_wealth equals $0.00
  definition birthday.habitual_home_kept_three_years equals true
  definition birthday.fully_applied equals true
  definition birthday.home_in_andalusia equals true
  definition birthday.purchase_deed_records_donation equals true
  definition birthday.donation_date equals |2026-01-31|
  definition birthday.home_acquisition_date equals |2026-03-31|
  definition birthday.filing_deadline equals |2026-03-31|
  assertion birthday.home_cash_reduction = $0.00

  definition over.donation_amount equals $10,000.00
  definition over.previous_reduction_base equals $0.00
  definition over.from_ascendant equals true
  definition over.donee_completed_age equals 36
  definition over.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition over.domestic_violence_victim equals false
  definition over.terrorism_victim_or_affected equals false
  definition over.preexisting_wealth equals $0.00
  definition over.habitual_home_kept_three_years equals true
  definition over.fully_applied equals true
  definition over.home_in_andalusia equals true
  definition over.purchase_deed_records_donation equals true
  definition over.donation_date equals |2026-01-31|
  definition over.home_acquisition_date equals |2026-03-31|
  definition over.filing_deadline equals |2026-03-31|
  assertion over.home_cash_reduction = $0.00

  definition wrong_direction.donation_amount equals $10,000.00
  definition wrong_direction.previous_reduction_base equals $0.00
  definition wrong_direction.from_ascendant equals false
  definition wrong_direction.donee_completed_age equals 34
  definition wrong_direction.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition wrong_direction.domestic_violence_victim equals false
  definition wrong_direction.terrorism_victim_or_affected equals false
  definition wrong_direction.preexisting_wealth equals $0.00
  definition wrong_direction.habitual_home_kept_three_years equals true
  definition wrong_direction.fully_applied equals true
  definition wrong_direction.home_in_andalusia equals true
  definition wrong_direction.purchase_deed_records_donation equals true
  definition wrong_direction.donation_date equals |2026-01-31|
  definition wrong_direction.home_acquisition_date equals |2026-03-31|
  definition wrong_direction.filing_deadline equals |2026-03-31|
  assertion wrong_direction.home_cash_reduction = $0.00

  definition affected.donation_amount equals $10,000.00
  definition affected.previous_reduction_base equals $0.00
  definition affected.from_ascendant equals true
  definition affected.donee_completed_age equals 45
  definition affected.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition affected.domestic_violence_victim equals false
  definition affected.terrorism_victim_or_affected equals true
  definition affected.preexisting_wealth equals $0.00
  definition affected.habitual_home_kept_three_years equals true
  definition affected.fully_applied equals true
  definition affected.home_in_andalusia equals true
  definition affected.purchase_deed_records_donation equals true
  definition affected.donation_date equals |2026-01-31|
  definition affected.home_acquisition_date equals |2026-03-31|
  definition affected.filing_deadline equals |2026-03-31|
  assertion affected.home_cash_reduction = $9,900.00

  definition concurrent.donation_amount equals $10,000.00
  definition concurrent.previous_reduction_base equals $0.00
  definition concurrent.from_ascendant equals true
  definition concurrent.donee_completed_age equals 34
  definition concurrent.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition concurrent.domestic_violence_victim equals true
  definition concurrent.terrorism_victim_or_affected equals true
  definition concurrent.preexisting_wealth equals $0.00
  definition concurrent.habitual_home_kept_three_years equals true
  definition concurrent.fully_applied equals true
  definition concurrent.home_in_andalusia equals true
  definition concurrent.purchase_deed_records_donation equals true
  definition concurrent.donation_date equals |2026-01-31|
  definition concurrent.home_acquisition_date equals |2026-03-31|
  definition concurrent.filing_deadline equals |2026-03-31|
  assertion concurrent.home_cash_reduction = $9,900.00
```

A los 45 años, solo la discapacidad reconocida habilita estos casos. La banda
superior mantiene el mismo máximo especial.

```catala
#[test]
declaration scope Test_W8AN04_CashDisability_Oracle:
  degree_0 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  degree_32 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  degree_33 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  degree_34 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  degree_64 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  degree_65 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  degree_66 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_CashDisability_Oracle:
  definition degree_0.donation_amount equals $200,000.00
  definition degree_0.previous_reduction_base equals $0.00
  definition degree_0.from_ascendant equals true
  definition degree_0.donee_completed_age equals 45
  definition degree_0.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition degree_0.domestic_violence_victim equals false
  definition degree_0.terrorism_victim_or_affected equals false
  definition degree_0.preexisting_wealth equals $0.00
  definition degree_0.habitual_home_kept_three_years equals true
  definition degree_0.fully_applied equals true
  definition degree_0.home_in_andalusia equals true
  definition degree_0.purchase_deed_records_donation equals true
  definition degree_0.donation_date equals |2026-01-31|
  definition degree_0.home_acquisition_date equals |2026-03-31|
  definition degree_0.filing_deadline equals |2026-03-31|
  assertion degree_0.home_cash_reduction = $0.00

  definition degree_32.donation_amount equals $200,000.00
  definition degree_32.previous_reduction_base equals $0.00
  definition degree_32.from_ascendant equals true
  definition degree_32.donee_completed_age equals 45
  definition degree_32.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition degree_32.domestic_violence_victim equals false
  definition degree_32.terrorism_victim_or_affected equals false
  definition degree_32.preexisting_wealth equals $0.00
  definition degree_32.habitual_home_kept_three_years equals true
  definition degree_32.fully_applied equals true
  definition degree_32.home_in_andalusia equals true
  definition degree_32.purchase_deed_records_donation equals true
  definition degree_32.donation_date equals |2026-01-31|
  definition degree_32.home_acquisition_date equals |2026-03-31|
  definition degree_32.filing_deadline equals |2026-03-31|
  assertion degree_32.home_cash_reduction = $0.00

  definition degree_33.donation_amount equals $200,000.00
  definition degree_33.previous_reduction_base equals $0.00
  definition degree_33.from_ascendant equals true
  definition degree_33.donee_completed_age equals 45
  definition degree_33.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_33.domestic_violence_victim equals false
  definition degree_33.terrorism_victim_or_affected equals false
  definition degree_33.preexisting_wealth equals $0.00
  definition degree_33.habitual_home_kept_three_years equals true
  definition degree_33.fully_applied equals true
  definition degree_33.home_in_andalusia equals true
  definition degree_33.purchase_deed_records_donation equals true
  definition degree_33.donation_date equals |2026-01-31|
  definition degree_33.home_acquisition_date equals |2026-03-31|
  definition degree_33.filing_deadline equals |2026-03-31|
  assertion degree_33.home_cash_reduction = $198,000.00

  definition degree_34.donation_amount equals $200,000.00
  definition degree_34.previous_reduction_base equals $0.00
  definition degree_34.from_ascendant equals true
  definition degree_34.donee_completed_age equals 45
  definition degree_34.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_34.domestic_violence_victim equals false
  definition degree_34.terrorism_victim_or_affected equals false
  definition degree_34.preexisting_wealth equals $0.00
  definition degree_34.habitual_home_kept_three_years equals true
  definition degree_34.fully_applied equals true
  definition degree_34.home_in_andalusia equals true
  definition degree_34.purchase_deed_records_donation equals true
  definition degree_34.donation_date equals |2026-01-31|
  definition degree_34.home_acquisition_date equals |2026-03-31|
  definition degree_34.filing_deadline equals |2026-03-31|
  assertion degree_34.home_cash_reduction = $198,000.00

  definition degree_64.donation_amount equals $200,000.00
  definition degree_64.previous_reduction_base equals $0.00
  definition degree_64.from_ascendant equals true
  definition degree_64.donee_completed_age equals 45
  definition degree_64.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_64.domestic_violence_victim equals false
  definition degree_64.terrorism_victim_or_affected equals false
  definition degree_64.preexisting_wealth equals $0.00
  definition degree_64.habitual_home_kept_three_years equals true
  definition degree_64.fully_applied equals true
  definition degree_64.home_in_andalusia equals true
  definition degree_64.purchase_deed_records_donation equals true
  definition degree_64.donation_date equals |2026-01-31|
  definition degree_64.home_acquisition_date equals |2026-03-31|
  definition degree_64.filing_deadline equals |2026-03-31|
  assertion degree_64.home_cash_reduction = $198,000.00

  definition degree_65.donation_amount equals $200,000.00
  definition degree_65.previous_reduction_base equals $0.00
  definition degree_65.from_ascendant equals true
  definition degree_65.donee_completed_age equals 45
  definition degree_65.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition degree_65.domestic_violence_victim equals false
  definition degree_65.terrorism_victim_or_affected equals false
  definition degree_65.preexisting_wealth equals $0.00
  definition degree_65.habitual_home_kept_three_years equals true
  definition degree_65.fully_applied equals true
  definition degree_65.home_in_andalusia equals true
  definition degree_65.purchase_deed_records_donation equals true
  definition degree_65.donation_date equals |2026-01-31|
  definition degree_65.home_acquisition_date equals |2026-03-31|
  definition degree_65.filing_deadline equals |2026-03-31|
  assertion degree_65.home_cash_reduction = $198,000.00

  definition degree_66.donation_amount equals $200,000.00
  definition degree_66.previous_reduction_base equals $0.00
  definition degree_66.from_ascendant equals true
  definition degree_66.donee_completed_age equals 45
  definition degree_66.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition degree_66.domestic_violence_victim equals false
  definition degree_66.terrorism_victim_or_affected equals false
  definition degree_66.preexisting_wealth equals $0.00
  definition degree_66.habitual_home_kept_three_years equals true
  definition degree_66.fully_applied equals true
  definition degree_66.home_in_andalusia equals true
  definition degree_66.purchase_deed_records_donation equals true
  definition degree_66.donation_date equals |2026-01-31|
  definition degree_66.home_acquisition_date equals |2026-03-31|
  definition degree_66.filing_deadline equals |2026-03-31|
  assertion degree_66.home_cash_reduction = $198,000.00
```

Orden inscrita vigente o sentencia firme acreditada a los 9, 10 y 11 años.
El expediente entrega el indicador de víctima.

```catala
#[test]
declaration scope Test_W8AN04_CashProtection_Oracle:
  order scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  year_9 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  year_10 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  year_11 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_CashProtection_Oracle:
  definition order.donation_amount equals $10,000.00
  definition order.previous_reduction_base equals $0.00
  definition order.from_ascendant equals true
  definition order.donee_completed_age equals 45
  definition order.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition order.domestic_violence_victim equals true
  definition order.terrorism_victim_or_affected equals false
  definition order.preexisting_wealth equals $0.00
  definition order.habitual_home_kept_three_years equals true
  definition order.fully_applied equals true
  definition order.home_in_andalusia equals true
  definition order.purchase_deed_records_donation equals true
  definition order.donation_date equals |2026-01-31|
  definition order.home_acquisition_date equals |2026-03-31|
  definition order.filing_deadline equals |2026-03-31|
  assertion order.home_cash_reduction = $9,900.00

  definition year_9.donation_amount equals $10,000.00
  definition year_9.previous_reduction_base equals $0.00
  definition year_9.from_ascendant equals true
  definition year_9.donee_completed_age equals 45
  definition year_9.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_9.domestic_violence_victim equals true
  definition year_9.terrorism_victim_or_affected equals false
  definition year_9.preexisting_wealth equals $0.00
  definition year_9.habitual_home_kept_three_years equals true
  definition year_9.fully_applied equals true
  definition year_9.home_in_andalusia equals true
  definition year_9.purchase_deed_records_donation equals true
  definition year_9.donation_date equals |2026-01-31|
  definition year_9.home_acquisition_date equals |2026-03-31|
  definition year_9.filing_deadline equals |2026-03-31|
  assertion year_9.home_cash_reduction = $9,900.00

  definition year_10.donation_amount equals $10,000.00
  definition year_10.previous_reduction_base equals $0.00
  definition year_10.from_ascendant equals true
  definition year_10.donee_completed_age equals 45
  definition year_10.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_10.domestic_violence_victim equals true
  definition year_10.terrorism_victim_or_affected equals false
  definition year_10.preexisting_wealth equals $0.00
  definition year_10.habitual_home_kept_three_years equals true
  definition year_10.fully_applied equals true
  definition year_10.home_in_andalusia equals true
  definition year_10.purchase_deed_records_donation equals true
  definition year_10.donation_date equals |2026-01-31|
  definition year_10.home_acquisition_date equals |2026-03-31|
  definition year_10.filing_deadline equals |2026-03-31|
  assertion year_10.home_cash_reduction = $9,900.00

  definition year_11.donation_amount equals $10,000.00
  definition year_11.previous_reduction_base equals $0.00
  definition year_11.from_ascendant equals true
  definition year_11.donee_completed_age equals 45
  definition year_11.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_11.domestic_violence_victim equals false
  definition year_11.terrorism_victim_or_affected equals false
  definition year_11.preexisting_wealth equals $0.00
  definition year_11.habitual_home_kept_three_years equals true
  definition year_11.fully_applied equals true
  definition year_11.home_in_andalusia equals true
  definition year_11.purchase_deed_records_donation equals true
  definition year_11.donation_date equals |2026-01-31|
  definition year_11.home_acquisition_date equals |2026-03-31|
  definition year_11.filing_deadline equals |2026-03-31|
  assertion year_11.home_cash_reduction = $0.00
```

Permanencia al transmitir a los cero, dos, tres y cuatro años y falta de cada
requisito específico de la modalidad.

```catala
#[test]
declaration scope Test_W8AN04_CashConditions_Oracle:
  immediate_sale scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  year_2 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  year_3 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  year_4 scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  partial_use scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  missing_deed_clause scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  outside scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_CashConditions_Oracle:
  definition immediate_sale.donation_amount equals $10,000.00
  definition immediate_sale.previous_reduction_base equals $0.00
  definition immediate_sale.from_ascendant equals true
  definition immediate_sale.donee_completed_age equals 34
  definition immediate_sale.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition immediate_sale.domestic_violence_victim equals false
  definition immediate_sale.terrorism_victim_or_affected equals false
  definition immediate_sale.preexisting_wealth equals $0.00
  definition immediate_sale.habitual_home_kept_three_years equals false
  definition immediate_sale.fully_applied equals true
  definition immediate_sale.home_in_andalusia equals true
  definition immediate_sale.purchase_deed_records_donation equals true
  definition immediate_sale.donation_date equals |2026-01-31|
  definition immediate_sale.home_acquisition_date equals |2026-03-31|
  definition immediate_sale.filing_deadline equals |2026-03-31|
  assertion immediate_sale.home_cash_reduction = $0.00

  definition year_2.donation_amount equals $10,000.00
  definition year_2.previous_reduction_base equals $0.00
  definition year_2.from_ascendant equals true
  definition year_2.donee_completed_age equals 34
  definition year_2.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_2.domestic_violence_victim equals false
  definition year_2.terrorism_victim_or_affected equals false
  definition year_2.preexisting_wealth equals $0.00
  definition year_2.habitual_home_kept_three_years equals false
  definition year_2.fully_applied equals true
  definition year_2.home_in_andalusia equals true
  definition year_2.purchase_deed_records_donation equals true
  definition year_2.donation_date equals |2026-01-31|
  definition year_2.home_acquisition_date equals |2026-03-31|
  definition year_2.filing_deadline equals |2026-03-31|
  assertion year_2.home_cash_reduction = $0.00

  definition year_3.donation_amount equals $10,000.00
  definition year_3.previous_reduction_base equals $0.00
  definition year_3.from_ascendant equals true
  definition year_3.donee_completed_age equals 34
  definition year_3.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_3.domestic_violence_victim equals false
  definition year_3.terrorism_victim_or_affected equals false
  definition year_3.preexisting_wealth equals $0.00
  definition year_3.habitual_home_kept_three_years equals true
  definition year_3.fully_applied equals true
  definition year_3.home_in_andalusia equals true
  definition year_3.purchase_deed_records_donation equals true
  definition year_3.donation_date equals |2026-01-31|
  definition year_3.home_acquisition_date equals |2026-03-31|
  definition year_3.filing_deadline equals |2026-03-31|
  assertion year_3.home_cash_reduction = $9,900.00

  definition year_4.donation_amount equals $10,000.00
  definition year_4.previous_reduction_base equals $0.00
  definition year_4.from_ascendant equals true
  definition year_4.donee_completed_age equals 34
  definition year_4.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_4.domestic_violence_victim equals false
  definition year_4.terrorism_victim_or_affected equals false
  definition year_4.preexisting_wealth equals $0.00
  definition year_4.habitual_home_kept_three_years equals true
  definition year_4.fully_applied equals true
  definition year_4.home_in_andalusia equals true
  definition year_4.purchase_deed_records_donation equals true
  definition year_4.donation_date equals |2026-01-31|
  definition year_4.home_acquisition_date equals |2026-03-31|
  definition year_4.filing_deadline equals |2026-03-31|
  assertion year_4.home_cash_reduction = $9,900.00

  definition partial_use.donation_amount equals $10,000.00
  definition partial_use.previous_reduction_base equals $0.00
  definition partial_use.from_ascendant equals true
  definition partial_use.donee_completed_age equals 34
  definition partial_use.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition partial_use.domestic_violence_victim equals false
  definition partial_use.terrorism_victim_or_affected equals false
  definition partial_use.preexisting_wealth equals $0.00
  definition partial_use.habitual_home_kept_three_years equals true
  definition partial_use.fully_applied equals false
  definition partial_use.home_in_andalusia equals true
  definition partial_use.purchase_deed_records_donation equals true
  definition partial_use.donation_date equals |2026-01-31|
  definition partial_use.home_acquisition_date equals |2026-03-31|
  definition partial_use.filing_deadline equals |2026-03-31|
  assertion partial_use.home_cash_reduction = $0.00

  definition missing_deed_clause.donation_amount equals $10,000.00
  definition missing_deed_clause.previous_reduction_base equals $0.00
  definition missing_deed_clause.from_ascendant equals true
  definition missing_deed_clause.donee_completed_age equals 34
  definition missing_deed_clause.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition missing_deed_clause.domestic_violence_victim equals false
  definition missing_deed_clause.terrorism_victim_or_affected equals false
  definition missing_deed_clause.preexisting_wealth equals $0.00
  definition missing_deed_clause.habitual_home_kept_three_years equals true
  definition missing_deed_clause.fully_applied equals true
  definition missing_deed_clause.home_in_andalusia equals true
  definition missing_deed_clause.purchase_deed_records_donation equals false
  definition missing_deed_clause.donation_date equals |2026-01-31|
  definition missing_deed_clause.home_acquisition_date equals |2026-03-31|
  definition missing_deed_clause.filing_deadline equals |2026-03-31|
  assertion missing_deed_clause.home_cash_reduction = $0.00

  definition outside.donation_amount equals $10,000.00
  definition outside.previous_reduction_base equals $0.00
  definition outside.from_ascendant equals true
  definition outside.donee_completed_age equals 34
  definition outside.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition outside.domestic_violence_victim equals false
  definition outside.terrorism_victim_or_affected equals false
  definition outside.preexisting_wealth equals $0.00
  definition outside.habitual_home_kept_three_years equals true
  definition outside.fully_applied equals true
  definition outside.home_in_andalusia equals false
  definition outside.purchase_deed_records_donation equals true
  definition outside.donation_date equals |2026-01-31|
  definition outside.home_acquisition_date equals |2026-03-31|
  definition outside.filing_deadline equals |2026-03-31|
  assertion outside.home_cash_reduction = $0.00
```

Donación el 31 de enero. El vencimiento efectivo suministrado es el 31 de marzo,
salvo en el último caso con prórroga acreditada.

```catala
#[test]
declaration scope Test_W8AN04_PurchaseDates_Oracle:
  premature scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  same_day scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  before scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  deadline scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  late scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash
  extended scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_PurchaseDates_Oracle:
  definition premature.donation_amount equals $10,000.00
  definition premature.previous_reduction_base equals $0.00
  definition premature.from_ascendant equals true
  definition premature.donee_completed_age equals 34
  definition premature.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition premature.domestic_violence_victim equals false
  definition premature.terrorism_victim_or_affected equals false
  definition premature.preexisting_wealth equals $0.00
  definition premature.habitual_home_kept_three_years equals true
  definition premature.fully_applied equals true
  definition premature.home_in_andalusia equals true
  definition premature.purchase_deed_records_donation equals true
  definition premature.donation_date equals |2026-01-31|
  definition premature.home_acquisition_date equals |2026-01-30|
  definition premature.filing_deadline equals |2026-03-31|
  assertion premature.home_cash_reduction = $0.00

  definition same_day.donation_amount equals $10,000.00
  definition same_day.previous_reduction_base equals $0.00
  definition same_day.from_ascendant equals true
  definition same_day.donee_completed_age equals 34
  definition same_day.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition same_day.domestic_violence_victim equals false
  definition same_day.terrorism_victim_or_affected equals false
  definition same_day.preexisting_wealth equals $0.00
  definition same_day.habitual_home_kept_three_years equals true
  definition same_day.fully_applied equals true
  definition same_day.home_in_andalusia equals true
  definition same_day.purchase_deed_records_donation equals true
  definition same_day.donation_date equals |2026-01-31|
  definition same_day.home_acquisition_date equals |2026-01-31|
  definition same_day.filing_deadline equals |2026-03-31|
  assertion same_day.home_cash_reduction = $9,900.00

  definition before.donation_amount equals $10,000.00
  definition before.previous_reduction_base equals $0.00
  definition before.from_ascendant equals true
  definition before.donee_completed_age equals 34
  definition before.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition before.domestic_violence_victim equals false
  definition before.terrorism_victim_or_affected equals false
  definition before.preexisting_wealth equals $0.00
  definition before.habitual_home_kept_three_years equals true
  definition before.fully_applied equals true
  definition before.home_in_andalusia equals true
  definition before.purchase_deed_records_donation equals true
  definition before.donation_date equals |2026-01-31|
  definition before.home_acquisition_date equals |2026-03-30|
  definition before.filing_deadline equals |2026-03-31|
  assertion before.home_cash_reduction = $9,900.00

  definition deadline.donation_amount equals $10,000.00
  definition deadline.previous_reduction_base equals $0.00
  definition deadline.from_ascendant equals true
  definition deadline.donee_completed_age equals 34
  definition deadline.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition deadline.domestic_violence_victim equals false
  definition deadline.terrorism_victim_or_affected equals false
  definition deadline.preexisting_wealth equals $0.00
  definition deadline.habitual_home_kept_three_years equals true
  definition deadline.fully_applied equals true
  definition deadline.home_in_andalusia equals true
  definition deadline.purchase_deed_records_donation equals true
  definition deadline.donation_date equals |2026-01-31|
  definition deadline.home_acquisition_date equals |2026-03-31|
  definition deadline.filing_deadline equals |2026-03-31|
  assertion deadline.home_cash_reduction = $9,900.00

  definition late.donation_amount equals $10,000.00
  definition late.previous_reduction_base equals $0.00
  definition late.from_ascendant equals true
  definition late.donee_completed_age equals 34
  definition late.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition late.domestic_violence_victim equals false
  definition late.terrorism_victim_or_affected equals false
  definition late.preexisting_wealth equals $0.00
  definition late.habitual_home_kept_three_years equals true
  definition late.fully_applied equals true
  definition late.home_in_andalusia equals true
  definition late.purchase_deed_records_donation equals true
  definition late.donation_date equals |2026-01-31|
  definition late.home_acquisition_date equals |2026-04-01|
  definition late.filing_deadline equals |2026-03-31|
  assertion late.home_cash_reduction = $0.00

  definition extended.donation_amount equals $10,000.00
  definition extended.previous_reduction_base equals $0.00
  definition extended.from_ascendant equals true
  definition extended.donee_completed_age equals 34
  definition extended.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition extended.domestic_violence_victim equals false
  definition extended.terrorism_victim_or_affected equals false
  definition extended.preexisting_wealth equals $0.00
  definition extended.habitual_home_kept_three_years equals true
  definition extended.fully_applied equals true
  definition extended.home_in_andalusia equals true
  definition extended.purchase_deed_records_donation equals true
  definition extended.donation_date equals |2026-01-31|
  definition extended.home_acquisition_date equals |2026-04-01|
  definition extended.filing_deadline equals |2026-04-02|
  assertion extended.home_cash_reduction = $9,900.00
```

Los máximos de base de 150.000 y 250.000 € producen reducciones de 148.500 y
247.500 €. Con edad y discapacidad concurrentes se aplica una sola reducción.

```catala
#[test]
declaration scope Test_W8AN04_GiftLimits_Oracle:
  zero scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  cent scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  rate_below scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  rate_at scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  rate_above scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  below scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  equal scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  above scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  special_zero scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  special_below scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  special_equal scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  special_above scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_GiftLimits_Oracle:
  definition zero.donation_amount equals $0.00
  definition zero.previous_reduction_base equals $0.00
  definition zero.from_ascendant equals true
  definition zero.donee_completed_age equals 34
  definition zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition zero.domestic_violence_victim equals false
  definition zero.terrorism_victim_or_affected equals false
  definition zero.preexisting_wealth equals $0.00
  definition zero.habitual_home_kept_three_years equals true
  definition zero.full_ownership equals true
  definition zero.habitual_use_and_retention_in_deed equals true
  assertion zero.home_donation_reduction = $0.00

  definition cent.donation_amount equals $0.01
  definition cent.previous_reduction_base equals $0.00
  definition cent.from_ascendant equals true
  definition cent.donee_completed_age equals 34
  definition cent.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition cent.domestic_violence_victim equals false
  definition cent.terrorism_victim_or_affected equals false
  definition cent.preexisting_wealth equals $0.00
  definition cent.habitual_home_kept_three_years equals true
  definition cent.full_ownership equals true
  definition cent.habitual_use_and_retention_in_deed equals true
  assertion cent.home_donation_reduction = $0.01

  definition rate_below.donation_amount equals $99.99
  definition rate_below.previous_reduction_base equals $0.00
  definition rate_below.from_ascendant equals true
  definition rate_below.donee_completed_age equals 34
  definition rate_below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition rate_below.domestic_violence_victim equals false
  definition rate_below.terrorism_victim_or_affected equals false
  definition rate_below.preexisting_wealth equals $0.00
  definition rate_below.habitual_home_kept_three_years equals true
  definition rate_below.full_ownership equals true
  definition rate_below.habitual_use_and_retention_in_deed equals true
  assertion rate_below.home_donation_reduction = $98.99

  definition rate_at.donation_amount equals $100.00
  definition rate_at.previous_reduction_base equals $0.00
  definition rate_at.from_ascendant equals true
  definition rate_at.donee_completed_age equals 34
  definition rate_at.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition rate_at.domestic_violence_victim equals false
  definition rate_at.terrorism_victim_or_affected equals false
  definition rate_at.preexisting_wealth equals $0.00
  definition rate_at.habitual_home_kept_three_years equals true
  definition rate_at.full_ownership equals true
  definition rate_at.habitual_use_and_retention_in_deed equals true
  assertion rate_at.home_donation_reduction = $99.00

  definition rate_above.donation_amount equals $100.01
  definition rate_above.previous_reduction_base equals $0.00
  definition rate_above.from_ascendant equals true
  definition rate_above.donee_completed_age equals 34
  definition rate_above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition rate_above.domestic_violence_victim equals false
  definition rate_above.terrorism_victim_or_affected equals false
  definition rate_above.preexisting_wealth equals $0.00
  definition rate_above.habitual_home_kept_three_years equals true
  definition rate_above.full_ownership equals true
  definition rate_above.habitual_use_and_retention_in_deed equals true
  assertion rate_above.home_donation_reduction = $99.01

  definition below.donation_amount equals $149,999.99
  definition below.previous_reduction_base equals $0.00
  definition below.from_ascendant equals true
  definition below.donee_completed_age equals 34
  definition below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition below.domestic_violence_victim equals false
  definition below.terrorism_victim_or_affected equals false
  definition below.preexisting_wealth equals $0.00
  definition below.habitual_home_kept_three_years equals true
  definition below.full_ownership equals true
  definition below.habitual_use_and_retention_in_deed equals true
  assertion below.home_donation_reduction = $148,499.99

  definition equal.donation_amount equals $150,000.00
  definition equal.previous_reduction_base equals $0.00
  definition equal.from_ascendant equals true
  definition equal.donee_completed_age equals 34
  definition equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition equal.domestic_violence_victim equals false
  definition equal.terrorism_victim_or_affected equals false
  definition equal.preexisting_wealth equals $0.00
  definition equal.habitual_home_kept_three_years equals true
  definition equal.full_ownership equals true
  definition equal.habitual_use_and_retention_in_deed equals true
  assertion equal.home_donation_reduction = $148,500.00

  definition above.donation_amount equals $150,000.01
  definition above.previous_reduction_base equals $0.00
  definition above.from_ascendant equals true
  definition above.donee_completed_age equals 34
  definition above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition above.domestic_violence_victim equals false
  definition above.terrorism_victim_or_affected equals false
  definition above.preexisting_wealth equals $0.00
  definition above.habitual_home_kept_three_years equals true
  definition above.full_ownership equals true
  definition above.habitual_use_and_retention_in_deed equals true
  assertion above.home_donation_reduction = $148,500.00

  definition special_zero.donation_amount equals $0.00
  definition special_zero.previous_reduction_base equals $0.00
  definition special_zero.from_ascendant equals true
  definition special_zero.donee_completed_age equals 34
  definition special_zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_zero.domestic_violence_victim equals false
  definition special_zero.terrorism_victim_or_affected equals false
  definition special_zero.preexisting_wealth equals $0.00
  definition special_zero.habitual_home_kept_three_years equals true
  definition special_zero.full_ownership equals true
  definition special_zero.habitual_use_and_retention_in_deed equals true
  assertion special_zero.home_donation_reduction = $0.00

  definition special_below.donation_amount equals $249,999.99
  definition special_below.previous_reduction_base equals $0.00
  definition special_below.from_ascendant equals true
  definition special_below.donee_completed_age equals 34
  definition special_below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_below.domestic_violence_victim equals false
  definition special_below.terrorism_victim_or_affected equals false
  definition special_below.preexisting_wealth equals $0.00
  definition special_below.habitual_home_kept_three_years equals true
  definition special_below.full_ownership equals true
  definition special_below.habitual_use_and_retention_in_deed equals true
  assertion special_below.home_donation_reduction = $247,499.99

  definition special_equal.donation_amount equals $250,000.00
  definition special_equal.previous_reduction_base equals $0.00
  definition special_equal.from_ascendant equals true
  definition special_equal.donee_completed_age equals 34
  definition special_equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_equal.domestic_violence_victim equals false
  definition special_equal.terrorism_victim_or_affected equals false
  definition special_equal.preexisting_wealth equals $0.00
  definition special_equal.habitual_home_kept_three_years equals true
  definition special_equal.full_ownership equals true
  definition special_equal.habitual_use_and_retention_in_deed equals true
  assertion special_equal.home_donation_reduction = $247,500.00

  definition special_above.donation_amount equals $250,000.01
  definition special_above.previous_reduction_base equals $0.00
  definition special_above.from_ascendant equals true
  definition special_above.donee_completed_age equals 34
  definition special_above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_above.domestic_violence_victim equals false
  definition special_above.terrorism_victim_or_affected equals false
  definition special_above.preexisting_wealth equals $0.00
  definition special_above.habitual_home_kept_three_years equals true
  definition special_above.full_ownership equals true
  definition special_above.habitual_use_and_retention_in_deed equals true
  assertion special_above.home_donation_reduction = $247,500.00
```

Un céntimo de saldo general y 5.000 € de saldo especial. Se agota cada límite.

```catala
#[test]
declaration scope Test_W8AN04_GiftAggregation_Oracle:
  one_cent_left scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  exhausted scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  special_balance scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  special_exhausted scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_GiftAggregation_Oracle:
  definition one_cent_left.donation_amount equals $10,000.00
  definition one_cent_left.previous_reduction_base equals ($150,000.00 + (-$0.01))
  definition one_cent_left.from_ascendant equals true
  definition one_cent_left.donee_completed_age equals 34
  definition one_cent_left.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition one_cent_left.domestic_violence_victim equals false
  definition one_cent_left.terrorism_victim_or_affected equals false
  definition one_cent_left.preexisting_wealth equals $0.00
  definition one_cent_left.habitual_home_kept_three_years equals true
  definition one_cent_left.full_ownership equals true
  definition one_cent_left.habitual_use_and_retention_in_deed equals true
  assertion one_cent_left.home_donation_reduction = $0.01

  definition exhausted.donation_amount equals $10,000.00
  definition exhausted.previous_reduction_base equals $150,000.00
  definition exhausted.from_ascendant equals true
  definition exhausted.donee_completed_age equals 34
  definition exhausted.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition exhausted.domestic_violence_victim equals false
  definition exhausted.terrorism_victim_or_affected equals false
  definition exhausted.preexisting_wealth equals $0.00
  definition exhausted.habitual_home_kept_three_years equals true
  definition exhausted.full_ownership equals true
  definition exhausted.habitual_use_and_retention_in_deed equals true
  assertion exhausted.home_donation_reduction = $0.00

  definition special_balance.donation_amount equals $10,000.00
  definition special_balance.previous_reduction_base equals $245,000.00
  definition special_balance.from_ascendant equals true
  definition special_balance.donee_completed_age equals 34
  definition special_balance.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition special_balance.domestic_violence_victim equals false
  definition special_balance.terrorism_victim_or_affected equals false
  definition special_balance.preexisting_wealth equals $0.00
  definition special_balance.habitual_home_kept_three_years equals true
  definition special_balance.full_ownership equals true
  definition special_balance.habitual_use_and_retention_in_deed equals true
  assertion special_balance.home_donation_reduction = $4,950.00

  definition special_exhausted.donation_amount equals $10,000.00
  definition special_exhausted.previous_reduction_base equals $250,000.00
  definition special_exhausted.from_ascendant equals true
  definition special_exhausted.donee_completed_age equals 34
  definition special_exhausted.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition special_exhausted.domestic_violence_victim equals false
  definition special_exhausted.terrorism_victim_or_affected equals false
  definition special_exhausted.preexisting_wealth equals $0.00
  definition special_exhausted.habitual_home_kept_three_years equals true
  definition special_exhausted.full_ownership equals true
  definition special_exhausted.habitual_use_and_retention_in_deed equals true
  assertion special_exhausted.home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AN04_GiftWealth_Oracle:
  zero scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  below scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  equal scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  above scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_GiftWealth_Oracle:
  definition zero.donation_amount equals $10,000.00
  definition zero.previous_reduction_base equals $0.00
  definition zero.from_ascendant equals true
  definition zero.donee_completed_age equals 34
  definition zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition zero.domestic_violence_victim equals false
  definition zero.terrorism_victim_or_affected equals false
  definition zero.preexisting_wealth equals $0.00
  definition zero.habitual_home_kept_three_years equals true
  definition zero.full_ownership equals true
  definition zero.habitual_use_and_retention_in_deed equals true
  assertion zero.home_donation_reduction = $9,900.00

  definition below.donation_amount equals $10,000.00
  definition below.previous_reduction_base equals $0.00
  definition below.from_ascendant equals true
  definition below.donee_completed_age equals 34
  definition below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition below.domestic_violence_victim equals false
  definition below.terrorism_victim_or_affected equals false
  definition below.preexisting_wealth equals $402,678.10
  definition below.habitual_home_kept_three_years equals true
  definition below.full_ownership equals true
  definition below.habitual_use_and_retention_in_deed equals true
  assertion below.home_donation_reduction = $9,900.00

  definition equal.donation_amount equals $10,000.00
  definition equal.previous_reduction_base equals $0.00
  definition equal.from_ascendant equals true
  definition equal.donee_completed_age equals 34
  definition equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition equal.domestic_violence_victim equals false
  definition equal.terrorism_victim_or_affected equals false
  definition equal.preexisting_wealth equals $402,678.11
  definition equal.habitual_home_kept_three_years equals true
  definition equal.full_ownership equals true
  definition equal.habitual_use_and_retention_in_deed equals true
  assertion equal.home_donation_reduction = $9,900.00

  definition above.donation_amount equals $10,000.00
  definition above.previous_reduction_base equals $0.00
  definition above.from_ascendant equals true
  definition above.donee_completed_age equals 34
  definition above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition above.domestic_violence_victim equals false
  definition above.terrorism_victim_or_affected equals false
  definition above.preexisting_wealth equals $402,678.12
  definition above.habitual_home_kept_three_years equals true
  definition above.full_ownership equals true
  definition above.habitual_use_and_retention_in_deed equals true
  assertion above.home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AN04_GiftAge_Oracle:
  newborn scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  under scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  birthday scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  over scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  wrong_direction scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  affected scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  concurrent scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_GiftAge_Oracle:
  definition newborn.donation_amount equals $10,000.00
  definition newborn.previous_reduction_base equals $0.00
  definition newborn.from_ascendant equals true
  definition newborn.donee_completed_age equals 0
  definition newborn.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition newborn.domestic_violence_victim equals false
  definition newborn.terrorism_victim_or_affected equals false
  definition newborn.preexisting_wealth equals $0.00
  definition newborn.habitual_home_kept_three_years equals true
  definition newborn.full_ownership equals true
  definition newborn.habitual_use_and_retention_in_deed equals true
  assertion newborn.home_donation_reduction = $9,900.00

  definition under.donation_amount equals $10,000.00
  definition under.previous_reduction_base equals $0.00
  definition under.from_ascendant equals true
  definition under.donee_completed_age equals 34
  definition under.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition under.domestic_violence_victim equals false
  definition under.terrorism_victim_or_affected equals false
  definition under.preexisting_wealth equals $0.00
  definition under.habitual_home_kept_three_years equals true
  definition under.full_ownership equals true
  definition under.habitual_use_and_retention_in_deed equals true
  assertion under.home_donation_reduction = $9,900.00

  definition birthday.donation_amount equals $10,000.00
  definition birthday.previous_reduction_base equals $0.00
  definition birthday.from_ascendant equals true
  definition birthday.donee_completed_age equals 35
  definition birthday.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition birthday.domestic_violence_victim equals false
  definition birthday.terrorism_victim_or_affected equals false
  definition birthday.preexisting_wealth equals $0.00
  definition birthday.habitual_home_kept_three_years equals true
  definition birthday.full_ownership equals true
  definition birthday.habitual_use_and_retention_in_deed equals true
  assertion birthday.home_donation_reduction = $0.00

  definition over.donation_amount equals $10,000.00
  definition over.previous_reduction_base equals $0.00
  definition over.from_ascendant equals true
  definition over.donee_completed_age equals 36
  definition over.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition over.domestic_violence_victim equals false
  definition over.terrorism_victim_or_affected equals false
  definition over.preexisting_wealth equals $0.00
  definition over.habitual_home_kept_three_years equals true
  definition over.full_ownership equals true
  definition over.habitual_use_and_retention_in_deed equals true
  assertion over.home_donation_reduction = $0.00

  definition wrong_direction.donation_amount equals $10,000.00
  definition wrong_direction.previous_reduction_base equals $0.00
  definition wrong_direction.from_ascendant equals false
  definition wrong_direction.donee_completed_age equals 34
  definition wrong_direction.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition wrong_direction.domestic_violence_victim equals false
  definition wrong_direction.terrorism_victim_or_affected equals false
  definition wrong_direction.preexisting_wealth equals $0.00
  definition wrong_direction.habitual_home_kept_three_years equals true
  definition wrong_direction.full_ownership equals true
  definition wrong_direction.habitual_use_and_retention_in_deed equals true
  assertion wrong_direction.home_donation_reduction = $0.00

  definition affected.donation_amount equals $10,000.00
  definition affected.previous_reduction_base equals $0.00
  definition affected.from_ascendant equals true
  definition affected.donee_completed_age equals 45
  definition affected.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition affected.domestic_violence_victim equals false
  definition affected.terrorism_victim_or_affected equals true
  definition affected.preexisting_wealth equals $0.00
  definition affected.habitual_home_kept_three_years equals true
  definition affected.full_ownership equals true
  definition affected.habitual_use_and_retention_in_deed equals true
  assertion affected.home_donation_reduction = $9,900.00

  definition concurrent.donation_amount equals $10,000.00
  definition concurrent.previous_reduction_base equals $0.00
  definition concurrent.from_ascendant equals true
  definition concurrent.donee_completed_age equals 34
  definition concurrent.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition concurrent.domestic_violence_victim equals true
  definition concurrent.terrorism_victim_or_affected equals true
  definition concurrent.preexisting_wealth equals $0.00
  definition concurrent.habitual_home_kept_three_years equals true
  definition concurrent.full_ownership equals true
  definition concurrent.habitual_use_and_retention_in_deed equals true
  assertion concurrent.home_donation_reduction = $9,900.00
```

A los 45 años, solo la discapacidad reconocida habilita estos casos. La banda
superior mantiene el mismo máximo especial.

```catala
#[test]
declaration scope Test_W8AN04_GiftDisability_Oracle:
  degree_0 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  degree_32 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  degree_33 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  degree_34 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  degree_64 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  degree_65 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  degree_66 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_GiftDisability_Oracle:
  definition degree_0.donation_amount equals $200,000.00
  definition degree_0.previous_reduction_base equals $0.00
  definition degree_0.from_ascendant equals true
  definition degree_0.donee_completed_age equals 45
  definition degree_0.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition degree_0.domestic_violence_victim equals false
  definition degree_0.terrorism_victim_or_affected equals false
  definition degree_0.preexisting_wealth equals $0.00
  definition degree_0.habitual_home_kept_three_years equals true
  definition degree_0.full_ownership equals true
  definition degree_0.habitual_use_and_retention_in_deed equals true
  assertion degree_0.home_donation_reduction = $0.00

  definition degree_32.donation_amount equals $200,000.00
  definition degree_32.previous_reduction_base equals $0.00
  definition degree_32.from_ascendant equals true
  definition degree_32.donee_completed_age equals 45
  definition degree_32.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition degree_32.domestic_violence_victim equals false
  definition degree_32.terrorism_victim_or_affected equals false
  definition degree_32.preexisting_wealth equals $0.00
  definition degree_32.habitual_home_kept_three_years equals true
  definition degree_32.full_ownership equals true
  definition degree_32.habitual_use_and_retention_in_deed equals true
  assertion degree_32.home_donation_reduction = $0.00

  definition degree_33.donation_amount equals $200,000.00
  definition degree_33.previous_reduction_base equals $0.00
  definition degree_33.from_ascendant equals true
  definition degree_33.donee_completed_age equals 45
  definition degree_33.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_33.domestic_violence_victim equals false
  definition degree_33.terrorism_victim_or_affected equals false
  definition degree_33.preexisting_wealth equals $0.00
  definition degree_33.habitual_home_kept_three_years equals true
  definition degree_33.full_ownership equals true
  definition degree_33.habitual_use_and_retention_in_deed equals true
  assertion degree_33.home_donation_reduction = $198,000.00

  definition degree_34.donation_amount equals $200,000.00
  definition degree_34.previous_reduction_base equals $0.00
  definition degree_34.from_ascendant equals true
  definition degree_34.donee_completed_age equals 45
  definition degree_34.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_34.domestic_violence_victim equals false
  definition degree_34.terrorism_victim_or_affected equals false
  definition degree_34.preexisting_wealth equals $0.00
  definition degree_34.habitual_home_kept_three_years equals true
  definition degree_34.full_ownership equals true
  definition degree_34.habitual_use_and_retention_in_deed equals true
  assertion degree_34.home_donation_reduction = $198,000.00

  definition degree_64.donation_amount equals $200,000.00
  definition degree_64.previous_reduction_base equals $0.00
  definition degree_64.from_ascendant equals true
  definition degree_64.donee_completed_age equals 45
  definition degree_64.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_64.domestic_violence_victim equals false
  definition degree_64.terrorism_victim_or_affected equals false
  definition degree_64.preexisting_wealth equals $0.00
  definition degree_64.habitual_home_kept_three_years equals true
  definition degree_64.full_ownership equals true
  definition degree_64.habitual_use_and_retention_in_deed equals true
  assertion degree_64.home_donation_reduction = $198,000.00

  definition degree_65.donation_amount equals $200,000.00
  definition degree_65.previous_reduction_base equals $0.00
  definition degree_65.from_ascendant equals true
  definition degree_65.donee_completed_age equals 45
  definition degree_65.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition degree_65.domestic_violence_victim equals false
  definition degree_65.terrorism_victim_or_affected equals false
  definition degree_65.preexisting_wealth equals $0.00
  definition degree_65.habitual_home_kept_three_years equals true
  definition degree_65.full_ownership equals true
  definition degree_65.habitual_use_and_retention_in_deed equals true
  assertion degree_65.home_donation_reduction = $198,000.00

  definition degree_66.donation_amount equals $200,000.00
  definition degree_66.previous_reduction_base equals $0.00
  definition degree_66.from_ascendant equals true
  definition degree_66.donee_completed_age equals 45
  definition degree_66.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition degree_66.domestic_violence_victim equals false
  definition degree_66.terrorism_victim_or_affected equals false
  definition degree_66.preexisting_wealth equals $0.00
  definition degree_66.habitual_home_kept_three_years equals true
  definition degree_66.full_ownership equals true
  definition degree_66.habitual_use_and_retention_in_deed equals true
  assertion degree_66.home_donation_reduction = $198,000.00
```

Orden inscrita vigente o sentencia firme acreditada a los 9, 10 y 11 años.
El expediente entrega el indicador de víctima.

```catala
#[test]
declaration scope Test_W8AN04_GiftProtection_Oracle:
  order scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  year_9 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  year_10 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  year_11 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_GiftProtection_Oracle:
  definition order.donation_amount equals $10,000.00
  definition order.previous_reduction_base equals $0.00
  definition order.from_ascendant equals true
  definition order.donee_completed_age equals 45
  definition order.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition order.domestic_violence_victim equals true
  definition order.terrorism_victim_or_affected equals false
  definition order.preexisting_wealth equals $0.00
  definition order.habitual_home_kept_three_years equals true
  definition order.full_ownership equals true
  definition order.habitual_use_and_retention_in_deed equals true
  assertion order.home_donation_reduction = $9,900.00

  definition year_9.donation_amount equals $10,000.00
  definition year_9.previous_reduction_base equals $0.00
  definition year_9.from_ascendant equals true
  definition year_9.donee_completed_age equals 45
  definition year_9.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_9.domestic_violence_victim equals true
  definition year_9.terrorism_victim_or_affected equals false
  definition year_9.preexisting_wealth equals $0.00
  definition year_9.habitual_home_kept_three_years equals true
  definition year_9.full_ownership equals true
  definition year_9.habitual_use_and_retention_in_deed equals true
  assertion year_9.home_donation_reduction = $9,900.00

  definition year_10.donation_amount equals $10,000.00
  definition year_10.previous_reduction_base equals $0.00
  definition year_10.from_ascendant equals true
  definition year_10.donee_completed_age equals 45
  definition year_10.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_10.domestic_violence_victim equals true
  definition year_10.terrorism_victim_or_affected equals false
  definition year_10.preexisting_wealth equals $0.00
  definition year_10.habitual_home_kept_three_years equals true
  definition year_10.full_ownership equals true
  definition year_10.habitual_use_and_retention_in_deed equals true
  assertion year_10.home_donation_reduction = $9,900.00

  definition year_11.donation_amount equals $10,000.00
  definition year_11.previous_reduction_base equals $0.00
  definition year_11.from_ascendant equals true
  definition year_11.donee_completed_age equals 45
  definition year_11.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_11.domestic_violence_victim equals false
  definition year_11.terrorism_victim_or_affected equals false
  definition year_11.preexisting_wealth equals $0.00
  definition year_11.habitual_home_kept_three_years equals true
  definition year_11.full_ownership equals true
  definition year_11.habitual_use_and_retention_in_deed equals true
  assertion year_11.home_donation_reduction = $0.00
```

Permanencia al transmitir a los cero, dos, tres y cuatro años y falta de cada
requisito específico de la modalidad.

```catala
#[test]
declaration scope Test_W8AN04_GiftConditions_Oracle:
  immediate_sale scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  year_2 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  year_3 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  year_4 scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  bare_ownership scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift
  missing_deed_clause scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_GiftConditions_Oracle:
  definition immediate_sale.donation_amount equals $10,000.00
  definition immediate_sale.previous_reduction_base equals $0.00
  definition immediate_sale.from_ascendant equals true
  definition immediate_sale.donee_completed_age equals 34
  definition immediate_sale.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition immediate_sale.domestic_violence_victim equals false
  definition immediate_sale.terrorism_victim_or_affected equals false
  definition immediate_sale.preexisting_wealth equals $0.00
  definition immediate_sale.habitual_home_kept_three_years equals false
  definition immediate_sale.full_ownership equals true
  definition immediate_sale.habitual_use_and_retention_in_deed equals true
  assertion immediate_sale.home_donation_reduction = $0.00

  definition year_2.donation_amount equals $10,000.00
  definition year_2.previous_reduction_base equals $0.00
  definition year_2.from_ascendant equals true
  definition year_2.donee_completed_age equals 34
  definition year_2.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_2.domestic_violence_victim equals false
  definition year_2.terrorism_victim_or_affected equals false
  definition year_2.preexisting_wealth equals $0.00
  definition year_2.habitual_home_kept_three_years equals false
  definition year_2.full_ownership equals true
  definition year_2.habitual_use_and_retention_in_deed equals true
  assertion year_2.home_donation_reduction = $0.00

  definition year_3.donation_amount equals $10,000.00
  definition year_3.previous_reduction_base equals $0.00
  definition year_3.from_ascendant equals true
  definition year_3.donee_completed_age equals 34
  definition year_3.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_3.domestic_violence_victim equals false
  definition year_3.terrorism_victim_or_affected equals false
  definition year_3.preexisting_wealth equals $0.00
  definition year_3.habitual_home_kept_three_years equals true
  definition year_3.full_ownership equals true
  definition year_3.habitual_use_and_retention_in_deed equals true
  assertion year_3.home_donation_reduction = $9,900.00

  definition year_4.donation_amount equals $10,000.00
  definition year_4.previous_reduction_base equals $0.00
  definition year_4.from_ascendant equals true
  definition year_4.donee_completed_age equals 34
  definition year_4.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition year_4.domestic_violence_victim equals false
  definition year_4.terrorism_victim_or_affected equals false
  definition year_4.preexisting_wealth equals $0.00
  definition year_4.habitual_home_kept_three_years equals true
  definition year_4.full_ownership equals true
  definition year_4.habitual_use_and_retention_in_deed equals true
  assertion year_4.home_donation_reduction = $9,900.00

  definition bare_ownership.donation_amount equals $10,000.00
  definition bare_ownership.previous_reduction_base equals $0.00
  definition bare_ownership.from_ascendant equals true
  definition bare_ownership.donee_completed_age equals 34
  definition bare_ownership.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition bare_ownership.domestic_violence_victim equals false
  definition bare_ownership.terrorism_victim_or_affected equals false
  definition bare_ownership.preexisting_wealth equals $0.00
  definition bare_ownership.habitual_home_kept_three_years equals true
  definition bare_ownership.full_ownership equals false
  definition bare_ownership.habitual_use_and_retention_in_deed equals true
  assertion bare_ownership.home_donation_reduction = $0.00

  definition missing_deed_clause.donation_amount equals $10,000.00
  definition missing_deed_clause.previous_reduction_base equals $0.00
  definition missing_deed_clause.from_ascendant equals true
  definition missing_deed_clause.donee_completed_age equals 34
  definition missing_deed_clause.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition missing_deed_clause.domestic_violence_victim equals false
  definition missing_deed_clause.terrorism_victim_or_affected equals false
  definition missing_deed_clause.preexisting_wealth equals $0.00
  definition missing_deed_clause.habitual_home_kept_three_years equals true
  definition missing_deed_clause.full_ownership equals true
  definition missing_deed_clause.habitual_use_and_retention_in_deed equals false
  assertion missing_deed_clause.home_donation_reduction = $0.00
```
