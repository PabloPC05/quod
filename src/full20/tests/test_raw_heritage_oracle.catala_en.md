> Using Raw_heritage

```catala

#[test]
declaration scope Oracle_RawHeritage_1:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_1:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_2:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_2:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_3:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_3:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_4:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_4:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_5:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_5:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_6:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_6:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_7:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_7:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_8:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_8:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_9:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_9:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_10:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_10:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_11:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_11:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_12:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_12:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_13:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_13:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_14:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_14:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_15:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_15:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_16:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_16:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_17:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_17:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_18:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_18:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_19:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_19:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_20:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_20:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_21:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_21:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_22:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_22:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_23:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_23:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_24:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_24:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_25:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_25:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_26:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_26:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_27:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_27:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_28:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_28:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_29:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_29:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_30:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_30:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_31:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_31:
  definition result.deceased_on equals |2026-06-05|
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
declaration scope Oracle_RawHeritage_32:
  output result scope Raw_heritage.RawHeritage

scope Oracle_RawHeritage_32:
  definition result.deceased_on equals |2026-06-05|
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
