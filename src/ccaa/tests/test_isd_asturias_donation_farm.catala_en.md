> Using Isd_asturias_donation_farm

# W8-AS-07 · Pruebas del Coder

## IsdAsturiasDonationFarm

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As07RejectNegativeFarm`.

```catala
declaration scope As07RejectNegativeFarm:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07RejectNegativeFarm:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals -$0.01
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
```

```catala
#[test]
declaration scope As07Zero:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07Zero:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $0.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07Cent:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07Cent:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $0.01
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.01
```

```catala
#[test]
declaration scope As07LeapAnniversary0227:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07LeapAnniversary0227:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-02-27|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07LeapAnniversary0228:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07LeapAnniversary0228:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07LeapAnniversary0301:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07LeapAnniversary0301:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As07Degree2:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07Degree2:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 2
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As07Degree3:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07Degree3:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As07Degree4:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07Degree4:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07Direct:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07Direct:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As07Elements:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07Elements:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals false
  definition result.donor_farmer equals false
  definition result.recipient_or_spouse_professional_holder equals true
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As07NoHolder:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07NoHolder:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals false
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07HolderOnly:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07HolderOnly:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals false
  definition result.recipient_or_spouse_professional_holder equals true
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07WithoutFarmInAsturias:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07WithoutFarmInAsturias:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals false
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07WithoutDomicileKeptFiveYears:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07WithoutDomicileKeptFiveYears:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals false
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07WithoutRetentionWithoutImpairment:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07WithoutRetentionWithoutImpairment:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals false
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As07WithoutCollateralByBlood:
  output result scope Isd_asturias_donation_farm.IsdAsturiasDonationFarm

scope As07WithoutCollateralByBlood:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.donor_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```
