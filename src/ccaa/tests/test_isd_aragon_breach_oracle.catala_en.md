> Using Isd_aragon_breach

# W8-AR-03 · ISD 2026 · Aragón · Pérdida sobrevenida · Oracle

El art. 133-3 exige la cuota omitida y los intereses en los incumplimientos enumerados. El plazo arranca el día siguiente y se contrasta el salto de enero a febrero.

```catala
#[test]
declaration scope Test_AragonIsdBreachCent_Oracle:
  result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreachCent_Oracle:
  definition result.breach_date equals |2026-01-30|
  definition result.unpaid_tax equals $0.01
  definition result.late_interest equals $0.00
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-02-28|
  assertion result.amount_due = $0.01
```

```catala
#[test]
declaration scope Test_AragonIsdBreachNoBalance_Oracle:
  result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreachNoBalance_Oracle:
  definition result.breach_date equals |2026-01-30|
  definition result.unpaid_tax equals $0.00
  definition result.late_interest equals $0.00
  definition result.covered_breach equals true
  assertion result.amendment_deadline = |2026-02-28|
  assertion result.amount_due = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdBreachExcluded_Oracle:
  result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreachExcluded_Oracle:
  definition result.breach_date equals |2026-01-30|
  definition result.unpaid_tax equals -$0.01
  definition result.late_interest equals $0.00
  definition result.covered_breach equals false
  assertion result.amended_return_due = false
  assertion result.amount_due = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdBreachSpecialDeadline_Oracle:
  result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreachSpecialDeadline_Oracle:
  definition result.breach_date equals |2026-01-30|
  definition result.unpaid_tax equals $500.00
  definition result.late_interest equals $10.00
  definition result.covered_breach equals false
  assertion result.amended_return_due = false
  assertion result.amount_due = $0.00
```

## Mes desde el día siguiente al incumplimiento

```catala
#[test]
declaration scope Test_AragonIsdBreachDayBefore_Oracle:
  result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreachDayBefore_Oracle:
  definition result.breach_date equals |2026-01-29|
  definition result.unpaid_tax equals $99.99
  definition result.late_interest equals $0.03
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-02-28|
  assertion result.amount_due = $100.02
```

```catala
#[test]
declaration scope Test_AragonIsdBreachJanuary_Oracle:
  result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreachJanuary_Oracle:
  definition result.breach_date equals |2026-01-30|
  definition result.unpaid_tax equals $99.99
  definition result.late_interest equals $0.03
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-02-28|
  assertion result.amount_due = $100.02
```

```catala
#[test]
declaration scope Test_AragonIsdBreachMonthEnd_Oracle:
  result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreachMonthEnd_Oracle:
  definition result.breach_date equals |2026-01-31|
  definition result.unpaid_tax equals $99.99
  definition result.late_interest equals $0.03
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-03-01|
  assertion result.amount_due = $100.02
```

```catala
#[test]
declaration scope Test_AragonIsdBreachFebruary_Oracle:
  result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreachFebruary_Oracle:
  definition result.breach_date equals |2026-02-01|
  definition result.unpaid_tax equals $99.99
  definition result.late_interest equals $0.03
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-03-02|
  assertion result.amount_due = $100.02
```
