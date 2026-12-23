> Using Employment_net_2023
> Using Fiscal_types

# Tests de frontera — `Employment_net_2023` (IR23-04)

_Arts. 19 y 20 LIRPF y arts. 10 y 11 RIRPF. Cada umbral del texto legal se prueba en `0`, `u - 0.01`, `u` y `u + 0.01`. Los importes esperados se calculan con la aritmética de `money` documentada en `src/core/fiscal_types.catala_en.md` §4 (dos decimales, redondeo alejándose de cero en cada operación)._

## 1. Gastos deducibles del trabajo (`DeductibleEmploymentExpenses`)

```catala
#[test]
declaration scope Test_EmploymentNet_Expenses_Only_Standard_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Expenses_All_Letters_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_College_Fees_499_99_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_College_Fees_500_00_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_College_Fees_500_01_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Legal_Defence_299_99_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Legal_Defence_300_00_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Legal_Defence_300_01_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Other_Expenses_Limit_Below_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Other_Expenses_Limit_At_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Other_Expenses_Limit_Above_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Other_Expenses_Limit_Gross_Zero_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Other_Expenses_Limit_Exhausted_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Disability_Between_33_And_65_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Disability_Mobility_Reduced_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Disability_At_Least_65_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Disability_Not_Active_Worker_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Relocation_Year_Of_Change_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Relocation_Next_Year_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Relocation_Out_Of_Window_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Relocation_Not_Registered_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Relocation_No_Residence_Change_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023

#[test]
declaration scope Test_EmploymentNet_Relocation_No_Change_Declared_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023```

