> Using Isd_illes_balears_donation_farm

# W8-IB-22 · ISD 2026 · Illes Balears · Donaciones · explotación agraria

Art. 47 bis. El 50 % basta para los miembros profesionales y resulta insuficiente para las rentas agrarias. Se valora por separado la vivienda accesoria de 20.000 € y se incluye hasta 130 m².

El parentesco hasta tercer grado y los cinco años con excepción de fallecimiento llegan calificados. El mes para declarar la pérdida queda fuera del cálculo. Como control documental, para un incumplimiento el 2 de noviembre de 2026, ese día y el 1 y 2 de diciembre están en plazo. El 3 de diciembre queda fuera.

```catala
#[test]
declaration scope Test_IB22_Negative_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_Negative_Oracle:
  definition result.farm_value equals -$0.01
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_Zero_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_Zero_Oracle:
  definition result.farm_value equals $0.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_Cent_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_Cent_Oracle:
  definition result.farm_value equals $0.01
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.01
  assertion result.farm_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_IB22_IncomeZero_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_IncomeZero_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.0
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_MembersZero_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_MembersZero_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_IncomeBelow_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_IncomeBelow_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.4999
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_MembersBelow_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_MembersBelow_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.4999
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_IncomeAt_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_IncomeAt_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.50
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_MembersAt_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_MembersAt_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.50
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_IB22_IncomeAbove_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_IncomeAbove_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_IB22_MembersAbove_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_MembersAbove_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.5001
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_IB22_AccessoryBelow_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_AccessoryBelow_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20,000.00
  definition result.accessory_area equals 129.99
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $120,000.00
  assertion result.farm_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope Test_IB22_AccessoryAt_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_AccessoryAt_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20,000.00
  definition result.accessory_area equals 130.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $120,000.00
  assertion result.farm_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope Test_IB22_AccessoryAbove_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_AccessoryAbove_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20,000.00
  definition result.accessory_area equals 130.01
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_IB22_AccessoryZeroArea_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_AccessoryZeroArea_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $20,000.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $120,000.00
  assertion result.farm_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope Test_IB22_EligiblePartner_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_EligiblePartner_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals false
  definition result.eligible_agricultural_partner equals true
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $100,000.00
  assertion result.farm_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_IB22_Ascendant_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_Ascendant_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals false
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_OutsideIslands_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_OutsideIslands_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals false
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_Unaffected_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_Unaffected_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals false
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals true
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB22_EarlyCessation_Oracle:
  output result scope Isd_illes_balears_donation_farm.BalearicIslandsIsdDonationFarm

scope Test_IB22_EarlyCessation_Oracle:
  definition result.farm_value equals $100,000.00
  definition result.qualified_relationship equals true
  definition result.balearic_farm equals true
  definition result.affected_assets equals true
  definition result.farm_income_share equals 0.5001
  definition result.retained_or_death equals false
  definition result.accessory_home_value equals $0.00
  definition result.accessory_area equals 0.0
  definition result.professional_farmer equals true
  definition result.eligible_agricultural_partner equals false
  definition result.professional_member_share equals 0.0
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```
