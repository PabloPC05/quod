> Using Raw_corporate

```catala

#[test]
declaration scope Oracle_RawCorporate_1:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_1:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_2:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_2:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals true
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-01-01|
  assertion result.accrual_date = |2026-01-01|

#[test]
declaration scope Oracle_RawCorporate_3:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_3:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals true
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-01-01|
  assertion result.accrual_date = |2026-01-01|

#[test]
declaration scope Oracle_RawCorporate_4:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_4:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals true
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals true
  definition result.still_subject equals false
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-01-01|
  assertion result.accrual_date = |2026-01-01|

#[test]
declaration scope Oracle_RawCorporate_5:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_5:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals true
  definition result.dissolution_date equals |2026-12-30|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-30|
  assertion result.accrual_date = |2026-12-30|

#[test]
declaration scope Oracle_RawCorporate_6:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_6:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals true
  definition result.move_date equals |2026-12-30|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-30|
  assertion result.accrual_date = |2026-12-30|

#[test]
declaration scope Oracle_RawCorporate_7:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_7:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals true
  definition result.change_date equals |2026-12-30|
  definition result.form_changed equals true
  definition result.still_subject equals false
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-30|
  assertion result.accrual_date = |2026-12-30|

#[test]
declaration scope Oracle_RawCorporate_8:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_8:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals true
  definition result.dissolution_date equals |2026-12-31|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_9:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_9:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals true
  definition result.move_date equals |2026-12-31|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_10:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_10:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals true
  definition result.change_date equals |2026-12-31|
  definition result.form_changed equals true
  definition result.still_subject equals false
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_11:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_11:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals true
  definition result.dissolution_date equals |2027-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_12:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_12:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals true
  definition result.move_date equals |2027-01-01|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_13:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_13:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals true
  definition result.change_date equals |2027-01-01|
  definition result.form_changed equals true
  definition result.still_subject equals false
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_14:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_14:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals true
  definition result.dissolution_date equals |2026-10-10|
  definition result.moved_abroad equals true
  definition result.move_date equals |2026-06-22|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-06-22|
  assertion result.accrual_date = |2026-06-22|

#[test]
declaration scope Oracle_RawCorporate_15:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_15:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals true
  definition result.dissolution_date equals |2026-06-22|
  definition result.moved_abroad equals true
  definition result.move_date equals |2026-10-10|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-06-22|
  assertion result.accrual_date = |2026-06-22|

#[test]
declaration scope Oracle_RawCorporate_16:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_16:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals true
  definition result.move_date equals |2026-10-10|
  definition result.legal_change equals true
  definition result.change_date equals |2026-06-22|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.23
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-06-22|
  assertion result.accrual_date = |2026-06-22|

#[test]
declaration scope Oracle_RawCorporate_17:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_17:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals true
  definition result.change_date equals |2026-06-22|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 2
  assertion result.period_end = |2026-06-22|
  assertion result.accrual_date = |2026-06-22|

#[test]
declaration scope Oracle_RawCorporate_18:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_18:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals true
  definition result.change_date equals |2026-06-22|
  definition result.form_changed equals true
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_19:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_19:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals false
  definition result.dissolution_date equals |2026-01-01|
  definition result.moved_abroad equals false
  definition result.move_date equals |2026-01-01|
  definition result.legal_change equals true
  definition result.change_date equals |2026-06-22|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-12-31|
  assertion result.accrual_date = |2026-12-31|

#[test]
declaration scope Oracle_RawCorporate_20:
  output result scope Raw_corporate.RawCorporate

scope Oracle_RawCorporate_20:
  definition result.period_start equals |2026-01-01|
  definition result.financial_close equals |2026-12-31|
  definition result.dissolved equals true
  definition result.dissolution_date equals |2026-06-22|
  definition result.moved_abroad equals true
  definition result.move_date equals |2026-06-22|
  definition result.legal_change equals false
  definition result.change_date equals |2026-01-01|
  definition result.form_changed equals false
  definition result.still_subject equals true
  definition result.old_rate equals 0.25
  definition result.new_rate equals 0.25
  definition result.old_regime equals 1
  definition result.new_regime equals 1
  assertion result.period_end = |2026-06-22|
  assertion result.accrual_date = |2026-06-22|
```