```catala
scope Test_EmploymentNet_Expenses_Only_Standard_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.expenses_excluding_other_expenses = $0.00
  assertion expenses.deductible_employment_expenses = $2,000.00

scope Test_EmploymentNet_Expenses_All_Letters_2023:
  definition expenses.gross_employment_income equals $40,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $2,000.00
  definition expenses.passive_rights_deductions equals $100.00
  definition expenses.orphan_school_contributions equals $50.00
  definition expenses.union_fees equals $200.00
  definition expenses.professional_college_fees equals $800.00
  definition expenses.legal_defence_expenses equals $500.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.expenses_excluding_other_expenses = $3,150.00
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.deductible_employment_expenses = $5,150.00

scope Test_EmploymentNet_College_Fees_499_99_2023:
  definition expenses.gross_employment_income equals $40,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $499.99
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.expenses_excluding_other_expenses = $499.99
  assertion expenses.deductible_employment_expenses = $2,499.99

scope Test_EmploymentNet_College_Fees_500_00_2023:
  definition expenses.gross_employment_income equals $40,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $500.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.expenses_excluding_other_expenses = $500.00
  assertion expenses.deductible_employment_expenses = $2,500.00

scope Test_EmploymentNet_College_Fees_500_01_2023:
  definition expenses.gross_employment_income equals $40,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $500.01
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.expenses_excluding_other_expenses = $500.00
  assertion expenses.deductible_employment_expenses = $2,500.00

scope Test_EmploymentNet_Legal_Defence_299_99_2023:
  definition expenses.gross_employment_income equals $40,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $299.99
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.expenses_excluding_other_expenses = $299.99
  assertion expenses.deductible_employment_expenses = $2,299.99

scope Test_EmploymentNet_Legal_Defence_300_00_2023:
  definition expenses.gross_employment_income equals $40,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $300.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.expenses_excluding_other_expenses = $300.00
  assertion expenses.deductible_employment_expenses = $2,300.00

scope Test_EmploymentNet_Legal_Defence_300_01_2023:
  definition expenses.gross_employment_income equals $40,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $300.01
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.expenses_excluding_other_expenses = $300.00
  assertion expenses.deductible_employment_expenses = $2,300.00

scope Test_EmploymentNet_Other_Expenses_Limit_Below_2023:
  definition expenses.gross_employment_income equals $5,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $3,000.01
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $1,999.99
  assertion expenses.deductible_employment_expenses = $5,000.00

scope Test_EmploymentNet_Other_Expenses_Limit_At_2023:
  definition expenses.gross_employment_income equals $5,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $3,000.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.deductible_employment_expenses = $5,000.00

scope Test_EmploymentNet_Other_Expenses_Limit_Above_2023:
  definition expenses.gross_employment_income equals $5,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $2,999.99
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.deductible_employment_expenses = $4,999.99

scope Test_EmploymentNet_Other_Expenses_Limit_Gross_Zero_2023:
  definition expenses.gross_employment_income equals $0.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $0.00
  assertion expenses.deductible_employment_expenses = $0.00

scope Test_EmploymentNet_Other_Expenses_Limit_Exhausted_2023:
  definition expenses.gross_employment_income equals $0.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $100.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.expenses_excluding_other_expenses = $100.00
  assertion expenses.other_deductible_expenses = $0.00
  assertion expenses.deductible_employment_expenses = $100.00

scope Test_EmploymentNet_Disability_Between_33_And_65_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals Between33And65
  definition expenses.active_worker equals true
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $5,500.00
  assertion expenses.deductible_employment_expenses = $5,500.00

scope Test_EmploymentNet_Disability_Mobility_Reduced_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals Between33And65
  definition expenses.active_worker equals true
  definition expenses.requires_assistance_or_reduced_mobility equals true
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $9,750.00
  assertion expenses.deductible_employment_expenses = $9,750.00

scope Test_EmploymentNet_Disability_At_Least_65_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals AtLeast65
  definition expenses.active_worker equals true
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $9,750.00
  assertion expenses.deductible_employment_expenses = $9,750.00

scope Test_EmploymentNet_Disability_Not_Active_Worker_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals AtLeast65
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.deductible_employment_expenses = $2,000.00

scope Test_EmploymentNet_Relocation_Year_Of_Change_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals true
  definition expenses.relocation_requires_change_of_residence equals true
  definition expenses.relocation_period_offset equals Present content 0
  assertion expenses.other_deductible_expenses = $4,000.00
  assertion expenses.deductible_employment_expenses = $4,000.00

scope Test_EmploymentNet_Relocation_Next_Year_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals true
  definition expenses.relocation_requires_change_of_residence equals true
  definition expenses.relocation_period_offset equals Present content 1
  assertion expenses.other_deductible_expenses = $4,000.00
  assertion expenses.deductible_employment_expenses = $4,000.00

scope Test_EmploymentNet_Relocation_Out_Of_Window_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals true
  definition expenses.relocation_requires_change_of_residence equals true
  definition expenses.relocation_period_offset equals Present content 2
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.deductible_employment_expenses = $2,000.00

scope Test_EmploymentNet_Relocation_Not_Registered_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals true
  definition expenses.relocation_period_offset equals Present content 0
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.deductible_employment_expenses = $2,000.00

scope Test_EmploymentNet_Relocation_No_Residence_Change_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals true
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Present content 0
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.deductible_employment_expenses = $2,000.00

scope Test_EmploymentNet_Relocation_No_Change_Declared_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals true
  definition expenses.relocation_requires_change_of_residence equals true
  definition expenses.relocation_period_offset equals Absent
  assertion expenses.other_deductible_expenses = $2,000.00
  assertion expenses.deductible_employment_expenses = $2,000.00
```

## 2. Reducción por obtención de rendimientos del trabajo (`EmploymentIncomeReduction`)

Cada límite del art. 20 se comprueba por debajo, en el límite y por encima. Se incluyen el máximo de `$6,498.00`, el corte de `$14,047.50`, el límite de `$19,747.50` y el umbral de otras rentas de `$6,500.00`.

```catala
#[test]
declaration scope Test_EmploymentNet_Reduction_Net_Zero_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Maximum_6497_99_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Maximum_6498_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Maximum_6498_01_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Threshold_14047_49_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Threshold_14047_50_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Threshold_14047_51_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Threshold_19747_49_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Threshold_19747_50_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Threshold_19747_51_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Other_Income_6499_99_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Other_Income_6500_00_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
#[test]
declaration scope Test_EmploymentNet_Reduction_Other_Income_6500_01_2023:
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
```

