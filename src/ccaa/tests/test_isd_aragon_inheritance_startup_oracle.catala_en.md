> Using Isd_aragon_inheritance_startup

# W8-AR-09 · ISD 2026 · Aragón · Sucesiones · creación de empleo · Oracle

La inversión efectiva genera el 99 % dentro de los dieciocho meses si hay al menos otro trabajador a jornada completa. El mantenimiento de cinco años llega clasificado y la interfaz no expone el mes de regularización. Se comprueban por separado las dos remisiones de vivienda según el ADR 084 §2.

## Inversión desde el devengo hasta el último día de septiembre

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupNegative_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupNegative_Oracle:
  definition result.invested_amount equals -$0.01
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupZero_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupZero_Oracle:
  definition result.invested_amount equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupCent_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupCent_Oracle:
  definition result.invested_amount equals $0.01
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.01
  assertion result.startup_reduction_exact = 0.0099
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupRoundDown_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupRoundDown_Oracle:
  definition result.invested_amount equals $202.51
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $200.48
  assertion result.startup_reduction_exact = 200.4849
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupImmediate_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupImmediate_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2026-03-31|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $200.47
  assertion result.startup_reduction_exact = 200.4651
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupEve_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupEve_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $200.47
  assertion result.startup_reduction_exact = 200.4651
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupDeadline_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupDeadline_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $200.47
  assertion result.startup_reduction_exact = 200.4651
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupLateInvestment_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupLateInvestment_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-10-01|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

## Actividad, empleo y opción en plazo

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupNoActivity_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupNoActivity_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals false
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupNoOtherWorker_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupNoOtherWorker_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 0
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupTwoWorkers_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupTwoWorkers_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 2
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $200.47
  assertion result.startup_reduction_exact = 200.4651
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupJobLoss_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupJobLoss_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals false
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupLateElection_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupLateElection_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals false
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

## Adjudicatario, incompatibilidad familiar y revisión de vivienda

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupNonInvestor_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupNonInvestor_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals false
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupFamily_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupFamily_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals true
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupHomeReduction_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupHomeReduction_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals true
  definition result.housing_bonus_elected equals false
  assertion result.cross_reference_review = true
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartupHomeBonus_Oracle:
  result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartupHomeBonus_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals true
  assertion result.cross_reference_review = true
```
