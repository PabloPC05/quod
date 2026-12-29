> Using Isd_cataluna_inheritance_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-19 — Pruebas del Coder

```catala
#[test]
declaration scope Ct19General0Below:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General0Below:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct19General0At:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct19General0Above:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct19General50000Below:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General50000Below:
  definition result.reduced_taxable_base equals $49,999.99
  definition result.theoretical_taxable_base equals $49,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $3,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $3,500.00

#[test]
declaration scope Ct19General50000At:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General50000At:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $3,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $3,500.00

#[test]
declaration scope Ct19General50000Above:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General50000Above:
  definition result.reduced_taxable_base equals $50,000.01
  definition result.theoretical_taxable_base equals $50,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $3,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $3,500.00

#[test]
declaration scope Ct19General150000Below:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General150000Below:
  definition result.reduced_taxable_base equals $149,999.99
  definition result.theoretical_taxable_base equals $149,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $14,500.00

#[test]
declaration scope Ct19General150000At:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General150000At:
  definition result.reduced_taxable_base equals $150,000.00
  definition result.theoretical_taxable_base equals $150,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $14,500.00

#[test]
declaration scope Ct19General150000Above:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General150000Above:
  definition result.reduced_taxable_base equals $150,000.01
  definition result.theoretical_taxable_base equals $150,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $14,500.00

#[test]
declaration scope Ct19General400000Below:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General400000Below:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.theoretical_taxable_base equals $399,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $57,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $57,000.00

#[test]
declaration scope Ct19General400000At:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General400000At:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $57,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $57,000.00

#[test]
declaration scope Ct19General400000Above:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General400000Above:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.theoretical_taxable_base equals $400,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $57,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $57,000.00

#[test]
declaration scope Ct19General800000Below:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General800000Below:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.theoretical_taxable_base equals $799,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $153,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $153,000.00

#[test]
declaration scope Ct19General800000At:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General800000At:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $153,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $153,000.00

#[test]
declaration scope Ct19General800000Above:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19General800000Above:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.theoretical_taxable_base equals $800,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $153,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $153,000.00

#[test]
declaration scope Ct19Wealth500000Below:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth500000Below:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $499,999.99
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $9,000.00

#[test]
declaration scope Ct19Wealth500000At:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth500000At:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $500,000.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $9,000.00

#[test]
declaration scope Ct19Wealth500000Above:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth500000Above:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $500,000.01
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_liability = $9,900.00

#[test]
declaration scope Ct19Wealth2000000Below:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth2000000Below:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_liability = $9,900.00

#[test]
declaration scope Ct19Wealth2000000At:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth2000000At:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_liability = $9,900.00

#[test]
declaration scope Ct19Wealth2000000Above:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth2000000Above:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.15
  assertion result.tax_liability = $10,350.00

#[test]
declaration scope Ct19Wealth4000000Below:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth4000000Below:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.15
  assertion result.tax_liability = $10,350.00

#[test]
declaration scope Ct19Wealth4000000At:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth4000000At:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.15
  assertion result.tax_liability = $10,350.00

#[test]
declaration scope Ct19Wealth4000000Above:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Wealth4000000Above:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_liability = $10,800.00

#[test]
declaration scope Ct19GroupThree:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19GroupThree:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $14,293.80

#[test]
declaration scope Ct19GroupFour:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19GroupFour:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $18,000.00

#[test]
declaration scope Ct19Accumulation:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Accumulation:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $150,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $7,676.30

#[test]
declaration scope Ct19NoDivisor:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19NoDivisor:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct19Cent:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19Cent:
  definition result.reduced_taxable_base equals $0.08
  definition result.theoretical_taxable_base equals $0.08
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $0.01
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.01

#[test]
declaration scope Ct19MutualSupport:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19MutualSupport:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $600,000.00
  definition result.mutual_support_equivalence equals true
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_liability = $9,900.00
```

```catala
#[test]
declaration scope Ct19HighestRate:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19HighestRate:
  definition result.reduced_taxable_base equals $900,000.00
  definition result.theoretical_taxable_base equals $900,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $185,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $185,000.00
```

```catala
#[test]
declaration scope Ct19FractionalAllocation:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19FractionalAllocation:
  definition result.reduced_taxable_base equals $0.04
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.01
```

## Redondeo único (ADR 003 §3.d)

La cuota tributaria cruza el medio céntimo entre 0,03 € y 0,04 € de base.
Con 0,08 € de base, redondear primero la íntegra duplicaría la cuota tributaria.

```catala
#[test]
declaration scope Ct19BelowHalfCent:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19BelowHalfCent:
  definition result.reduced_taxable_base equals $0.03
  definition result.theoretical_taxable_base equals $0.03
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct19AboveHalfCent:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19AboveHalfCent:
  definition result.reduced_taxable_base equals $0.04
  definition result.theoretical_taxable_base equals $0.04
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.01

#[test]
declaration scope Ct19RoundedGrossUp:
  output result scope Isd_cataluna_inheritance_tariff.CataloniaIsdInheritanceTariff

scope Ct19RoundedGrossUp:
  definition result.reduced_taxable_base equals $0.08
  definition result.theoretical_taxable_base equals $0.08
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.mutual_support_equivalence equals false
  assertion result.gross_tax = $0.01
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.01
```
