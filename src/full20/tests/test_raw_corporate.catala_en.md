> Using Raw_corporate

```catala
#[test]
declaration scope Check_RawCorporate_0:
  output result scope Raw_corporate.RawCorporate
scope Check_RawCorporate_0:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals true
  definition result.dissolution_date equals |2026-06-30|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals false
  definition result.old_rate equals 0.00000000
  definition result.new_rate equals 0.00000000
  definition result.old_regime equals 0
  definition result.new_regime equals 0
  assertion result.accrual_date = |2026-06-30|

#[test]
declaration scope Check_RawCorporate_1:
  output result scope Raw_corporate.RawCorporate
scope Check_RawCorporate_1:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-06-30|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals false
  definition result.old_rate equals 0.00000000
  definition result.new_rate equals 0.00000000
  definition result.old_regime equals 0
  definition result.new_regime equals 0
  assertion result.accrual_date = |2026-12-31|

```
