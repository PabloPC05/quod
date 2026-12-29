> Using Isd_asturias_donation_home
> Using Fiscal_types

# W8-AS-09 · Pruebas del Coder

## IsdAsturiasHomeGift

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As09RejectNegativeDonation`.

```catala
declaration scope As09RejectNegativeDonation:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09RejectNegativeDonation:
  definition result.donation_amount equals -$0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As09RejectNonpositiveIprem`.

```catala
declaration scope As09RejectNonpositiveIprem:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09RejectNonpositiveIprem:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $0.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
```

```catala
#[test]
declaration scope As09Zero:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Zero:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Cent:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Cent:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope As09Cap60000Below:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Cap60000Below:
  definition result.donation_amount equals $59,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $56,999.99
```

```catala
#[test]
declaration scope As09Consumed60000Below:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Consumed60000Below:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $59,999.99
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope As09Cap60000At:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Cap60000At:
  definition result.donation_amount equals $60,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $57,000.00
```

```catala
#[test]
declaration scope As09Consumed60000At:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Consumed60000At:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $60,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Cap60000Above:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Cap60000Above:
  definition result.donation_amount equals $60,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $57,000.00
```

```catala
#[test]
declaration scope As09Consumed60000Above:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Consumed60000Above:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $60,000.01
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Cap120000Below:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Cap120000Below:
  definition result.donation_amount equals $119,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $113,999.99
```

```catala
#[test]
declaration scope As09Consumed120000Below:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Consumed120000Below:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $119,999.99
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope As09Cap120000At:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Cap120000At:
  definition result.donation_amount equals $120,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $114,000.00
```

```catala
#[test]
declaration scope As09Consumed120000At:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Consumed120000At:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $120,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Cap120000Above:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Cap120000Above:
  definition result.donation_amount equals $120,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $114,000.00
```

```catala
#[test]
declaration scope As09Consumed120000Above:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Consumed120000Above:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $120,000.01
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Successive:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Successive:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $55,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $4,750.00
```

```catala
#[test]
declaration scope As09Age0:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Age0:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09Age34:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Age34:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09Age35:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Age35:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Age36:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Age36:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Moderate:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Moderate:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Severe:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Severe:
  definition result.donation_amount equals $150,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $114,000.00
```

```catala
#[test]
declaration scope As09IncomeBelow:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09IncomeBelow:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,799.99
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09IncomeAt:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09IncomeAt:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09IncomeAbove:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09IncomeAbove:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.01
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09FractionalLimit:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09FractionalLimit:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $37,800.05
  definition result.iprem equals $8,400.01
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09SignedIncome:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09SignedIncome:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals -$0.01
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09Purchase20261129:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Purchase20261129:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2026-11-29|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09Purchase20261130:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Purchase20261130:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2026-11-30|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09Purchase20261201:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Purchase20261201:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2026-12-01|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09Purchase20270227:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Purchase20270227:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-27|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09Purchase20270228:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Purchase20270228:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope As09Purchase20270301:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09Purchase20270301:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-03-01|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09WithoutFromAscendantOrFosterParent:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09WithoutFromAscendantOrFosterParent:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals false
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09WithoutFirstProtectedHomeInAsturias:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09WithoutFirstProtectedHomeInAsturias:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals false
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09WithoutDeedConfirmsFullDestination:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09WithoutDeedConfirmsFullDestination:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals false
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope As09WithoutHomeRetentionMet:
  output result scope Isd_asturias_donation_home.IsdAsturiasHomeGift

scope As09WithoutHomeRetentionMet:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.income equals $0.00
  definition result.iprem equals $8,400.00
  definition result.first_protected_home_in_asturias equals true
  definition result.deed_confirms_full_destination equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.donation_date equals |2026-11-30|
  definition result.home_acquisition_date equals |2027-02-28|
  definition result.home_retention_met equals false
  assertion result.first_home_donation_reduction = $0.00
```