```catala
scope Test_EmploymentNet_Reduction_Net_Zero_2023:
  definition reduction.gross_employment_income equals $0.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $6,498.00

scope Test_EmploymentNet_Reduction_Maximum_6497_99_2023:
  definition reduction.gross_employment_income equals $6,497.99
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $6,498.00

scope Test_EmploymentNet_Reduction_Maximum_6498_2023:
  definition reduction.gross_employment_income equals $6,498.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $6,498.00

scope Test_EmploymentNet_Reduction_Maximum_6498_01_2023:
  definition reduction.gross_employment_income equals $6,498.01
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $6,498.00

scope Test_EmploymentNet_Reduction_Threshold_14047_49_2023:
  definition reduction.gross_employment_income equals $14,047.49
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $6,498.00

scope Test_EmploymentNet_Reduction_Threshold_14047_50_2023:
  definition reduction.gross_employment_income equals $14,047.50
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $6,498.00

scope Test_EmploymentNet_Reduction_Threshold_14047_51_2023:
  definition reduction.gross_employment_income equals $14,047.51
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $6,497.99

scope Test_EmploymentNet_Reduction_Threshold_19747_49_2023:
  definition reduction.gross_employment_income equals $19,747.49
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $0.01

scope Test_EmploymentNet_Reduction_Threshold_19747_50_2023:
  definition reduction.gross_employment_income equals $19,747.50
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $0.00

scope Test_EmploymentNet_Reduction_Threshold_19747_51_2023:
  definition reduction.gross_employment_income equals $19,747.51
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  assertion reduction.employment_income_reduction = $0.00

scope Test_EmploymentNet_Reduction_Other_Income_6499_99_2023:
  definition reduction.gross_employment_income equals $10,000.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $6,499.99
  assertion reduction.employment_income_reduction = $6,498.00

scope Test_EmploymentNet_Reduction_Other_Income_6500_00_2023:
  definition reduction.gross_employment_income equals $10,000.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $6,500.00
  assertion reduction.employment_income_reduction = $6,498.00

scope Test_EmploymentNet_Reduction_Other_Income_6500_01_2023:
  definition reduction.gross_employment_income equals $10,000.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals $0.00
  definition reduction.non_employment_income_excluding_exempt equals $6,500.01
  assertion reduction.employment_income_reduction = $0.00

```
## 3. Rendimiento neto del trabajo (`NetEmploymentIncome`)

```catala
#[test]
declaration scope Test_EmploymentNet_Chain_No_Reduction_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
  output result scope Employment_net_2023.NetEmploymentIncome2023

#[test]
declaration scope Test_EmploymentNet_Chain_With_Bracket_C_Reduction_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
  output result scope Employment_net_2023.NetEmploymentIncome2023

#[test]
declaration scope Test_EmploymentNet_Chain_Reduction_Floor_Zero_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
  output result scope Employment_net_2023.NetEmploymentIncome2023

#[test]
declaration scope Test_EmploymentNet_Chain_Negative_Without_Reduction_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
  output result scope Employment_net_2023.NetEmploymentIncome2023

#[test]
declaration scope Test_EmploymentNet_Chain_Negative_With_Reduction_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
  output result scope Employment_net_2023.NetEmploymentIncome2023```

```catala
scope Test_EmploymentNet_Chain_No_Reduction_2023:
  definition expenses.gross_employment_income equals $30,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $1,500.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $100.00
  definition expenses.professional_college_fees equals $600.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  definition reduction.gross_employment_income equals $30,000.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals expenses.expenses_excluding_other_expenses
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  definition result.gross_employment_income equals $30,000.00
  definition result.irregular_work_reduction equals $0.00
  definition result.deductible_employment_expenses equals expenses.deductible_employment_expenses
  definition result.employment_income_reduction equals reduction.employment_income_reduction
  assertion result.net_employment_income = $25,900.00

scope Test_EmploymentNet_Chain_With_Bracket_C_Reduction_2023:
  definition expenses.gross_employment_income equals $20,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $1,500.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  definition reduction.gross_employment_income equals $20,000.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals expenses.expenses_excluding_other_expenses
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  definition result.gross_employment_income equals $20,000.00
  definition result.irregular_work_reduction equals $0.00
  definition result.deductible_employment_expenses equals expenses.deductible_employment_expenses
  definition result.employment_income_reduction equals reduction.employment_income_reduction
  assertion result.net_employment_income = $15,077.85

scope Test_EmploymentNet_Chain_Reduction_Floor_Zero_2023:
  definition expenses.gross_employment_income equals $3,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $0.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  definition reduction.gross_employment_income equals $3,000.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals expenses.expenses_excluding_other_expenses
  definition reduction.non_employment_income_excluding_exempt equals $0.00
  definition result.gross_employment_income equals $3,000.00
  definition result.irregular_work_reduction equals $0.00
  definition result.deductible_employment_expenses equals expenses.deductible_employment_expenses
  definition result.employment_income_reduction equals reduction.employment_income_reduction
  assertion result.net_employment_income = $0.00

scope Test_EmploymentNet_Chain_Negative_Without_Reduction_2023:
  definition expenses.gross_employment_income equals $1,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $2,000.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  definition reduction.gross_employment_income equals $1,000.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals expenses.expenses_excluding_other_expenses
  definition reduction.non_employment_income_excluding_exempt equals $7,000.00
  definition result.gross_employment_income equals $1,000.00
  definition result.irregular_work_reduction equals $0.00
  definition result.deductible_employment_expenses equals expenses.deductible_employment_expenses
  definition result.employment_income_reduction equals reduction.employment_income_reduction
  assertion result.net_employment_income = -$1,000.00

scope Test_EmploymentNet_Chain_Negative_With_Reduction_2023:
  definition expenses.gross_employment_income equals $1,000.00
  definition expenses.irregular_work_reduction equals $0.00
  definition expenses.social_security_contributions equals $2,000.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals None
  definition expenses.active_worker equals false
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  definition reduction.gross_employment_income equals $1,000.00
  definition reduction.irregular_work_reduction equals $0.00
  definition reduction.expenses_excluding_other_expenses equals expenses.expenses_excluding_other_expenses
  definition reduction.non_employment_income_excluding_exempt equals $6,500.00
  definition result.gross_employment_income equals $1,000.00
  definition result.irregular_work_reduction equals $0.00
  definition result.deductible_employment_expenses equals expenses.deductible_employment_expenses
  definition result.employment_income_reduction equals reduction.employment_income_reduction
  assertion result.net_employment_income = $0.00
```

