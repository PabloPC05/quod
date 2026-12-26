> Using Bizkaia_employment_net
> Using Fiscal_types

# Tests (Coder) — W2-BI-04

Las fronteras se cubren por debajo, en el umbral y por encima; las entradas negativas se sujetan a cero conforme al ADR 003 §4.1.

```catala
#[test]
declaration scope Test_W2BI04_BonusBase_14_799_99:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_BonusBase_14_799_99:
  definition result.gross_employment_income equals $14,799.99
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $8,000.00
```

```catala
#[test]
declaration scope Test_W2BI04_BonusBase_14_800_00:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_BonusBase_14_800_00:
  definition result.gross_employment_income equals $14,800.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $8,000.00
```

```catala
#[test]
declaration scope Test_W2BI04_BonusBase_14_800_01:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_BonusBase_14_800_01:
  definition result.gross_employment_income equals $14,800.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $7,999.99
```

```catala
#[test]
declaration scope Test_W2BI04_BonusBase_22_999_99:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_BonusBase_22_999_99:
  definition result.gross_employment_income equals $22,999.99
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $2,999.65
```

```catala
#[test]
declaration scope Test_W2BI04_BonusBase_23_000_00:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_BonusBase_23_000_00:
  definition result.gross_employment_income equals $23,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $2,999.64
```

```catala
#[test]
declaration scope Test_W2BI04_BonusBase_23_000_01:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_BonusBase_23_000_01:
  definition result.gross_employment_income equals $23,000.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI04_Disability_Between33And65_false:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_Disability_Between33And65_false:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Between33And65
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $9,658.08
```

```catala
#[test]
declaration scope Test_W2BI04_Disability_Between33And65_true:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_Disability_Between33And65_true:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals Between33And65
  definition result.reduced_mobility equals true
  assertion result.employment_bonus = $16,901.64
```

```catala
#[test]
declaration scope Test_W2BI04_Disability_AtLeast65_false:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_Disability_AtLeast65_false:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.disability_level equals AtLeast65
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $16,901.64
```

```catala
#[test]
declaration scope Test_W2BI04_NegativeMoney:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_NegativeMoney:
  definition result.gross_employment_income equals -$1.00
  definition result.social_security_contributions equals -$2.00
  definition result.mandatory_political_organization_contributions equals -$3.00
  definition result.public_office_is_main_income_source equals true
  definition result.non_employment_income_in_tax_base equals -$4.00
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $0.00
  assertion result.net_employment_income = -$1.00
```

```catala
#[test]
declaration scope Test_W2BI04_OtherIncomeThreshold:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_OtherIncomeThreshold:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $7,500.01
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $3,000.00
```


## Art. 23.2 — umbral de las demás rentas

```catala
#[test]
declaration scope Test_W2BI04_OtherIncome_7_499_99:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_OtherIncome_7_499_99:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $7,499.99
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $4,829.04
```

```catala
#[test]
declaration scope Test_W2BI04_OtherIncome_7_500_00:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_OtherIncome_7_500_00:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $7,500.00
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $4,829.04
```

```catala
#[test]
declaration scope Test_W2BI04_OtherIncome_7_500_01:
  output result scope Bizkaia_employment_net.BizkaiaEmploymentNetIncome

scope Test_W2BI04_OtherIncome_7_500_01:
  definition result.gross_employment_income equals $20,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.non_employment_income_in_tax_base equals $7,500.01
  definition result.disability_level equals None
  definition result.reduced_mobility equals false
  assertion result.employment_bonus = $3,000.00
```
