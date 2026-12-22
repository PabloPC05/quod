> Using Raw_nursing

```catala
#[test]
declaration scope Check_RawNursing_0:
  output result scope Raw_nursing.RawNursing
scope Check_RawNursing_0:
  definition result.birth_date equals |2025-01-01|
  definition result.reference_date equals |2025-11-30|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $80.00
  assertion result.expired = false
  assertion result.daily_subsidy = $5.00

#[test]
declaration scope Check_RawNursing_1:
  output result scope Raw_nursing.RawNursing
scope Check_RawNursing_1:
  definition result.birth_date equals |2025-01-01|
  definition result.reference_date equals |2025-12-01|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $80.00
  assertion result.expired = false
  assertion result.daily_subsidy = $5.00

#[test]
declaration scope Check_RawNursing_2:
  output result scope Raw_nursing.RawNursing
scope Check_RawNursing_2:
  definition result.birth_date equals |2025-01-01|
  definition result.reference_date equals |2025-12-02|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $80.00
  assertion result.expired = false
  assertion result.daily_subsidy = $5.00

#[test]
declaration scope Check_RawNursing_3:
  output result scope Raw_nursing.RawNursing
scope Check_RawNursing_3:
  definition result.birth_date equals |2025-01-01|
  definition result.reference_date equals |2025-12-31|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $80.00
  assertion result.expired = false
  assertion result.daily_subsidy = $5.00

#[test]
declaration scope Check_RawNursing_4:
  output result scope Raw_nursing.RawNursing
scope Check_RawNursing_4:
  definition result.birth_date equals |2025-01-01|
  definition result.reference_date equals |2026-01-01|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $80.00
  assertion result.expired = true
  assertion result.daily_subsidy = $0.00

#[test]
declaration scope Check_RawNursing_5:
  output result scope Raw_nursing.RawNursing
scope Check_RawNursing_5:
  definition result.birth_date equals |2025-01-01|
  definition result.reference_date equals |2026-01-02|
  definition result.regular_minutes equals 480
  definition result.current_minutes equals 450
  definition result.daily_base equals $80.00
  assertion result.expired = true
  assertion result.daily_subsidy = $0.00

```