## 4. Cadena con la reducción del art. 18 (W1-02 → W1-03)

_Cierra el contrato W1-02 → W1-03: la reducción del art. 18.2 que publica `IrregularWorkReduction`
entra en los tres *scopes* del módulo y la cadena reproduce al céntimo la aritmética del Manual
Práctico de la AEAT (cap. 3, caso práctico): 20.300 − 3.060 = 17.240 de «total ingresos
computables»; 17.240 − 3.600 = 13.640 de base del art. 20; y 8.140 − 7.302 = 838 de rendimiento neto
reducido._

```catala
#[test]
declaration scope Test_EmploymentNet_Chain_With_Article_18_Reduction_2023:
  output expenses scope Employment_net_2023.DeductibleEmploymentExpenses2023
  output reduction scope Employment_net_2023.EmploymentIncomeReduction2023
  output result scope Employment_net_2023.NetEmploymentIncome2023
```

```catala
scope Test_EmploymentNet_Chain_With_Article_18_Reduction_2023:
  definition expenses.gross_employment_income equals $20,300.00
  definition expenses.irregular_work_reduction equals $3,060.00
  definition expenses.social_security_contributions equals $3,600.00
  definition expenses.passive_rights_deductions equals $0.00
  definition expenses.orphan_school_contributions equals $0.00
  definition expenses.union_fees equals $0.00
  definition expenses.professional_college_fees equals $0.00
  definition expenses.legal_defence_expenses equals $0.00
  definition expenses.disability_level equals Between33And65
  definition expenses.active_worker equals true
  definition expenses.requires_assistance_or_reduced_mobility equals false
  definition expenses.unemployed_registered_at_employment_office equals false
  definition expenses.relocation_requires_change_of_residence equals false
  definition expenses.relocation_period_offset equals Absent
  definition reduction.gross_employment_income equals $20,300.00
  definition reduction.irregular_work_reduction equals $3,060.00
  definition reduction.expenses_excluding_other_expenses equals expenses.expenses_excluding_other_expenses
  definition reduction.non_employment_income_excluding_exempt equals $5,500.00
  definition result.gross_employment_income equals $20,300.00
  definition result.irregular_work_reduction equals $3,060.00
  definition result.deductible_employment_expenses equals expenses.deductible_employment_expenses
  definition result.employment_income_reduction equals reduction.employment_income_reduction
  # «Total ingresos computables» del ejemplo: 20.300 − 3.060.
  # Gastos: 3.600 (letras a a e) + 2.000 + 3.500 (letra f).
  assertion expenses.deductible_employment_expenses = $9,100.00
  # Base del art. 20: rendimiento neto previo 17.240 − 3.600 = 13.640.
  assertion reduction.employment_income_reduction = $6,498.00
  # Rendimiento neto reducido: 8.140 − 6.498.
  assertion result.net_employment_income = $1,642.00
```
