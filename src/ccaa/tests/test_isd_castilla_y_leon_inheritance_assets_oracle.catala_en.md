> Using Isd_castilla_y_leon_inheritance_assets

# W8-CL-02 · ISD 2026 · Castilla y León · Sucesiones · cultura, indemnizaciones y víctimas

El plazo de cesión debe superar el décimo aniversario. Se separan las prestaciones no sujetas a IRPF del 99 % de la adquisición, que se aplica una sola vez aunque concurran dos víctimas.

## Artículo 14 · Cesión gratuita

```catala
#[test]
declaration scope Test_W8CL02_Before_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets
scope Test_W8CL02_Before_Oracle:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-06-30|
  definition result.exhibition_end equals |2036-06-29|
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_Anniversary_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets
scope Test_W8CL02_Anniversary_Oracle:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-06-30|
  definition result.exhibition_end equals |2036-06-30|
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_After_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets
scope Test_W8CL02_After_Oracle:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-06-30|
  definition result.exhibition_end equals |2036-07-01|
  assertion result.cultural_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL02_Paid_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets
scope Test_W8CL02_Paid_Oracle:
  definition result.inventory_value equals $100.00
  definition result.free_public_exhibition equals false
  definition result.transfer_date equals |2026-06-30|
  definition result.exhibition_end equals |2036-07-01|
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_Zero_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets
scope Test_W8CL02_Zero_Oracle:
  definition result.inventory_value equals $0.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-06-30|
  definition result.exhibition_end equals |2036-07-01|
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_Cent_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets
scope Test_W8CL02_Cent_Oracle:
  definition result.inventory_value equals $0.01
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-06-30|
  definition result.exhibition_end equals |2036-07-01|
  assertion result.cultural_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8CL02_OneEuro_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonCulturalAssets
scope Test_W8CL02_OneEuro_Oracle:
  definition result.inventory_value equals $1.00
  definition result.free_public_exhibition equals true
  definition result.transfer_date equals |2026-06-30|
  definition result.exhibition_end equals |2036-07-01|
  assertion result.cultural_reduction = $0.99
  assertion result.cultural_reduction - $1.00 = -$0.01
```

## Artículo 15 · Indemnizaciones y condición de víctima

```catala
#[test]
declaration scope Test_W8CL02_BothExempt_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_BothExempt_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.toxic_syndrome_compensation equals $100.00
  definition result.terrorism_benefits equals $200.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $297.00
  assertion result.victim_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_ToxicOnly_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_ToxicOnly_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.toxic_syndrome_compensation equals $100.00
  definition result.terrorism_benefits equals $200.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals true
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $99.00
  assertion result.victim_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_TerrorismOnly_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_TerrorismOnly_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.toxic_syndrome_compensation equals $100.00
  definition result.terrorism_benefits equals $200.00
  definition result.compensation_taxable_in_irpf equals true
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $198.00
  assertion result.victim_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_BothTaxed_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_BothTaxed_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.toxic_syndrome_compensation equals $100.00
  definition result.terrorism_benefits equals $200.00
  definition result.compensation_taxable_in_irpf equals true
  definition result.benefits_taxable_in_irpf equals true
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $0.00
  assertion result.victim_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_Deceased_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_Deceased_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.toxic_syndrome_compensation equals $100.00
  definition result.terrorism_benefits equals $200.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $297.00
  assertion result.victim_reduction = $990.00
```

```catala
#[test]
declaration scope Test_W8CL02_Heir_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_Heir_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.toxic_syndrome_compensation equals $100.00
  definition result.terrorism_benefits equals $200.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals true
  assertion result.compensation_reduction = $297.00
  assertion result.victim_reduction = $990.00
```

```catala
#[test]
declaration scope Test_W8CL02_BothVictims_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_BothVictims_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.toxic_syndrome_compensation equals $100.00
  definition result.terrorism_benefits equals $200.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals true
  definition result.heir_terrorism_victim equals true
  assertion result.compensation_reduction = $297.00
  assertion result.victim_reduction = $990.00
```

```catala
#[test]
declaration scope Test_W8CL02_NegativeNetWithoutVictim_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_NegativeNetWithoutVictim_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.toxic_syndrome_compensation equals $0.00
  definition result.terrorism_benefits equals $0.00
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $0.00
  assertion result.victim_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL02_SingleRounding_Oracle:
  output result scope Isd_castilla_y_leon_inheritance_assets.IsdCastillaYLeonVictims
scope Test_W8CL02_SingleRounding_Oracle:
  definition result.taxable_base equals $1.00
  definition result.toxic_syndrome_compensation equals $0.50
  definition result.terrorism_benefits equals $0.50
  definition result.compensation_taxable_in_irpf equals false
  definition result.benefits_taxable_in_irpf equals false
  definition result.deceased_terrorism_or_gender_victim equals false
  definition result.heir_terrorism_victim equals false
  assertion result.compensation_reduction = $0.99
  assertion result.victim_reduction = $0.00
```
