> Using Galicia_scale_2025
> Using Galicia_minimum_2025

# IR25-GA-01 — Galicia 2025

## Casos Renta WEB Open 2025

```catala
#[test]
declaration scope Test_GA25_RWO_30000:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_RWO_30000:
  definition result.general_taxable_base equals $26,050.00
  definition result.minimum_in_general_base equals $5,789.00
  assertion result.regional_general_gross_tax = $2,331.60

#[test]
declaration scope Test_GA25_RWO_16000:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_RWO_16000:
  definition result.general_taxable_base equals $5,847.00
  definition result.minimum_in_general_base equals $5,789.00
  assertion result.regional_general_gross_tax = $5.22
```

## Mínimo del contribuyente

```catala
#[test]
declaration scope Test_GA25_Minimum_Age_64:
  output result scope Galicia_minimum_2025.GaliciaTaxpayerMinimum2025
scope Test_GA25_Minimum_Age_64:
  definition result.taxpayer_age equals 64
  assertion result.regional_taxpayer_personal_allowance = $5,789.00

#[test]
declaration scope Test_GA25_Minimum_Age_65:
  output result scope Galicia_minimum_2025.GaliciaTaxpayerMinimum2025
scope Test_GA25_Minimum_Age_65:
  definition result.taxpayer_age equals 65
  assertion result.regional_taxpayer_personal_allowance = $6,988.00

#[test]
declaration scope Test_GA25_Minimum_Age_75:
  output result scope Galicia_minimum_2025.GaliciaTaxpayerMinimum2025
scope Test_GA25_Minimum_Age_75:
  definition result.taxpayer_age equals 75
  assertion result.regional_taxpayer_personal_allowance = $8,448.00
```

## Fronteras de los umbrales de la escala autonómica

```catala

#[test]
declaration scope Test_GA25_Bracket_1_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_1_En:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GA25_Bracket_1_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_1_Sobre:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GA25_Bracket_2_Bajo:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_2_Bajo:
  definition result.general_taxable_base equals $12,985.34
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GA25_Bracket_2_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_2_En:
  definition result.general_taxable_base equals $12,985.35
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GA25_Bracket_2_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_2_Sobre:
  definition result.general_taxable_base equals $12,985.36
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GA25_Bracket_3_Bajo:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_3_Bajo:
  definition result.general_taxable_base equals $21,068.59
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GA25_Bracket_3_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_3_En:
  definition result.general_taxable_base equals $21,068.60
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GA25_Bracket_3_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_3_Sobre:
  definition result.general_taxable_base equals $21,068.61
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GA25_Bracket_4_Bajo:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_4_Bajo:
  definition result.general_taxable_base equals $35,199.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GA25_Bracket_4_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_4_En:
  definition result.general_taxable_base equals $35,200.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GA25_Bracket_4_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_4_Sobre:
  definition result.general_taxable_base equals $35,200.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GA25_Bracket_5_Bajo:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_5_Bajo:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_GA25_Bracket_5_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_5_En:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_GA25_Bracket_5_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_GA25_Bracket_5_Sobre:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16

```
