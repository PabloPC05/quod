> Using Isd_aragon_fiduciary

# W8-AR-04 · ISD 2026 · Aragón · Ejecuciones y pagos fiduciarios · Oracle

El art. 133-2 acumula las ejecuciones del mismo adquirente y comparte el límite familiar. La DT primera restringe el crédito a la menor de la cuota imputable y la parte del pago que sigue disponible.

## Herencia pendiente y opción del administrador

La opción del art. 133-2.5 por autoliquidar con cargo a la herencia yacente
sustituye a la declaración informativa del apartado 2 para la parte pendiente.
Sin opción o con opción tardía se mantiene la obligación anual hasta completar
la ejecución.

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryElectionAbsent_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryElectionAbsent_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals false
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryElectionImmediate_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryElectionImmediate_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content |2026-01-31|
  definition result.unassigned_assets equals true
  definition result.execution_made equals false
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = false
  assertion result.estate_election = true
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryElectionEve_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryElectionEve_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content |2026-07-30|
  definition result.unassigned_assets equals true
  definition result.execution_made equals false
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = false
  assertion result.estate_election = true
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryElectionSixMonths_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryElectionSixMonths_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content |2026-07-31|
  definition result.unassigned_assets equals true
  definition result.execution_made equals false
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = false
  assertion result.estate_election = true
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryElectionLate_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryElectionLate_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content |2026-08-01|
  definition result.unassigned_assets equals true
  definition result.execution_made equals false
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryPartial_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryPartial_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals [$120.00]
  definition result.prior_family_relief equals $75.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $120.00
  assertion result.family_limit_used = $75.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryPartialWithoutExecution_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryPartialWithoutExecution_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals false
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryCompletion_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryCompletion_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content |2026-07-31|
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals [$120.00; $100.01]
  definition result.prior_family_relief equals $175.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = true
  assertion result.supplementary_assessment = true
  assertion result.prior_fiduciary_base = $220.01
  assertion result.family_limit_used = $175.00
  assertion result.fiduciary_credit = $0.00
```

## Cuota imputable y crédito no agotado

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryPaymentLimit_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryPaymentLimit_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $70.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $60.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryTaxLimit_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryTaxLimit_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $35.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $35.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryRefund_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryRefund_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $70.00
  definition result.refund_requested equals true
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryOtherCredit_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryOtherCredit_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $70.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals true
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryExhausted_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryExhausted_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $100.00
  definition result.eligible_execution_tax equals $70.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryNegative_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryNegative_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals -$0.01
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryZero_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryZero_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $0.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdFiduciaryCent_Oracle:
  result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciaryCent_Oracle:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $0.01
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.01
```
