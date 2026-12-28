> Using Itpajd_onerous_transfer

# W7-ITP-01 · Compraventa onerosa

Oracle ciego. ADR 079 y ADR 003 §3.d. Contrato congelado
`72a027a634801fe59be35e84d750c63147e3cb9b91957d91c164c049a2481878`.

- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:76-86`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:142-168`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:210-222`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:268-280`
- `sources/aux/2026/BOE-A-2009-20375.md:1298-1312`

## Selección de valor y cargas

Las valoraciones del contrato son no negativas. En el caso de la carga de un céntimo, base menos valor da −0,01 €. Una carga superior al valor queda fuera del dominio.

```catala
#[test]
declaration scope Test_W7ITP01_Zero_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_Zero_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $0.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $0.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $0.00
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_Cent_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_Cent_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $0.01
  definition result.declared_value equals Absent
  definition result.agreed_price equals $0.01
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $0.01
  assertion result.taxable_base = $0.01
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_ChargeCent_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_ChargeCent_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $0.01
  definition result.declared_value equals Absent
  definition result.agreed_price equals $0.01
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.01
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $0.01
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $0.00
  assertion result.taxable_base - result.asset_value = -$0.01
```

```catala
#[test]
declaration scope Test_W7ITP01_ReferenceBelow_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_ReferenceBelow_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Present content $8,999.99
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $9,000.00
  assertion result.taxable_base = $9,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $540.00
```

```catala
#[test]
declaration scope Test_W7ITP01_ReferenceAt_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_ReferenceAt_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Present content $9,000.00
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $9,000.00
  assertion result.taxable_base = $9,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $540.00
```

```catala
#[test]
declaration scope Test_W7ITP01_ReferenceAbove_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_ReferenceAbove_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Present content $9,000.01
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $9,000.01
  assertion result.taxable_base = $9,000.01
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $540.00
```

```catala
#[test]
declaration scope Test_W7ITP01_HigherDeclaration_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_HigherDeclaration_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Present content $11,000.00
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Present content $9,200.00
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $11,000.00
  assertion result.taxable_base = $11,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $660.00
```

```catala
#[test]
declaration scope Test_W7ITP01_MarketWithoutReference_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_MarketWithoutReference_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Present content $9,500.00
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $600.00
```

```catala
#[test]
declaration scope Test_W7ITP01_PriceWithoutReference_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_PriceWithoutReference_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Present content $11,000.00
  definition result.agreed_price equals $12,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $12,000.00
  assertion result.taxable_base = $12,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $720.00
```

```catala
#[test]
declaration scope Test_W7ITP01_DeclarationWithoutReference_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_DeclarationWithoutReference_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Present content $13,000.00
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $13,000.00
  assertion result.taxable_base = $13,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $780.00
```

```catala
#[test]
declaration scope Test_W7ITP01_ChargesOnce_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_ChargesOnce_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $250.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $9,750.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $585.00
```

## Compatibilidad con IVA y exención propia

```catala
#[test]
declaration scope Test_W7ITP01_NotOnerous_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_NotOnerous_Oracle:
  definition result.onerous_inter_vivos_transfer equals false
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = false
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_Professional_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_Professional_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = false
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_VatOnly_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_VatOnly_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals true
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = false
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_VatWaivedExemption_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_VatWaivedExemption_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals true
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Present content $9,500.00
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.08
  assertion result.subject_to_tpo = false
  assertion result.asset_value = $9,500.00
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_VatExemptBuilding_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_VatExemptBuilding_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals true
  definition result.effective_vat_exemption equals true
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $600.00
```

```catala
#[test]
declaration scope Test_W7ITP01_VatExemptMovable_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_VatExemptMovable_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals true
  definition result.effective_vat_exemption equals true
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = false
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_BusinessRealEstate_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_BusinessRealEstate_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals true
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $600.00
```

```catala
#[test]
declaration scope Test_W7ITP01_BusinessMovable_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_BusinessMovable_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals true
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = false
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_TpoExempt_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_TpoExempt_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals true
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $500.00
  definition result.regional_rate equals Present content 0.078
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $9,500.00
  assertion result.applicable_rate = 0.078
  assertion result.tax_liability = $0.00
```

## Tipos estatales y autonómicos

Con una base de 10.000, una centésima de punto porcentual supone un euro.

```catala
#[test]
declaration scope Test_W7ITP01_Movable_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_Movable_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.04
  assertion result.tax_liability = $400.00
```

```catala
#[test]
declaration scope Test_W7ITP01_ExplicitZero_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_ExplicitZero_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.0
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP01_RegionalBuildingBelow_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_RegionalBuildingBelow_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.0599
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0599
  assertion result.tax_liability = $599.00
```

```catala
#[test]
declaration scope Test_W7ITP01_RegionalBuildingAt_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_RegionalBuildingAt_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.06
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $600.00
```

```catala
#[test]
declaration scope Test_W7ITP01_RegionalBuildingAbove_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_RegionalBuildingAbove_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.0601
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0601
  assertion result.tax_liability = $601.00
```

```catala
#[test]
declaration scope Test_W7ITP01_RegionalMovableBelow_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_RegionalMovableBelow_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.0399
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0399
  assertion result.tax_liability = $399.00
```

```catala
#[test]
declaration scope Test_W7ITP01_RegionalMovableAt_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_RegionalMovableAt_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.04
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.04
  assertion result.tax_liability = $400.00
```

```catala
#[test]
declaration scope Test_W7ITP01_RegionalMovableAbove_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_RegionalMovableAbove_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $10,000.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $9,000.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.0401
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $10,000.00
  assertion result.taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0401
  assertion result.tax_liability = $401.00
```

```catala
#[test]
declaration scope Test_W7ITP01_HalfCent_Oracle:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_W7ITP01_HalfCent_Oracle:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $1.00
  definition result.declared_value equals Absent
  definition result.agreed_price equals $1.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content 0.075
  assertion result.subject_to_tpo = true
  assertion result.asset_value = $1.00
  assertion result.taxable_base = $1.00
  assertion result.applicable_rate = 0.075
  assertion result.tax_liability = $0.08
```
