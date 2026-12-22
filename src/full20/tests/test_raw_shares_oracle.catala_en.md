> Using Raw_shares

```catala

#[test]
declaration scope Oracle_RawShares_1:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_1:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2026-06-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_2:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_2:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_3:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_3:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2026-06-05|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_4:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_4:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_5:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_5:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_6:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_6:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_7:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_7:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-05|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_8:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_8:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_9:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_9:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-05|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_10:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_10:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_11:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_11:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-06|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_12:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_12:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-06|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_13:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_13:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2026-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawShares_14:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_14:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2026-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawShares_15:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_15:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-04|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-05|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = true
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_16:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_16:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-05|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawShares_17:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_17:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals true
  definition result.death_date equals |2031-06-04|
  definition result.loss_kind equals 1
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawShares_18:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_18:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 2
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_19:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_19:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 3
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_20:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_20:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 4
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_21:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_21:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 5
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 0
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = true
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_22:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_22:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_23:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_23:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals true
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_24:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_24:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 1
  definition result.transaction_date equals |2031-06-06|
  definition result.substantial_risk equals true
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_25:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_25:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals false
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_26:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_26:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2031-06-04|
  definition result.substantial_risk equals true
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = true
  assertion result.maintained = false
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawShares_27:
  output result scope Raw_shares.RawShares

scope Oracle_RawShares_27:
  definition result.deceased_on equals |2026-06-05|
  definition result.reference_date equals |2031-06-06|
  definition result.owner_died equals false
  definition result.death_date equals |2026-06-04|
  definition result.loss_kind equals 0
  definition result.loss_date equals |2031-06-04|
  definition result.transaction_kind equals 2
  definition result.transaction_date equals |2031-06-06|
  definition result.substantial_risk equals true
  assertion result.deadline = |2031-06-05|
  assertion result.exception_applies = false
  assertion result.pending = false
  assertion result.breach = false
  assertion result.maintained = true
  assertion result.needs_review = false
```
