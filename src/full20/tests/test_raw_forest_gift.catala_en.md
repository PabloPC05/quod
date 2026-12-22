> Using Raw_forest_gift

```catala
#[test]
declaration scope Check_RawForestGift_0:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_0:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.deadline = |2026-05-05|
  assertion result.pending = true
  assertion result.maintained = false

#[test]
declaration scope Check_RawForestGift_1:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_1:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-04|
  definition result.owner_died equals true
  definition result.death_date equals |2026-03-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.exception_applies = true
  assertion result.maintained = true

#[test]
declaration scope Check_RawForestGift_2:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_2:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-03-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.breach = true

#[test]
declaration scope Check_RawForestGift_3:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_3:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.deadline = |2026-05-05|
  assertion result.pending = false
  assertion result.maintained = true

#[test]
declaration scope Check_RawForestGift_4:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_4:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-05|
  definition result.owner_died equals true
  definition result.death_date equals |2026-03-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.exception_applies = true
  assertion result.maintained = true

#[test]
declaration scope Check_RawForestGift_5:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_5:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-03-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.breach = true

#[test]
declaration scope Check_RawForestGift_6:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_6:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.deadline = |2026-05-05|
  assertion result.pending = false
  assertion result.maintained = true

#[test]
declaration scope Check_RawForestGift_7:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_7:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-06|
  definition result.owner_died equals true
  definition result.death_date equals |2026-03-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.exception_applies = true
  assertion result.maintained = true

#[test]
declaration scope Check_RawForestGift_8:
  output result scope Raw_forest_gift.RawForestGift
scope Check_RawForestGift_8:
  definition result.gift_date equals |2016-05-05|
  definition result.reference_date equals |2026-05-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-03-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  assertion result.breach = true

```
