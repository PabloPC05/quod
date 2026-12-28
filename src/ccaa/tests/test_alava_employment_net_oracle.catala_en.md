> Using Alava_employment_net

# W2-VI-03 · Gastos, movilidad, bonificación y rendimiento neto

ADR 081 · CCAA_ALAVA 21 · CCAA_ALAVA 22 · CCAA_ALAVA 23

```catala
#[test]
declaration scope Test_Alava_03_BalanceBelow_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_BalanceBelow_Oracle:
  definition result.gross_employment_income equals $100.00
  definition result.social_security_contributions equals $100.01
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $100.01)
  assertion (result.employment_bonus = $0.00)
  assertion (result.net_employment_income = (-$0.01))

#[test]
declaration scope Test_Alava_03_BalanceAt_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_BalanceAt_Oracle:
  definition result.gross_employment_income equals $100.00
  definition result.social_security_contributions equals $100.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $100.00)
  assertion (result.employment_bonus = $0.00)
  assertion (result.net_employment_income = $0.00)

#[test]
declaration scope Test_Alava_03_BalanceAbove_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_BalanceAbove_Oracle:
  definition result.gross_employment_income equals $100.00
  definition result.social_security_contributions equals $99.99
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $99.99)
  assertion (result.employment_bonus = $0.01)
  assertion (result.net_employment_income = $0.00)

#[test]
declaration scope Test_Alava_03_Income14800Below_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Income14800Below_Oracle:
  definition result.gross_employment_income equals $14,799.99
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $8,000.00)
  assertion (result.net_employment_income = $6,799.99)

#[test]
declaration scope Test_Alava_03_Income14800At_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Income14800At_Oracle:
  definition result.gross_employment_income equals $14,800.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $8,000.00)
  assertion (result.net_employment_income = $6,800.00)

#[test]
declaration scope Test_Alava_03_Income14800Above_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Income14800Above_Oracle:
  definition result.gross_employment_income equals $14,800.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $7,999.99)
  assertion (result.net_employment_income = $6,800.02)

#[test]
declaration scope Test_Alava_03_Income23000Below_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Income23000Below_Oracle:
  definition result.gross_employment_income equals $22,999.99
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $2,999.65)
  assertion (result.net_employment_income = $20,000.34)

#[test]
declaration scope Test_Alava_03_Income23000At_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Income23000At_Oracle:
  definition result.gross_employment_income equals $23,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $2,999.64)
  assertion (result.net_employment_income = $20,000.36)

#[test]
declaration scope Test_Alava_03_Income23000Above_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Income23000Above_Oracle:
  definition result.gross_employment_income equals $23,000.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $20,000.01)

#[test]
declaration scope Test_Alava_03_OtherBelow_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_OtherBelow_Oracle:
  definition result.gross_employment_income equals $14,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $7,499.99
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $8,000.00)
  assertion (result.net_employment_income = $6,000.00)

#[test]
declaration scope Test_Alava_03_OtherAt_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_OtherAt_Oracle:
  definition result.gross_employment_income equals $14,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $7,500.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $8,000.00)
  assertion (result.net_employment_income = $6,000.00)

#[test]
declaration scope Test_Alava_03_OtherAbove_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_OtherAbove_Oracle:
  definition result.gross_employment_income equals $14,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $7,500.01
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $11,000.00)

#[test]
declaration scope Test_Alava_03_Zero_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Zero_Oracle:
  definition result.gross_employment_income equals $0.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $0.00)
  assertion (result.net_employment_income = $0.00)

#[test]
declaration scope Test_Alava_03_Cent_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Cent_Oracle:
  definition result.gross_employment_income equals $0.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $0.01)
  assertion (result.net_employment_income = $0.00)

#[test]
declaration scope Test_Alava_03_CentDeficit_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_CentDeficit_Oracle:
  definition result.gross_employment_income equals $0.00
  definition result.social_security_contributions equals $0.01
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.01)
  assertion (result.employment_bonus = $0.00)
  assertion (result.net_employment_income = (-$0.01))

#[test]
declaration scope Test_Alava_03_NegativeCentExpense_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_NegativeCentExpense_Oracle:
  definition result.gross_employment_income equals $10,000.00
  definition result.social_security_contributions equals -$0.01
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $8,000.00)
  assertion (result.net_employment_income = $2,000.00)

#[test]
declaration scope Test_Alava_03_Deficit_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Deficit_Oracle:
  definition result.gross_employment_income equals $20.00
  definition result.social_security_contributions equals $50.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $50.00)
  assertion (result.employment_bonus = $0.00)
  assertion (result.net_employment_income = (-$30.00))

#[test]
declaration scope Test_Alava_03_NegativeExpense_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_NegativeExpense_Oracle:
  definition result.gross_employment_income equals $10,000.00
  definition result.social_security_contributions equals -$10.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $8,000.00)
  assertion (result.net_employment_income = $2,000.00)

#[test]
declaration scope Test_Alava_03_OfficeCap_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_OfficeCap_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $100.00
  definition result.mandatory_political_organization_contributions equals $3,000.00
  definition result.public_office_income equals $10,000.00
  definition result.public_office_is_main_income_source equals true
  definition result.included_in_information_return equals true
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $2,600.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,400.00)

#[test]
declaration scope Test_Alava_03_OfficeSecondary_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_OfficeSecondary_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $100.00
  definition result.mandatory_political_organization_contributions equals $3,000.00
  definition result.public_office_income equals $10,000.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals true
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $100.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $26,900.00)

#[test]
declaration scope Test_Alava_03_OfficeUnreported_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_OfficeUnreported_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $100.00
  definition result.mandatory_political_organization_contributions equals $3,000.00
  definition result.public_office_income equals $10,000.00
  definition result.public_office_is_main_income_source equals true
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $100.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $26,900.00)

#[test]
declaration scope Test_Alava_03_MoveNone_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_MoveNone_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_Move20221231_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Move20221231_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2022-12-31|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_Move20230101_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Move20230101_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2023-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Move20230102_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Move20230102_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2023-01-02|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Move20240229_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Move20240229_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2024-02-29|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Move20251231_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Move20251231_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2025-12-31|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Move20261230_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Move20261230_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-12-30|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Move20261231_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Move20261231_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-12-31|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Move20270101_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Move20270101_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2027-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_Age0_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Age0_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Age35_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Age35_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Age36_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Age36_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 36
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $2,000.00)
  assertion (result.deductible_employment_expenses = $2,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $25,000.00)

#[test]
declaration scope Test_Alava_03_Age37_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Age37_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 37
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $2,000.00)
  assertion (result.deductible_employment_expenses = $2,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $25,000.00)

#[test]
declaration scope Test_Alava_03_Level0_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Level0_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_Level1_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Level1_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Level2_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Level2_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 2
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $3,000.00)
  assertion (result.deductible_employment_expenses = $3,000.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Incompatible_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Incompatible_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals true
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_PriorResidence_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_PriorResidence_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_ShortStay_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_ShortStay_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_LateJob_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_LateJob_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_UnrelatedJob_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_UnrelatedJob_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_Percent33Below_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent33Below_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.3299
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_Percent33At_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent33At_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.33
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $6,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Percent33Above_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent33Above_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.3301
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $6,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Percent65Below_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent65Below_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.6499
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $6,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Percent65At_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent65At_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.65
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $10,500.00)
  assertion (result.net_employment_income = $19,500.00)

#[test]
declaration scope Test_Alava_03_Percent65Above_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent65Above_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.6501
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $10,500.00)
  assertion (result.net_employment_income = $19,500.00)

#[test]
declaration scope Test_Alava_03_Percent25Below_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent25Below_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.33
  definition result.mobility_limitation_percentage equals 0.2499
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $6,000.00)
  assertion (result.net_employment_income = $24,000.00)

#[test]
declaration scope Test_Alava_03_Percent25At_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent25At_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.33
  definition result.mobility_limitation_percentage equals 0.25
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $10,500.00)
  assertion (result.net_employment_income = $19,500.00)

#[test]
declaration scope Test_Alava_03_Percent25Above_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Percent25Above_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.33
  definition result.mobility_limitation_percentage equals 0.2501
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $10,500.00)
  assertion (result.net_employment_income = $19,500.00)

#[test]
declaration scope Test_Alava_03_Inactive_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Inactive_Oracle:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.65
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $3,000.00)
  assertion (result.net_employment_income = $27,000.00)

#[test]
declaration scope Test_Alava_03_Limited_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_Limited_Oracle:
  definition result.gross_employment_income equals $12,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.65
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $12,000.00)
  assertion (result.net_employment_income = $0.00)

#[test]
declaration scope Test_Alava_03_SingleRounding_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_SingleRounding_Oracle:
  definition result.gross_employment_income equals $14,800.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.33
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $14,800.01)
  assertion (result.net_employment_income = $0.00)

# 2 × (8000 − 5200.01 × 0.6098) = 9658.067804.
#[test]
declaration scope Test_Alava_03_MultiplierBeforeRounding_Oracle:
  result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_Alava_03_MultiplierBeforeRounding_Oracle:
  definition result.gross_employment_income equals $20,000.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.33
  definition result.mobility_limitation_percentage equals 0.0
  assertion (result.mobility_expense = $0.00)
  assertion (result.deductible_employment_expenses = $0.00)
  assertion (result.employment_bonus = $9,658.07)
  assertion (result.net_employment_income = $10,341.94)
```
