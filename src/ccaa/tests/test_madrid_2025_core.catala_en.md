> Using Madrid_scale_2025
> Using Madrid_minimum_2025

# IR25-MA-01 — Madrid 2025

## Casos Renta WEB Open 2025

```catala
#[test]
declaration scope Test_MA25_RWO_30000:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_RWO_30000:
  definition result.general_taxable_base equals $26,050.00
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $2,135.02

#[test]
declaration scope Test_MA25_RWO_65000:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_RWO_65000:
  definition result.general_taxable_base equals $58,775.00
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $7,442.97

#[test]
declaration scope Test_MA25_RWO_16000:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_RWO_16000:
  definition result.general_taxable_base equals $5,847.00
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MA25_RWO_160001:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_RWO_160001:
  definition result.general_taxable_base equals $5,847.03
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MA25_RWO_30000_No_Social_Security:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_RWO_30000_No_Social_Security:
  definition result.general_taxable_base equals $28,000.00
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $2,384.62
```

## Mínimo del contribuyente

```catala
#[test]
declaration scope Test_MA25_Minimum_Age_64:
  output result scope Madrid_minimum_2025.MadridTaxpayerMinimum2025
scope Test_MA25_Minimum_Age_64:
  definition result.taxpayer_age equals 64
  assertion result.regional_taxpayer_personal_allowance = $5,956.65

#[test]
declaration scope Test_MA25_Minimum_Age_65:
  output result scope Madrid_minimum_2025.MadridTaxpayerMinimum2025
scope Test_MA25_Minimum_Age_65:
  definition result.taxpayer_age equals 65
  assertion result.regional_taxpayer_personal_allowance = $7,190.91

#[test]
declaration scope Test_MA25_Minimum_Age_75:
  output result scope Madrid_minimum_2025.MadridTaxpayerMinimum2025
scope Test_MA25_Minimum_Age_75:
  definition result.taxpayer_age equals 75
  assertion result.regional_taxpayer_personal_allowance = $8,693.49
```

## Fronteras de los umbrales de la escala autonómica

```catala

#[test]
declaration scope Test_MA25_Bracket_1_En:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_1_En:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MA25_Bracket_1_Sobre:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_1_Sobre:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MA25_Bracket_2_Bajo:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_2_Bajo:
  definition result.general_taxable_base equals $13,362.21
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79

#[test]
declaration scope Test_MA25_Bracket_2_En:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_2_En:
  definition result.general_taxable_base equals $13,362.22
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79

#[test]
declaration scope Test_MA25_Bracket_2_Sobre:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_2_Sobre:
  definition result.general_taxable_base equals $13,362.23
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79

#[test]
declaration scope Test_MA25_Bracket_3_Bajo:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_3_Bajo:
  definition result.general_taxable_base equals $19,004.62
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53

#[test]
declaration scope Test_MA25_Bracket_3_En:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_3_En:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53

#[test]
declaration scope Test_MA25_Bracket_3_Sobre:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_3_Sobre:
  definition result.general_taxable_base equals $19,004.64
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53

#[test]
declaration scope Test_MA25_Bracket_4_Bajo:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_4_Bajo:
  definition result.general_taxable_base equals $35,425.67
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42

#[test]
declaration scope Test_MA25_Bracket_4_En:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_4_En:
  definition result.general_taxable_base equals $35,425.68
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42

#[test]
declaration scope Test_MA25_Bracket_4_Sobre:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_4_Sobre:
  definition result.general_taxable_base equals $35,425.69
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42

#[test]
declaration scope Test_MA25_Bracket_5_Bajo:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_5_Bajo:
  definition result.general_taxable_base equals $57,320.39
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10

#[test]
declaration scope Test_MA25_Bracket_5_En:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_5_En:
  definition result.general_taxable_base equals $57,320.40
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10

#[test]
declaration scope Test_MA25_Bracket_5_Sobre:
  output result scope Madrid_scale_2025.MadridGeneralScale2025
scope Test_MA25_Bracket_5_Sobre:
  definition result.general_taxable_base equals $57,320.41
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10

```
