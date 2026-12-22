> Using Raw_shares

```catala
#[test]
declaration scope Check_RawShares_0:
  output result scope Raw_shares.RawShares
scope Check_RawShares_0:
  definition result.deceased_on equals |2021-05-05|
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
declaration scope Check_RawShares_1:
  output result scope Raw_shares.RawShares
scope Check_RawShares_1:
  definition result.deceased_on equals |2021-05-05|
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
declaration scope Check_RawShares_2:
  output result scope Raw_shares.RawShares
scope Check_RawShares_2:
  definition result.deceased_on equals |2021-05-05|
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
declaration scope Check_RawShares_3:
  output result scope Raw_shares.RawShares
scope Check_RawShares_3:
  definition result.deceased_on equals |2021-05-05|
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
declaration scope Check_RawShares_4:
  output result scope Raw_shares.RawShares
scope Check_RawShares_4:
  definition result.deceased_on equals |2021-05-05|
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
declaration scope Check_RawShares_5:
  output result scope Raw_shares.RawShares
scope Check_RawShares_5:
  definition result.deceased_on equals |2021-05-05|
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
declaration scope Check_RawShares_6:
  output result scope Raw_shares.RawShares
scope Check_RawShares_6:
  definition result.deceased_on equals |2021-05-05|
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
declaration scope Check_RawShares_7:
  output result scope Raw_shares.RawShares
scope Check_RawShares_7:
  definition result.deceased_on equals |2021-05-05|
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
declaration scope Check_RawShares_8:
  output result scope Raw_shares.RawShares
scope Check_RawShares_8:
  definition result.deceased_on equals |2021-05-05|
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
