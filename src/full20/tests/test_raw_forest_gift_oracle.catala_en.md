> Using Raw_forest_gift

```catala

#[test]
declaration scope Oracle_RawForestGift_1:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_1:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2026-06-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_2:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_2:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_3:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_3:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2026-06-05|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_4:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_4:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_5:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_5:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_6:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_6:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2036-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_7:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_7:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_8:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_8:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2036-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_9:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_9:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2036-06-05|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_10:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_10:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_11:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_11:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2036-06-06|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_12:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_12:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2036-06-06|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_13:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_13:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2026-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawForestGift_14:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_14:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawForestGift_15:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_15:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2036-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_16:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_16:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2036-06-05|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawForestGift_17:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_17:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2036-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawForestGift_18:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_18:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 2
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_19:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_19:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 3
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_20:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_20:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 4
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_21:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_21:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 5
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_22:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_22:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_23:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_23:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals true
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_24:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_24:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2036-06-06|
  definition result.substantial_risk equals true
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_25:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_25:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_26:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_26:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2036-06-04|
  definition result.substantial_risk equals true
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawForestGift_27:
  output result scope Raw_forest_gift.RawForestGift

scope Oracle_RawForestGift_27:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2036-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2036-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2036-06-06|
  definition result.substantial_risk equals true
  assertion result.deadline = |2036-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false
```
