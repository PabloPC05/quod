> Using Raw_heritage_gift

```catala
#[test]
declaration scope Check_RawHeritageGift_0:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_0:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2026-05-05|
  assertion result.pending = true
  assertion result.maintained = false

#[test]
declaration scope Check_RawHeritageGift_1:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_1:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-04|
  definition result.owner_died equals true
  definition result.death_date equals |2026-03-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.exception_applies = true
  assertion result.maintained = true

#[test]
declaration scope Check_RawHeritageGift_2:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_2:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-03-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.breach = true

#[test]
declaration scope Check_RawHeritageGift_3:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_3:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2026-05-05|
  assertion result.pending = false
  assertion result.maintained = true

#[test]
declaration scope Check_RawHeritageGift_4:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_4:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-05|
  definition result.owner_died equals true
  definition result.death_date equals |2026-03-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.exception_applies = true
  assertion result.maintained = true

#[test]
declaration scope Check_RawHeritageGift_5:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_5:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-03-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.breach = true

#[test]
declaration scope Check_RawHeritageGift_6:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_6:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2026-05-05|
  assertion result.pending = false
  assertion result.maintained = true

#[test]
declaration scope Check_RawHeritageGift_7:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_7:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-06|
  definition result.owner_died equals true
  definition result.death_date equals |2026-03-01|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2026-01-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.exception_applies = true
  assertion result.maintained = true

#[test]
declaration scope Check_RawHeritageGift_8:
  output result scope Raw_heritage_gift.RawHeritageGift
scope Check_RawHeritageGift_8:
  definition result.gift_date equals |2021-05-05|
  definition result.reference_date equals |2026-05-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-01-01|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-03-01|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2026-01-01|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.breach = true

```
