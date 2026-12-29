> Using Isd_illes_balears_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-IB-26 · ISD 2026 · Illes Balears · Donaciones · pensión vitalicia

Arts. 53 y 53 bis. De los 1.000 € de íntegra corresponden 500 € al exceso. Sobre ellos se calculan 350 € en III y 365 € en IV. El saldo disponible se obtiene de la cuota corregida tras la bonificación estatal.

El cedente debe superar 65 años o alcanzar el 65 % de discapacidad. El indicador de permanencia cubre diez años o el fallecimiento anticipado del cesionario.

```catala
#[test]
declaration scope Test_IB26_GrossNegative_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_GrossNegative_Oracle:
  definition result.gross_tax equals -$0.01
  definition result.tax_liability equals -$0.01
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 1.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB26_GrossZero_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_GrossZero_Oracle:
  definition result.gross_tax equals $0.00
  definition result.tax_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 1.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB26_GrossCent_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_GrossCent_Oracle:
  definition result.gross_tax equals $0.01
  definition result.tax_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 1.0
  assertion result.regional_bonus_amount = $0.01
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB26_NoProperty_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_NoProperty_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals false
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $0.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_PropertyBelow_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_PropertyBelow_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $299,999.99
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $350.00
  assertion result.tax_after_bonuses = $1,150.00
```

```catala
#[test]
declaration scope Test_IB26_PropertyAt_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_PropertyAt_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $350.00
  assertion result.tax_after_bonuses = $1,150.00
```

```catala
#[test]
declaration scope Test_IB26_PropertyAbove_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_PropertyAbove_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.01
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_Age0_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_Age0_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 0
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_Age64_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_Age64_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 64
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_Age65_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_Age65_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_Age66_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_Age66_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $350.00
  assertion result.tax_after_bonuses = $1,150.00
```

```catala
#[test]
declaration scope Test_IB26_DisabilityZero_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_DisabilityZero_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_DisabilityBelow_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_DisabilityBelow_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.6499
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_DisabilityAt_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_DisabilityAt_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.65
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $350.00
  assertion result.tax_after_bonuses = $1,150.00
```

```catala
#[test]
declaration scope Test_IB26_DisabilityAbove_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_DisabilityAbove_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 65
  definition result.disability_rate equals 0.6501
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $350.00
  assertion result.tax_after_bonuses = $1,150.00
```

```catala
#[test]
declaration scope Test_IB26_GroupI_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_GroupI_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_GroupII_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_GroupII_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_GroupIV_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_GroupIV_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $2,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $365.00
  assertion result.tax_after_bonuses = $1,535.00
```

```catala
#[test]
declaration scope Test_IB26_NoExcess_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_NoExcess_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals false
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_SecondTransfer_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_SecondTransfer_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals false
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_TenYearBreach_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_TenYearBreach_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals false
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $1,500.00
```

```catala
#[test]
declaration scope Test_IB26_ResidualLimit_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_ResidualLimit_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $1,400.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.5
  assertion result.regional_bonus_amount = $200.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB26_FullExcess_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_FullExcess_Oracle:
  definition result.gross_tax equals $1,000.00
  definition result.tax_liability equals $1,600.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 1.0
  assertion result.regional_bonus_amount = $700.00
  assertion result.tax_after_bonuses = $800.00
```

```catala
#[test]
declaration scope Test_IB26_NoIntermediateRounding_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_NoIntermediateRounding_Oracle:
  definition result.gross_tax equals $0.06
  definition result.tax_liability equals $0.12
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.58
  assertion result.regional_bonus_amount = $0.03
  assertion result.tax_after_bonuses = $0.09
```

```catala
#[test]
declaration scope Test_IB26_RoundOnce_Oracle:
  output result scope Isd_illes_balears_donation_bonus.BalearicIslandsIsdDonationBonus

scope Test_IB26_RoundOnce_Oracle:
  definition result.gross_tax equals $0.04
  definition result.tax_liability equals $0.08
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.qualifying_excess equals true
  definition result.transferor_age equals 66
  definition result.disability_rate equals 0.0
  definition result.first_transfer equals true
  definition result.property_value equals $300,000.00
  definition result.retained_or_death equals true
  definition result.excess_share_of_gross_tax equals 0.4
  assertion result.regional_bonus_amount = $0.01
  assertion result.tax_after_bonuses = $0.07
```
