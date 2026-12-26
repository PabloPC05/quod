> Using Bizkaia_housing_deductions

# Oracle ciego — W2-BI-23 (Bizkaia, arts. 87 y 87 bis)

Resultados derivados a mano de `sources/ccaa/2026/bizkaia/NF-13-2013.md:2470-2536` y de la interfaz
congelada. El art. 87 aplica el porcentaje a inversión más intereses, resta subvenciones exentas,
limita por cuota anual y por el saldo del límite acumulado de 36.000 euros, y exige base liquidable
de hasta 68.000 euros inclusive. Art. 87 bis: 18 % con tope anual de 3.000 euros.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_18_Percent_Age_36:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_18_Percent_Age_36:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $18.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_23_Percent_Age_35:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_23_Percent_Age_35:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 35
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $23.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_23_Percent_Age_36_Not_Young:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_23_Percent_Age_36_Not_Young:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $18.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_Base_67999_99:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_Base_67999_99:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $67,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $18.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_Base_68000:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_Base_68000:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $18.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_Base_68000_01:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_Base_68000_01:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_1530_Annual_Limit_Below:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_1530_Annual_Limit_Below:
  definition result.investment_amount equals $8,499.94
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $1,529.99

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_1530_Annual_Limit:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_1530_Annual_Limit:
  definition result.investment_amount equals $8,500.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $1,530.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_1530_Annual_Limit_Above:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_1530_Annual_Limit_Above:
  definition result.investment_amount equals $8,500.01
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $1,530.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_1955_Annual_Limit:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_1955_Annual_Limit:
  definition result.investment_amount equals $8,499.94
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 35
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $1,954.99

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_1955_Annual_Limit_Above:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_1955_Annual_Limit_Above:
  definition result.investment_amount equals $8,500.01
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 35
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $1,955.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_1955_Acquisition_Year_No_Annual_Cap:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_1955_Acquisition_Year_No_Annual_Cap:
  definition result.investment_amount equals $10,000.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 35
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals true
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $2,300.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_Global_Limit_35999_99:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_Global_Limit_35999_99:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $35,999.99
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $0.01

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_Global_Limit_36000:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_Global_Limit_36000:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $36,000.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_Global_Limit_36000_01:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_Global_Limit_36000_01:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $36,000.01
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Housing_Negative_Investment:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction

scope Test_Bizkaia_W2BI23_Housing_Negative_Investment:
  definition result.investment_amount equals -$100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Rehabilitation_3000_Below:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction

scope Test_Bizkaia_W2BI23_Rehabilitation_3000_Below:
  definition result.rehabilitation_amount equals $16,666.61
  definition result.exempt_subsidies equals $0.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  assertion result.rehabilitation_deduction = $2,999.99

#[test]
declaration scope Test_Bizkaia_W2BI23_Rehabilitation_3000:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction

scope Test_Bizkaia_W2BI23_Rehabilitation_3000:
  definition result.rehabilitation_amount equals $16,666.67
  definition result.exempt_subsidies equals $0.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  assertion result.rehabilitation_deduction = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Rehabilitation_3000_Above:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction

scope Test_Bizkaia_W2BI23_Rehabilitation_3000_Above:
  definition result.rehabilitation_amount equals $16,666.73
  definition result.exempt_subsidies equals $0.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  assertion result.rehabilitation_deduction = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI23_Rehabilitation_Not_Article_32_2_To_5:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction

scope Test_Bizkaia_W2BI23_Rehabilitation_Not_Article_32_2_To_5:
  definition result.rehabilitation_amount equals $20,000.00
  definition result.exempt_subsidies equals $0.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals false
  assertion result.rehabilitation_deduction = $0.00
```


```catala
#[test]
declaration scope Test_W2BI23_87_Collective_Incremented_Oracle:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Collective_Incremented_Oracle:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $23.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Housing_Account_Exclusion_Oracle:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Housing_Account_Exclusion_Oracle:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.housing_account_deposit equals true
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $18.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Reinvestment_Reduces_Global_Cap_Oracle:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Reinvestment_Reduces_Global_Cap_Oracle:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $10,000.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $34,200.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Under36_Housing_Account_Exclusion_Oracle:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Under36_Housing_Account_Exclusion_Oracle:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 35
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.housing_account_deposit equals true
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $18.00
```
