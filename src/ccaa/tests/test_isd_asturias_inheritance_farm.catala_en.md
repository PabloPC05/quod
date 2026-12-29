> Using Isd_asturias_inheritance_farm

# W8-AS-04 · Pruebas del Coder

## IsdAsturiasInheritanceFarm

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As04RejectNegativeFarm`.

```catala
declaration scope As04RejectNegativeFarm:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04RejectNegativeFarm:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals -$0.01
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
```

```catala
#[test]
declaration scope As04Zero:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04Zero:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $0.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04Cent:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04Cent:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $0.01
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.01
```

```catala
#[test]
declaration scope As04LeapAnniversary0227:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04LeapAnniversary0227:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-02-27|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04LeapAnniversary0228:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04LeapAnniversary0228:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04LeapAnniversary0301:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04LeapAnniversary0301:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As04Degree2:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04Degree2:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 2
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As04Degree3:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04Degree3:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As04Degree4:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04Degree4:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04Direct:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04Direct:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As04Elements:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04Elements:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals false
  definition result.deceased_or_spouse_farmer equals false
  definition result.recipient_or_spouse_professional_holder equals true
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $990.00
```

```catala
#[test]
declaration scope As04NoHolder:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04NoHolder:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals false
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04HolderOnly:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04HolderOnly:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals false
  definition result.recipient_or_spouse_professional_holder equals true
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04WithoutFarmInAsturias:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04WithoutFarmInAsturias:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals false
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04WithoutDomicileKeptFiveYears:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04WithoutDomicileKeptFiveYears:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals false
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04WithoutRetentionWithoutImpairment:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04WithoutRetentionWithoutImpairment:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals false
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope As04WithoutCollateralByBlood:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope As04WithoutCollateralByBlood:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```
