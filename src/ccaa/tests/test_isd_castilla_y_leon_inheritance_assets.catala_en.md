> Using Isd_castilla_y_leon_inheritance_assets

# W8-CL-02 · Pruebas del Coder · ISD 2026 · Castilla y León · Sucesiones · cultura, indemnizaciones y víctimas

```catala
#[test]
declaration scope Test_W8CL02_Coder_Exhibition0:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets

scope Test_W8CL02_Coder_Exhibition0:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-12-31|
  definition result.exhibition_end equals |2026-12-31|
  assertion result.cultural_reduction = $0.00

#[test]
declaration scope Test_W8CL02_Coder_Exhibition1:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets

scope Test_W8CL02_Coder_Exhibition1:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-12-31|
  definition result.exhibition_end equals |2036-12-30|
  assertion result.cultural_reduction = $0.00

#[test]
declaration scope Test_W8CL02_Coder_Exhibition2:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets

scope Test_W8CL02_Coder_Exhibition2:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-12-31|
  definition result.exhibition_end equals |2036-12-31|
  assertion result.cultural_reduction = $0.00

#[test]
declaration scope Test_W8CL02_Coder_Exhibition3:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets

scope Test_W8CL02_Coder_Exhibition3:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-12-31|
  definition result.exhibition_end equals |2037-01-01|
  assertion result.cultural_reduction = $99.00

#[test]
declaration scope Test_W8CL02_Coder_Paid:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets

scope Test_W8CL02_Coder_Paid:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals false
  definition result.transfer_date equals |2026-12-31|
  definition result.exhibition_end equals |2037-01-01|
  assertion result.cultural_reduction = $0.00

#[test]
declaration scope Test_W8CL02_Coder_BothVictims:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_BothVictims:
  definition result.taxable_base equals $100.00
  definition result.toxic_syndrome_compensation equals $10.00
  definition result.terrorism_benefits equals $20.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals true
  assertion result.compensation_reduction = $29.70
  assertion result.victim_reduction = $99.00

#[test]
declaration scope Test_W8CL02_Coder_HeirOnly:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_HeirOnly:
  definition result.taxable_base equals $100.00
  definition result.toxic_syndrome_compensation equals $10.00
  definition result.terrorism_benefits equals $20.00
  definition result.compensation_taxable_in_irpf equals true
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals true
  assertion result.compensation_reduction = $19.80
  assertion result.victim_reduction = $99.00

#[test]
declaration scope Test_W8CL02_Coder_NoVictim:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_NoVictim:
  definition result.taxable_base equals $100.00
  definition result.toxic_syndrome_compensation equals $10.00
  definition result.terrorism_benefits equals $20.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals true
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $9.90
  assertion result.victim_reduction = $0.00

#[test]
declaration scope Test_W8CL02_Coder_TaxableBenefits:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_TaxableBenefits:
  definition result.taxable_base equals $100.00
  definition result.toxic_syndrome_compensation equals $10.00
  definition result.terrorism_benefits equals $20.00
  definition result.compensation_taxable_in_irpf equals true
  definition result.benefits_taxable_in_irpf equals true
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $0.00
  assertion result.victim_reduction = $99.00

#[test]
declaration scope Test_W8CL02_Coder_RoundOnce:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_RoundOnce:
  definition result.taxable_base equals $100.00
  definition result.toxic_syndrome_compensation equals $0.02
  definition result.terrorism_benefits equals $0.03
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $0.05
  assertion result.victim_reduction = $99.00

#[test]
declaration scope Test_W8CL02_Coder_TwoThreeCentPayments:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_TwoThreeCentPayments:
  definition result.taxable_base equals $100.00
  definition result.toxic_syndrome_compensation equals $0.03
  definition result.terrorism_benefits equals $0.03
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $0.06
  assertion result.victim_reduction = $99.00

#[test]
declaration scope Test_W8CL02_Coder_CombinedBeforeRate:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_CombinedBeforeRate:
  definition result.taxable_base equals $100.00
  definition result.toxic_syndrome_compensation equals $0.30
  definition result.terrorism_benefits equals $0.30
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $0.59
  assertion result.victim_reduction = $99.00

#[test]
declaration scope Test_W8CL02_Coder_Net0:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_Net0:
  definition result.taxable_base equals -$0.01
  definition result.toxic_syndrome_compensation equals $10.00
  definition result.terrorism_benefits equals $20.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $29.70
  assertion result.victim_reduction = $0.00

#[test]
declaration scope Test_W8CL02_Coder_Net1:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_Net1:
  definition result.taxable_base equals $0.00
  definition result.toxic_syndrome_compensation equals $10.00
  definition result.terrorism_benefits equals $20.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $29.70
  assertion result.victim_reduction = $0.00

#[test]
declaration scope Test_W8CL02_Coder_Net2:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims

scope Test_W8CL02_Coder_Net2:
  definition result.taxable_base equals $0.01
  definition result.toxic_syndrome_compensation equals $10.00
  definition result.terrorism_benefits equals $20.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $29.70
  assertion result.victim_reduction = $0.01
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8CL02_Coder_NegativeAsset:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets

scope Reject_W8CL02_Coder_NegativeAsset:
  definition result.inventory_value equals -$0.01
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-12-31|
  definition result.exhibition_end equals |2037-01-01|
```
