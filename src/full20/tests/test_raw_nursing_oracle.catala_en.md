> Using Raw_nursing

```catala

#[test]
declaration scope Oracle_RawNursing_1:
  output result scope Raw_nursing.RawNursing

scope Oracle_RawNursing_1:
  definition result.birth_date equals |2025-05-31|
  definition result.reference_date equals |2025-05-31|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $100.08
  assertion result.expired = false
  assertion result.daily_subsidy = $0.00
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawNursing_2:
  output result scope Raw_nursing.RawNursing

scope Oracle_RawNursing_2:
  definition result.birth_date equals |2025-05-31|
  definition result.reference_date equals |2026-02-27|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $100.08
  assertion result.expired = false
  assertion result.daily_subsidy = $0.00
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawNursing_3:
  output result scope Raw_nursing.RawNursing

scope Oracle_RawNursing_3:
  definition result.birth_date equals |2025-05-31|
  definition result.reference_date equals |2026-02-28|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $100.08
  assertion result.expired = false
  assertion result.daily_subsidy = $6.26
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawNursing_4:
  output result scope Raw_nursing.RawNursing

scope Oracle_RawNursing_4:
  definition result.birth_date equals |2025-05-31|
  definition result.reference_date equals |2026-03-01|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $100.08
  assertion result.expired = false
  assertion result.daily_subsidy = $6.26
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawNursing_5:
  output result scope Raw_nursing.RawNursing

scope Oracle_RawNursing_5:
  definition result.birth_date equals |2025-05-31|
  definition result.reference_date equals |2026-05-30|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $100.08
  assertion result.expired = false
  assertion result.daily_subsidy = $6.26
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawNursing_6:
  output result scope Raw_nursing.RawNursing

scope Oracle_RawNursing_6:
  definition result.birth_date equals |2025-05-31|
  definition result.reference_date equals |2026-05-31|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $100.08
  assertion result.expired = true
  assertion result.daily_subsidy = $0.00
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawNursing_7:
  output result scope Raw_nursing.RawNursing

scope Oracle_RawNursing_7:
  definition result.birth_date equals |2025-05-31|
  definition result.reference_date equals |2026-06-01|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $100.08
  assertion result.expired = true
  assertion result.daily_subsidy = $0.00
  assertion result.needs_review = false
```
