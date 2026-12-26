> Using Bizkaia_employment_net
> Using Fiscal_types

# Oracle W2-BI-04 — rendimiento neto del trabajo (arts. 21–23 NF 13/2013)

Valores calculados directamente de la fuente fijada. Los umbrales monetarios se prueban en 0, u−0,01, u y u+0,01. El importe de la bonificación de la franja intermedia es 8.000 − 0,6098 × (diferencia − 14.800); la bonificación no puede dejar rendimiento neto negativo. Aplicando literalmente el coeficiente, la regla b da 2.999,64 euros en 23.000 euros y la regla c da 3.000 euros justo por encima.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI04_Bonus_At_Zero:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Bonus_At_Zero:
  definition result.gross_employment_income equals $0.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $0.00
  assertion result.net_employment_income = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI04_Bonus_14800_Minus_Cent:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Bonus_14800_Minus_Cent:
  definition result.gross_employment_income equals $14,799.99
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $6,799.99

#[test]
declaration scope Test_Bizkaia_W2BI04_Bonus_14800:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Bonus_14800:
  definition result.gross_employment_income equals $14,800.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $6,800.00

#[test]
declaration scope Test_Bizkaia_W2BI04_Bonus_14800_Plus_Cent:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Bonus_14800_Plus_Cent:
  definition result.gross_employment_income equals $14,800.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $7,999.99
  assertion result.net_employment_income = $6,800.02

#[test]
declaration scope Test_Bizkaia_W2BI04_Bonus_23000_Minus_Cent:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Bonus_23000_Minus_Cent:
  definition result.gross_employment_income equals $22,999.99
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $2,999.65
  assertion result.net_employment_income = $20,000.34

#[test]
declaration scope Test_Bizkaia_W2BI04_Bonus_23000:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Bonus_23000:
  definition result.gross_employment_income equals $23,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $2,999.64
  assertion result.net_employment_income = $20,000.36

#[test]
declaration scope Test_Bizkaia_W2BI04_Bonus_23000_Plus_Cent:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Bonus_23000_Plus_Cent:
  definition result.gross_employment_income equals $23,000.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $20,000.01

#[test]
declaration scope Test_Bizkaia_W2BI04_NonEmployment_7500_Minus_Cent:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_NonEmployment_7500_Minus_Cent:
  definition result.gross_employment_income equals $10,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $7,499.99
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $2,000.00

#[test]
declaration scope Test_Bizkaia_W2BI04_NonEmployment_7500:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_NonEmployment_7500:
  definition result.gross_employment_income equals $10,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $7,500.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $2,000.00

#[test]
declaration scope Test_Bizkaia_W2BI04_NonEmployment_7500_Plus_Cent:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_NonEmployment_7500_Plus_Cent:
  definition result.gross_employment_income equals $10,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $7,500.01
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $7,000.00

#[test]
declaration scope Test_Bizkaia_W2BI04_Political_Contribution_Capped:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Political_Contribution_Capped:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $10,000.00
  definition result.public_office_is_main_income_source equals true
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $7,878.04
  assertion result.net_employment_income = $7,121.96

#[test]
declaration scope Test_Bizkaia_W2BI04_Disability_33_to_65:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Disability_33_to_65:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $9,658.08
  assertion result.net_employment_income = $10,341.92

#[test]
declaration scope Test_Bizkaia_W2BI04_Disability_33_to_65_Reduced_Mobility:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Disability_33_to_65_Reduced_Mobility:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.reduced_mobility equals true
  assertion result.employment_bonus = $16,901.64
  assertion result.net_employment_income = $3,098.36

#[test]
declaration scope Test_Bizkaia_W2BI04_Disability_AtLeast65:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Disability_AtLeast65:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $16,901.64
  assertion result.net_employment_income = $3,098.36

#[test]
declaration scope Test_Bizkaia_W2BI04_Negative_Money:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome
scope Test_Bizkaia_W2BI04_Negative_Money:
  definition result.gross_employment_income equals -$100.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $0.00
  assertion result.net_employment_income = -$100.00
```
