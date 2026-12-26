> Using Bizkaia_protected_assets_and_rent_deductions
> Using Fiscal_types

# Oracle ciego — W2-BI-22 (Bizkaia, arts. 85 y 86)

Resultados calculados a mano desde `sources/ccaa/2026/bizkaia/NF-13-2013.md:2418-2468` y la interfaz
congelada. Las entradas incluyen cada límite y los importes inmediatamente inferiores y superiores.
El artículo 86 exige base general y, si existe, base del ahorro de hasta 68.000 euros (inclusive).
Las ayudas exentas se restan antes de aplicar el porcentaje.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI22_Protected_Assets_Zero:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction

scope Test_Bizkaia_W2BI22_Protected_Assets_Zero:
  definition result.contributions_to_protected_assets equals $0.00
  assertion result.protected_assets_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Protected_Assets_2999_99:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction

scope Test_Bizkaia_W2BI22_Protected_Assets_2999_99:
  definition result.contributions_to_protected_assets equals $2,999.99
  assertion result.protected_assets_deduction = $900.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Protected_Assets_3000:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction

scope Test_Bizkaia_W2BI22_Protected_Assets_3000:
  definition result.contributions_to_protected_assets equals $3,000.00
  assertion result.protected_assets_deduction = $900.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Protected_Assets_3000_01:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction

scope Test_Bizkaia_W2BI22_Protected_Assets_3000_01:
  definition result.contributions_to_protected_assets equals $3,000.01
  assertion result.protected_assets_deduction = $900.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Protected_Assets_Cap_9999_99:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction

scope Test_Bizkaia_W2BI22_Protected_Assets_Cap_9999_99:
  definition result.contributions_to_protected_assets equals $9,999.99
  assertion result.protected_assets_deduction = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Protected_Assets_Cap_10000:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction

scope Test_Bizkaia_W2BI22_Protected_Assets_Cap_10000:
  definition result.contributions_to_protected_assets equals $10,000.00
  assertion result.protected_assets_deduction = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Protected_Assets_Cap_10000_01:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction

scope Test_Bizkaia_W2BI22_Protected_Assets_Cap_10000_01:
  definition result.contributions_to_protected_assets equals $10,000.01
  assertion result.protected_assets_deduction = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Protected_Assets_Negative_Money:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction

scope Test_Bizkaia_W2BI22_Protected_Assets_Negative_Money:
  definition result.contributions_to_protected_assets equals -$100.00
  assertion result.protected_assets_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_General_Zero:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_General_Zero:
  definition result.amounts_paid_for_rent equals $0.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_20_Percent_1599_99:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_20_Percent_1599_99:
  definition result.amounts_paid_for_rent equals $7,999.95
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,599.99

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_20_Percent_1600:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_20_Percent_1600:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,600.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_20_Percent_1600_01:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_20_Percent_1600_01:
  definition result.amounts_paid_for_rent equals $8,000.05
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,600.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_35_Percent_Age_35:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_35_Percent_Age_35:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $2,800.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_35_Percent_Age_36:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_35_Percent_Age_36:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,600.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_35_Percent_2800:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_35_Percent_2800:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $2,800.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_35_Percent_Above_Cap:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_35_Percent_Above_Cap:
  definition result.amounts_paid_for_rent equals $8,000.05
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $2,800.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_Exempt_Subsidy_Subtracted:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_Exempt_Subsidy_Subtracted:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $1,000.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,400.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_Base_67999_99:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_Base_67999_99:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $67,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,600.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_Base_68000:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_Base_68000:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,600.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_Base_68000_01:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_Base_68000_01:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI22_Rent_Base_Savings_Over_Limit:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction

scope Test_Bizkaia_W2BI22_Rent_Base_Savings_Over_Limit:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $68,000.01
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $0.00
```
