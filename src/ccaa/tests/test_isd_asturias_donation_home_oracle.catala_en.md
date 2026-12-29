> Using Isd_asturias_donation_home
> Using Fiscal_types

# W8-AS-09 · ISD 2026 · Principado de Asturias · Donaciones · primera vivienda protegida

Oracle independiente. BOE-A-2015-945, 20. ADR 083 §§1, 2 y 4.

La renta admite exactamente 4,5 IPREM. El 95 % se calcula sobre el saldo de 60.000 € o 120.000 € desde el 65 % de discapacidad, con seis meses desde la primera entrega y sin entregas posteriores a la compra.

## Artículo 20 · primera vivienda protegida y acogimiento

```catala
#[test]
declaration scope Test_W8AS09_Zero_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Zero_Oracle:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_Cent_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Cent_Oracle:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS09_NegativeAsset_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_NegativeAsset_Oracle:
  # ADR 083 §2. El llamador rechaza el activo negativo antes de sumar el lote.
  # La reducción sobre la única partida válida redondea a un céntimo.
  definition result.donation_amount equals Money.sum of (list of x among [-$0.01; $0.01] such that x >= $0.00)
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS09_Amount59999_99_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Amount59999_99_Oracle:
  definition result.donation_amount equals $59,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $56,999.99
```

```catala
#[test]
declaration scope Test_W8AS09_Amount60000_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Amount60000_Oracle:
  definition result.donation_amount equals $60,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $57,000.00
```

```catala
#[test]
declaration scope Test_W8AS09_Amount60000_01_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Amount60000_01_Oracle:
  definition result.donation_amount equals $60,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $57,000.00
```

```catala
#[test]
declaration scope Test_W8AS09_Amount119999_99_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Amount119999_99_Oracle:
  definition result.donation_amount equals $119,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $113,999.99
```

```catala
#[test]
declaration scope Test_W8AS09_Amount120000_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Amount120000_Oracle:
  definition result.donation_amount equals $120,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $114,000.00
```

```catala
#[test]
declaration scope Test_W8AS09_Amount120000_01_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Amount120000_01_Oracle:
  definition result.donation_amount equals $120,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $114,000.00
```

```catala
#[test]
declaration scope Test_W8AS09_Age0_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Age0_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_Age34_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Age34_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_Age35_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Age35_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_Age36_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Age36_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_Disability64_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Disability64_Oracle:
  # Discapacidad acreditada del 64 % en la banda indicada.
  definition result.donation_amount equals $100,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_Disability65_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Disability65_Oracle:
  # Discapacidad acreditada del 65 % en la banda indicada.
  definition result.donation_amount equals $100,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $95,000.00
```

```catala
#[test]
declaration scope Test_W8AS09_Disability66_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Disability66_Oracle:
  # Discapacidad acreditada del 66 % en la banda indicada.
  definition result.donation_amount equals $100,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $95,000.00
```

```catala
#[test]
declaration scope Test_W8AS09_BothQualify_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_BothQualify_Oracle:
  definition result.donation_amount equals $100,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $95,000.00
```

```catala
#[test]
declaration scope Test_W8AS09_ModerateYoung_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_ModerateYoung_Oracle:
  definition result.donation_amount equals $100,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $57,000.00
```

```catala
#[test]
declaration scope Test_W8AS09_IncomeZero_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_IncomeZero_Oracle:
  # 4,5 × 8.400 = 37.800.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_IncomeBelow_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_IncomeBelow_Oracle:
  # 4,5 × 8.400 = 37.800.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,799.99
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_IncomeAt_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_IncomeAt_Oracle:
  # 4,5 × 8.400 = 37.800.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_IncomeAbove_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_IncomeAbove_Oracle:
  # 4,5 × 8.400 = 37.800.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.01
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_IncomeDisability_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_IncomeDisability_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $37,800.01
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_SixMonthsBefore_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_SixMonthsBefore_Oracle:
  # El plazo desde el 31 de marzo vence el último día de septiembre.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-29|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_SixMonthsAt_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_SixMonthsAt_Oracle:
  # El plazo desde el 31 de marzo vence el último día de septiembre.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_SixMonthsAfter_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_SixMonthsAfter_Oracle:
  # El plazo desde el 31 de marzo vence el último día de septiembre.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-10-01|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_PurchaseBefore_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_PurchaseBefore_Oracle:
  # La primera entrega consumió 55.000 de base. La compra se firma el 30 de septiembre.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $55,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-09-29|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $4,750.00
```

```catala
#[test]
declaration scope Test_W8AS09_PurchaseAt_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_PurchaseAt_Oracle:
  # La primera entrega consumió 55.000 de base. La compra se firma el 30 de septiembre.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $55,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-09-30|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $4,750.00
```

```catala
#[test]
declaration scope Test_W8AS09_PurchaseAfter_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_PurchaseAfter_Oracle:
  # La primera entrega consumió 55.000 de base. La compra se firma el 30 de septiembre.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $55,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-10-01|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_FirstControls_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_FirstControls_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $55,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-08-31|
  definition result.home_acquisition_date equals |2026-10-01|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_NoBalance_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_NoBalance_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $60,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-06-30|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_DisabilityBalance_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_DisabilityBalance_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $115,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-06-30|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $4,750.00
```

```catala
#[test]
declaration scope Test_W8AS09_FosterParent_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_FosterParent_Oracle:
  # Acogimiento permanente acreditado conforme al art. 24.1.b y c.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_MissingFromAscendantOrFosterParent_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_MissingFromAscendantOrFosterParent_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals false
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_MissingFirstProtectedHomeInAsturias_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_MissingFirstProtectedHomeInAsturias_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals false
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_MissingDeedConfirmsFullDestination_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_MissingDeedConfirmsFullDestination_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals false
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_RetentionBefore_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_RetentionBefore_Oracle:
  # Cinco años desde la donación del 31 de marzo de 2026.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals |2031-03-30| >= |2031-03-31|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS09_RetentionAt_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_RetentionAt_Oracle:
  # Cinco años desde la donación del 31 de marzo de 2026.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals |2031-03-31| >= |2031-03-31|
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_RetentionAfter_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_RetentionAfter_Oracle:
  # Cinco años desde la donación del 31 de marzo de 2026.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals |2031-04-01| >= |2031-03-31|
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS09_Death_Oracle:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope Test_W8AS09_Death_Oracle:
  # El donatario fallece antes del quinto aniversario de la entrega.
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-09-30|
  definition result.home_retention_met equals |2030-03-31| < |2031-03-31|
  assertion result.first_home_donation_reduction = $9,500.00
```
