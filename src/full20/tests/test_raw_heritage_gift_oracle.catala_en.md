> Using Raw_heritage_gift

```catala

#[test]
declaration scope Oracle_RawHeritageGift_1:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_1:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2026-06-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_2:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_2:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_3:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_3:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2026-06-05|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_4:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_4:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_5:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_5:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_6:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_6:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_7:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_7:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_8:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_8:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_9:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_9:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-05|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_10:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_10:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_11:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_11:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-06|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_12:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_12:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-06|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_13:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_13:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2026-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawHeritageGift_14:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_14:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawHeritageGift_15:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_15:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_16:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_16:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-05|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawHeritageGift_17:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_17:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawHeritageGift_18:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_18:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 2
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_19:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_19:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 3
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_20:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_20:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 4
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_21:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_21:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 5
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_22:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_22:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_23:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_23:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals true
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_24:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_24:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2031-06-06|
  definition result.substantial_risk equals true
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_25:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_25:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_26:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_26:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals true
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_27:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_27:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2031-06-06|
  definition result.substantial_risk equals true
  definition result.gratuitous equals false
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_28:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_28:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals true
  definition result.recipient equals 1
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_29:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_29:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 1
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_30:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_30:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals true
  definition result.recipient equals 2
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_31:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_31:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals false
  definition result.recipient equals 2
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHeritageGift_32:
  output result scope Raw_heritage_gift.RawHeritageGift

scope Oracle_RawHeritageGift_32:
  definition result.gift_date equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  definition result.gratuitous equals true
  definition result.recipient equals 0
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false
```
