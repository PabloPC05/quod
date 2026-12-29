> Using Isd_aragon_donation_startup

# W8-AR-15 · ISD 2026 · Aragón · Donaciones · creación de empleo · Oracle

La inversión efectiva genera el 99 % dentro de los dieciocho meses si hay al menos otro trabajador a jornada completa. El mantenimiento de cinco años llega clasificado y la interfaz no expone el mes de regularización.

## Inversión desde el devengo hasta el último día de septiembre

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupNegative_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupNegative_Oracle:
  definition result.invested_amount equals -$0.01
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupZero_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupZero_Oracle:
  definition result.invested_amount equals $0.00
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupCent_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupCent_Oracle:
  definition result.invested_amount equals $0.01
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $0.01
  assertion result.startup_reduction_exact = 0.0099
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupRoundDown_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupRoundDown_Oracle:
  definition result.invested_amount equals $202.51
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $200.48
  assertion result.startup_reduction_exact = 200.4849
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupImmediate_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupImmediate_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2026-03-31|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $200.47
  assertion result.startup_reduction_exact = 200.4651
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupEve_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupEve_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $200.47
  assertion result.startup_reduction_exact = 200.4651
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupDeadline_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupDeadline_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $200.47
  assertion result.startup_reduction_exact = 200.4651
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupLateInvestment_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupLateInvestment_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-10-01|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

## Actividad, empleo y opción en plazo

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupNoActivity_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupNoActivity_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals false
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupNoOtherWorker_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupNoOtherWorker_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 0
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupTwoWorkers_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupTwoWorkers_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 2
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $200.47
  assertion result.startup_reduction_exact = 200.4651
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupJobLoss_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupJobLoss_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals false
  definition result.elected_in_time equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationStartupLateElection_Oracle:
  result scope Isd_aragon_donation_startup.AragonIsdDonationStartup

scope Test_AragonIsdDonationStartupLateElection_Oracle:
  definition result.invested_amount equals $202.49
  definition result.accrual_date equals |2026-03-31|
  definition result.investment_date equals |2027-09-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```
