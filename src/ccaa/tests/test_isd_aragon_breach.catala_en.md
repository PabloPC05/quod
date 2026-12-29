> Using Isd_aragon_breach

# W8-AR-03 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdBreach_AmountZero:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_AmountZero:
  definition result.breach_date equals |2026-01-31|
  definition result.unpaid_tax equals $0.00
  definition result.late_interest equals $0.00
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-03-01|
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_AragonIsdBreach_AmountBelow:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_AmountBelow:
  definition result.breach_date equals |2026-01-31|
  definition result.unpaid_tax equals -$0.01
  definition result.late_interest equals $0.00
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-03-01|
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_AragonIsdBreach_AmountAt:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_AmountAt:
  definition result.breach_date equals |2026-01-31|
  definition result.unpaid_tax equals $0.00
  definition result.late_interest equals $0.00
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-03-01|
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_AragonIsdBreach_AmountAbove:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_AmountAbove:
  definition result.breach_date equals |2026-01-31|
  definition result.unpaid_tax equals $0.01
  definition result.late_interest equals $0.00
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-03-01|
  assertion result.amount_due = $0.01

#[test]
declaration scope Test_AragonIsdBreach_MonthEnd0:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_MonthEnd0:
  definition result.breach_date equals |2026-01-29|
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $3.05
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-02-28|
  assertion result.amount_due = $103.05

#[test]
declaration scope Test_AragonIsdBreach_MonthEnd1:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_MonthEnd1:
  definition result.breach_date equals |2026-01-30|
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $3.05
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-02-28|
  assertion result.amount_due = $103.05

#[test]
declaration scope Test_AragonIsdBreach_MonthEnd2:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_MonthEnd2:
  definition result.breach_date equals |2026-01-31|
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $3.05
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-03-01|
  assertion result.amount_due = $103.05

#[test]
declaration scope Test_AragonIsdBreach_MonthEnd3:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_MonthEnd3:
  definition result.breach_date equals |2026-02-01|
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $3.05
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2026-03-02|
  assertion result.amount_due = $103.05

#[test]
declaration scope Test_AragonIsdBreach_SpecialBreach:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_SpecialBreach:
  definition result.breach_date equals |2026-01-31|
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $3.00
  definition result.covered_breach equals false
  assertion result.amended_return_due = false
  assertion result.amendment_deadline = |2026-03-01|
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_AragonIsdBreach_LeapMonth:
  output result scope Isd_aragon_breach.AragonIsdBreach

scope Test_AragonIsdBreach_LeapMonth:
  definition result.breach_date equals |2024-01-30|
  definition result.unpaid_tax equals $0.00
  definition result.late_interest equals $0.00
  definition result.covered_breach equals true
  assertion result.amended_return_due = true
  assertion result.amendment_deadline = |2024-02-29|
  assertion result.amount_due = $0.00
```
