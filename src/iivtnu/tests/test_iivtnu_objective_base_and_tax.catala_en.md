> Using Iivtnu_objective_base_and_tax

# W7-PLV-02 · Coder · ADR 079

```catala
#[test]
declaration scope Test_PLV2_Table1Year0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 1
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = (0.16 / 12.0)
  assertion result.objective_base = $160.00
  assertion result.minimum_base = $160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $160.00
  assertion result.gross_tax = $48.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $48.00

#[test]
declaration scope Test_PLV2_Table1Year1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Table1Year2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Table1Year3:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year3:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 36
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Table1Year4:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year4:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Table1Year5:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year5:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00

#[test]
declaration scope Test_PLV2_Table1Year6:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year6:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.20
  assertion result.applicable_coefficient = 0.20
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00

#[test]
declaration scope Test_PLV2_Table1Year7:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year7:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00

#[test]
declaration scope Test_PLV2_Table1Year8:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year8:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00

#[test]
declaration scope Test_PLV2_Table1Year9:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year9:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00

#[test]
declaration scope Test_PLV2_Table1Year10:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year10:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Table1Year11:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year11:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00

#[test]
declaration scope Test_PLV2_Table1Year12:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year12:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00

#[test]
declaration scope Test_PLV2_Table1Year13:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year13:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Table1Year14:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year14:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 168
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Table1Year15:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year15:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Table1Year16:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year16:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Table1Year17:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year17:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00

#[test]
declaration scope Test_PLV2_Table1Year18:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year18:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Table1Year19:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year19:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00

#[test]
declaration scope Test_PLV2_Table1Year20:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table1Year20:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.35
  assertion result.objective_base = $4,200.00
  assertion result.minimum_base = $4,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,200.00
  assertion result.gross_tax = $1,260.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,260.00

#[test]
declaration scope Test_PLV2_Table2Year0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 1
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = (0.15 / 12.0)
  assertion result.objective_base = $150.00
  assertion result.minimum_base = $150.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $150.00
  assertion result.gross_tax = $45.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $45.00

#[test]
declaration scope Test_PLV2_Table2Year1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Table2Year2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Table2Year3:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year3:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 36
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Table2Year4:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year4:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Table2Year5:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year5:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00

#[test]
declaration scope Test_PLV2_Table2Year6:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year6:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Table2Year7:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year7:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.20
  assertion result.applicable_coefficient = 0.20
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00

#[test]
declaration scope Test_PLV2_Table2Year8:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year8:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Table2Year9:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year9:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Table2Year10:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year10:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00

#[test]
declaration scope Test_PLV2_Table2Year11:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year11:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Table2Year12:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year12:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Table2Year13:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year13:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Table2Year14:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year14:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 168
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Table2Year15:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year15:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Table2Year16:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year16:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Table2Year17:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year17:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00

#[test]
declaration scope Test_PLV2_Table2Year18:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year18:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00

#[test]
declaration scope Test_PLV2_Table2Year19:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year19:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00

#[test]
declaration scope Test_PLV2_Table2Year20:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table2Year20:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.40
  assertion result.applicable_coefficient = 0.40
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00

#[test]
declaration scope Test_PLV2_Table3Year0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 1
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = (0.17 / 12.0)
  assertion result.objective_base = $170.00
  assertion result.minimum_base = $170.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $170.00
  assertion result.gross_tax = $51.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $51.00

#[test]
declaration scope Test_PLV2_Table3Year1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Table3Year2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Table3Year3:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year3:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 36
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00

#[test]
declaration scope Test_PLV2_Table3Year4:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year4:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00

#[test]
declaration scope Test_PLV2_Table3Year5:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year5:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Table3Year6:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year6:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00

#[test]
declaration scope Test_PLV2_Table3Year7:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year7:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00

#[test]
declaration scope Test_PLV2_Table3Year8:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year8:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.24
  assertion result.applicable_coefficient = 0.24
  assertion result.objective_base = $2,880.00
  assertion result.minimum_base = $2,880.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,880.00
  assertion result.gross_tax = $864.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $864.00

#[test]
declaration scope Test_PLV2_Table3Year9:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year9:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.25
  assertion result.applicable_coefficient = 0.25
  assertion result.objective_base = $3,000.00
  assertion result.minimum_base = $3,000.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,000.00
  assertion result.gross_tax = $900.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $900.00

#[test]
declaration scope Test_PLV2_Table3Year10:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year10:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00

#[test]
declaration scope Test_PLV2_Table3Year11:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year11:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00

#[test]
declaration scope Test_PLV2_Table3Year12:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year12:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Table3Year13:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year13:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00

#[test]
declaration scope Test_PLV2_Table3Year14:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year14:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 168
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00

#[test]
declaration scope Test_PLV2_Table3Year15:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year15:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00

#[test]
declaration scope Test_PLV2_Table3Year16:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year16:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00

#[test]
declaration scope Test_PLV2_Table3Year17:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year17:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00

#[test]
declaration scope Test_PLV2_Table3Year18:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year18:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00

#[test]
declaration scope Test_PLV2_Table3Year19:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year19:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.20
  assertion result.applicable_coefficient = 0.20
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00

#[test]
declaration scope Test_PLV2_Table3Year20:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Table3Year20:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.30
  assertion result.applicable_coefficient = 0.30
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00

#[test]
declaration scope Test_PLV2_Month0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 0
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = (0.15 * 0.0 / 12.0)
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_PLV2_Month2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 2
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = (0.15 * 2.0 / 12.0)
  assertion result.objective_base = $300.00
  assertion result.minimum_base = $300.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $300.00
  assertion result.gross_tax = $90.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $90.00

#[test]
declaration scope Test_PLV2_Month10:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month10:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 10
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = (0.15 * 10.0 / 12.0)
  assertion result.objective_base = $1,500.00
  assertion result.minimum_base = $1,500.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,500.00
  assertion result.gross_tax = $450.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $450.00

#[test]
declaration scope Test_PLV2_Month11:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month11:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 11
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = (0.15 * 11.0 / 12.0)
  assertion result.objective_base = $1,650.00
  assertion result.minimum_base = $1,650.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,650.00
  assertion result.gross_tax = $495.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $495.00

#[test]
declaration scope Test_PLV2_Month13:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month13:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 13
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Month23:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month23:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 23
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Month25:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month25:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 25
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Month35:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month35:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 35
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Month37:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month37:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 37
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Month47:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month47:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 47
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Month49:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month49:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 49
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Month59:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month59:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 59
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Month61:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month61:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 61
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00

#[test]
declaration scope Test_PLV2_Month71:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month71:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 71
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00

#[test]
declaration scope Test_PLV2_Month73:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month73:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 73
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Month83:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month83:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 83
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Month85:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month85:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 85
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.20
  assertion result.applicable_coefficient = 0.20
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00

#[test]
declaration scope Test_PLV2_Month95:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month95:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 95
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.20
  assertion result.applicable_coefficient = 0.20
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00

#[test]
declaration scope Test_PLV2_Month97:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month97:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 97
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Month107:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month107:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 107
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Month109:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month109:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 109
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Month119:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month119:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 119
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Month121:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month121:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 121
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00

#[test]
declaration scope Test_PLV2_Month131:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month131:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 131
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00

#[test]
declaration scope Test_PLV2_Month133:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month133:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 133
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Month143:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month143:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 143
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Month145:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month145:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 145
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Month155:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month155:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 155
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Month157:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month157:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 157
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Month167:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month167:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 167
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Month169:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month169:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 169
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Month179:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month179:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 179
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Month181:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month181:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 181
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Month191:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month191:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 191
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Month193:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month193:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 193
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Month203:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month203:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 203
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Month205:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month205:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 205
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00

#[test]
declaration scope Test_PLV2_Month215:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month215:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 215
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00

#[test]
declaration scope Test_PLV2_Month217:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month217:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 217
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00

#[test]
declaration scope Test_PLV2_Month227:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month227:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 227
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00

#[test]
declaration scope Test_PLV2_Month229:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month229:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 229
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00

#[test]
declaration scope Test_PLV2_Month239:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month239:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 239
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00

#[test]
declaration scope Test_PLV2_Month241:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Month241:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 241
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.40
  assertion result.applicable_coefficient = 0.40
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00

#[test]
declaration scope Test_PLV2_Date0101:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Date0101:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 360
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.35
  assertion result.objective_base = $4,200.00
  assertion result.minimum_base = $4,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,200.00
  assertion result.gross_tax = $1,260.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,260.00

#[test]
declaration scope Test_PLV2_Date0102:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Date0102:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-02|
  definition result.completed_months equals 360
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.35
  assertion result.objective_base = $4,200.00
  assertion result.minimum_base = $4,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,200.00
  assertion result.gross_tax = $1,260.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,260.00

#[test]
declaration scope Test_PLV2_Date0129:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Date0129:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-29|
  definition result.completed_months equals 360
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.40
  assertion result.applicable_coefficient = 0.40
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00

#[test]
declaration scope Test_PLV2_Date1130:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Date1130:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.completed_months equals 360
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.40
  assertion result.applicable_coefficient = 0.40
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00

#[test]
declaration scope Test_PLV2_Date1202:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Date1202:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-02|
  definition result.completed_months equals 360
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.30
  assertion result.applicable_coefficient = 0.30
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00

#[test]
declaration scope Test_PLV2_Date1230:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Date1230:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-30|
  definition result.completed_months equals 360
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.30
  assertion result.applicable_coefficient = 0.30
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00

#[test]
declaration scope Test_PLV2_Date1231:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Date1231:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.completed_months equals 360
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.30
  assertion result.applicable_coefficient = 0.30
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00

#[test]
declaration scope Test_PLV2_LocalCap0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_LocalCap0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.0
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.0
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_PLV2_LocalCap1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_LocalCap1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1499
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.1499
  assertion result.objective_base = $1,798.80
  assertion result.minimum_base = $1,798.80
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,798.80
  assertion result.gross_tax = $539.64
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $539.64

#[test]
declaration scope Test_PLV2_LocalCap2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_LocalCap2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.15
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_LocalCap3:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_LocalCap3:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1501
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Maximum0Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum0Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.08
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.08
  assertion result.objective_base = $960.00
  assertion result.minimum_base = $960.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $960.00
  assertion result.gross_tax = $288.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $288.00

#[test]
declaration scope Test_PLV2_Maximum0At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum0At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.09
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Maximum0Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum0Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.10
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Maximum1Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum1Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.09
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00

#[test]
declaration scope Test_PLV2_Maximum1At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum1At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.10
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Maximum1Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum1Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.11
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.10
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Maximum2Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum2Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.10
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.10
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00

#[test]
declaration scope Test_PLV2_Maximum2At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum2At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.11
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00

#[test]
declaration scope Test_PLV2_Maximum2Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum2Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.12
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00

#[test]
declaration scope Test_PLV2_Maximum3Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum3Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.11
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00

#[test]
declaration scope Test_PLV2_Maximum3At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum3At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.12
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00

#[test]
declaration scope Test_PLV2_Maximum3Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum3Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.13
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00

#[test]
declaration scope Test_PLV2_Maximum4Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum4Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.12
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00

#[test]
declaration scope Test_PLV2_Maximum4At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum4At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.13
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00

#[test]
declaration scope Test_PLV2_Maximum4Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum4Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.14
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00

#[test]
declaration scope Test_PLV2_Maximum5Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum5Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.13
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00

#[test]
declaration scope Test_PLV2_Maximum5At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum5At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.14
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Maximum5Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum5Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.15
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Maximum6Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum6Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.14
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00

#[test]
declaration scope Test_PLV2_Maximum6At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum6At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.15
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Maximum6Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum6Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.16
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Maximum7Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum7Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 11
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.15
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = (0.15 * 11.0 / 12.0)
  assertion result.objective_base = $1,650.00
  assertion result.minimum_base = $1,650.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,650.00
  assertion result.gross_tax = $495.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $495.00

#[test]
declaration scope Test_PLV2_Maximum7At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum7At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 11
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.16
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = (0.16 * 11.0 / 12.0)
  assertion result.objective_base = $1,760.00
  assertion result.minimum_base = $1,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,760.00
  assertion result.gross_tax = $528.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $528.00

#[test]
declaration scope Test_PLV2_Maximum7Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum7Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 11
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.17
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = (0.16 * 11.0 / 12.0)
  assertion result.objective_base = $1,760.00
  assertion result.minimum_base = $1,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,760.00
  assertion result.gross_tax = $528.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $528.00

#[test]
declaration scope Test_PLV2_Maximum8Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum8Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.16
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00

#[test]
declaration scope Test_PLV2_Maximum8At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum8At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.17
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00

#[test]
declaration scope Test_PLV2_Maximum8Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum8Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.18
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00

#[test]
declaration scope Test_PLV2_Maximum9Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum9Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.17
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00

#[test]
declaration scope Test_PLV2_Maximum9At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum9At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.18
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00

#[test]
declaration scope Test_PLV2_Maximum9Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum9Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.19
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00

#[test]
declaration scope Test_PLV2_Maximum10Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum10Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.18
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00

#[test]
declaration scope Test_PLV2_Maximum10At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum10At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.19
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Maximum10Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum10Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.20
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Maximum11Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum11Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.19
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.20
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00

#[test]
declaration scope Test_PLV2_Maximum11At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum11At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.20
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.20
  assertion result.applicable_coefficient = 0.20
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00

#[test]
declaration scope Test_PLV2_Maximum11Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum11Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.21
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.20
  assertion result.applicable_coefficient = 0.20
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00

#[test]
declaration scope Test_PLV2_Maximum12Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum12Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.20
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.20
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00

#[test]
declaration scope Test_PLV2_Maximum12At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum12At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.21
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00

#[test]
declaration scope Test_PLV2_Maximum12Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum12Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.22
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00

#[test]
declaration scope Test_PLV2_Maximum13Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum13Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.21
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00

#[test]
declaration scope Test_PLV2_Maximum13At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum13At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.22
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00

#[test]
declaration scope Test_PLV2_Maximum13Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum13Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00

#[test]
declaration scope Test_PLV2_Maximum14Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum14Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.22
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00

#[test]
declaration scope Test_PLV2_Maximum14At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum14At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00

#[test]
declaration scope Test_PLV2_Maximum14Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum14Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.24
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00

#[test]
declaration scope Test_PLV2_Maximum15Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum15Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.24
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00

#[test]
declaration scope Test_PLV2_Maximum15At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum15At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.24
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.24
  assertion result.applicable_coefficient = 0.24
  assertion result.objective_base = $2,880.00
  assertion result.minimum_base = $2,880.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,880.00
  assertion result.gross_tax = $864.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $864.00

#[test]
declaration scope Test_PLV2_Maximum15Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum15Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.25
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.24
  assertion result.applicable_coefficient = 0.24
  assertion result.objective_base = $2,880.00
  assertion result.minimum_base = $2,880.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,880.00
  assertion result.gross_tax = $864.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $864.00

#[test]
declaration scope Test_PLV2_Maximum16Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum16Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.24
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.25
  assertion result.applicable_coefficient = 0.24
  assertion result.objective_base = $2,880.00
  assertion result.minimum_base = $2,880.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,880.00
  assertion result.gross_tax = $864.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $864.00

#[test]
declaration scope Test_PLV2_Maximum16At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum16At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.25
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.25
  assertion result.applicable_coefficient = 0.25
  assertion result.objective_base = $3,000.00
  assertion result.minimum_base = $3,000.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,000.00
  assertion result.gross_tax = $900.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $900.00

#[test]
declaration scope Test_PLV2_Maximum16Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum16Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.26
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.25
  assertion result.applicable_coefficient = 0.25
  assertion result.objective_base = $3,000.00
  assertion result.minimum_base = $3,000.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,000.00
  assertion result.gross_tax = $900.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $900.00

#[test]
declaration scope Test_PLV2_Maximum17Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum17Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.29
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.30
  assertion result.applicable_coefficient = 0.29
  assertion result.objective_base = $3,480.00
  assertion result.minimum_base = $3,480.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,480.00
  assertion result.gross_tax = $1,044.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,044.00

#[test]
declaration scope Test_PLV2_Maximum17At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum17At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.30
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.30
  assertion result.applicable_coefficient = 0.30
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00

#[test]
declaration scope Test_PLV2_Maximum17Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum17Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.31
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.30
  assertion result.applicable_coefficient = 0.30
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00

#[test]
declaration scope Test_PLV2_Maximum18Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum18Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.34
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.34
  assertion result.objective_base = $4,080.00
  assertion result.minimum_base = $4,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,080.00
  assertion result.gross_tax = $1,224.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,224.00

#[test]
declaration scope Test_PLV2_Maximum18At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum18At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.35
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.35
  assertion result.objective_base = $4,200.00
  assertion result.minimum_base = $4,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,200.00
  assertion result.gross_tax = $1,260.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,260.00

#[test]
declaration scope Test_PLV2_Maximum18Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum18Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.36
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.35
  assertion result.objective_base = $4,200.00
  assertion result.minimum_base = $4,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,200.00
  assertion result.gross_tax = $1,260.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,260.00

#[test]
declaration scope Test_PLV2_Maximum19Below:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum19Below:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.39
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.40
  assertion result.applicable_coefficient = 0.39
  assertion result.objective_base = $4,680.00
  assertion result.minimum_base = $4,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,680.00
  assertion result.gross_tax = $1,404.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,404.00

#[test]
declaration scope Test_PLV2_Maximum19At:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum19At:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.40
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.40
  assertion result.applicable_coefficient = 0.40
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00

#[test]
declaration scope Test_PLV2_Maximum19Above:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Maximum19Above:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.40
  assertion result.applicable_coefficient = 0.40
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00

#[test]
declaration scope Test_PLV2_CadastralReduction0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_CadastralReduction0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_CadastralReduction1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_CadastralReduction1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.1499
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,530.18
  assertion result.minimum_base = $1,530.18
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,530.18
  assertion result.gross_tax = $459.05
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $459.05

#[test]
declaration scope Test_PLV2_CadastralReduction2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_CadastralReduction2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.15
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,530.00
  assertion result.minimum_base = $1,530.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,530.00
  assertion result.gross_tax = $459.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $459.00

#[test]
declaration scope Test_PLV2_RevaluationReduction0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationReduction0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content ($1,000)
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_RevaluationReduction1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationReduction1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content ($1,000)
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 0.5999
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $720.18
  assertion result.minimum_base = $720.18
  assertion result.real_method_applies = false
  assertion result.taxable_base = $720.18
  assertion result.gross_tax = $216.05
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $216.05

#[test]
declaration scope Test_PLV2_RevaluationReduction2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationReduction2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content ($1,000)
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 0.60
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $720.00
  assertion result.minimum_base = $720.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $720.00
  assertion result.gross_tax = $216.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $216.00

#[test]
declaration scope Test_PLV2_RevaluationYear0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationYear0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 0.50
  definition result.municipal_cadastral_reduction equals 15%
  definition result.previous_land_value equals Present content ($8,000)
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 60%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $765.00
  assertion result.minimum_base = $765.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $765.00
  assertion result.gross_tax = $229.50
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $229.50

#[test]
declaration scope Test_PLV2_RevaluationYear1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationYear1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 0.50
  definition result.municipal_cadastral_reduction equals 15%
  definition result.previous_land_value equals Present content ($8,000)
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 60%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $600.00
  assertion result.minimum_base = $600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $600.00
  assertion result.gross_tax = $180.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $180.00

#[test]
declaration scope Test_PLV2_RevaluationYear2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationYear2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 0.50
  definition result.municipal_cadastral_reduction equals 15%
  definition result.previous_land_value equals Present content ($8,000)
  definition result.revaluation_year equals 2
  definition result.revaluation_reduction equals 60%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $600.00
  assertion result.minimum_base = $600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $600.00
  assertion result.gross_tax = $180.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $180.00

#[test]
declaration scope Test_PLV2_RevaluationYear4:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationYear4:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 0.50
  definition result.municipal_cadastral_reduction equals 15%
  definition result.previous_land_value equals Present content ($8,000)
  definition result.revaluation_year equals 4
  definition result.revaluation_reduction equals 60%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $600.00
  assertion result.minimum_base = $600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $600.00
  assertion result.gross_tax = $180.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $180.00

#[test]
declaration scope Test_PLV2_RevaluationYear5:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationYear5:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 0.50
  definition result.municipal_cadastral_reduction equals 15%
  definition result.previous_land_value equals Present content ($8,000)
  definition result.revaluation_year equals 5
  definition result.revaluation_reduction equals 60%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $600.00
  assertion result.minimum_base = $600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $600.00
  assertion result.gross_tax = $180.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $180.00

#[test]
declaration scope Test_PLV2_RevaluationYear6:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationYear6:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 0.50
  definition result.municipal_cadastral_reduction equals 15%
  definition result.previous_land_value equals Present content ($8,000)
  definition result.revaluation_year equals 6
  definition result.revaluation_reduction equals 60%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $765.00
  assertion result.minimum_base = $765.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $765.00
  assertion result.gross_tax = $229.50
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $229.50

#[test]
declaration scope Test_PLV2_RevaluationLower:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationLower:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 15%
  definition result.previous_land_value equals Present content ($15,000)
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 50%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,530.00
  assertion result.minimum_base = $1,530.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,530.00
  assertion result.gross_tax = $459.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $459.00

#[test]
declaration scope Test_PLV2_RevaluationEqual:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationEqual:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content ($12,000)
  definition result.revaluation_year equals 5
  definition result.revaluation_reduction equals 50%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_RevaluationCompounded:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_RevaluationCompounded:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 0.5
  definition result.municipal_cadastral_reduction equals 15%
  definition result.previous_land_value equals Present content ($1,000)
  definition result.revaluation_year equals 2
  definition result.revaluation_reduction equals 20%
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $612.00
  assertion result.minimum_base = $612.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $612.00
  assertion result.gross_tax = $183.60
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $183.60

#[test]
declaration scope Test_PLV2_Zero:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Zero:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $0
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_PLV2_Cent:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Cent:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $0.01
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_PLV2_NoLiability:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_NoLiability:
  definition result.subject_to_iivtnu equals false
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content (10.0)
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_PLV2_NoProof:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_NoProof:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Present content (100.0)
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $100.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_NoElection:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_NoElection:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content (100.0)
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $100.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_LossWithoutProof:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_LossWithoutProof:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Present content (decimal of (-$0.01))
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Unavailable:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Unavailable:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Compare0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Compare0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content (100.0)
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $100.00
  assertion result.real_method_applies = true
  assertion result.taxable_base = $100.00
  assertion result.gross_tax = $30.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $30.00

#[test]
declaration scope Test_PLV2_Compare1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Compare1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content (1799.9999)
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = true
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Compare2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Compare2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content (1800.0)
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Compare3:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Compare3:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content (1800.0001)
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_MunicipalRate0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_MunicipalRate0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.0
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_PLV2_MunicipalRate1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_MunicipalRate1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.2999
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $539.82
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $539.82

#[test]
declaration scope Test_PLV2_MunicipalRate2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_MunicipalRate2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Bonus0:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Bonus0:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content (0.0)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Bonus1:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Bonus1:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content (0.9499)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $512.95
  assertion result.net_tax = $27.05

#[test]
declaration scope Test_PLV2_Bonus2:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Bonus2:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content (0.95)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $513.00
  assertion result.net_tax = $27.00

#[test]
declaration scope Test_PLV2_NoOrdinance:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_NoOrdinance:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_HomeRequired:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_HomeRequired:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals true
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content (0.95)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_ExcludedRelative:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_ExcludedRelative:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content (0.95)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_Sale:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_Sale:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content (0.95)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_LocalCondition:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_LocalCondition:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Present content (0.95)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00

#[test]
declaration scope Test_PLV2_HomeMet:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_HomeMet:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals true
  definition result.ordinance_requires_habitual_home equals true
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content (0.95)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $513.00
  assertion result.net_tax = $27.00

#[test]
declaration scope Test_PLV2_SingleRounding:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_PLV2_SingleRounding:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $0.11
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.30
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content (0.95)
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $0.02
  assertion result.minimum_base = $0.02
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.02
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

## Precondiciones · ADR 079 §1

Cada caso de rechazo se ejecuta por separado con `clerk run -s Reject_…` y debe fallar por aserción.

```catala
declaration scope Reject_PLV2_PreviousYear:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_PreviousYear:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_FollowingYear:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_FollowingYear:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2027-01-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_NegativeLand:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_NegativeLand:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals -$0.01
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_NegativePeriod:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_NegativePeriod:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals -1
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_ExcessShare:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_ExcessShare:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.01
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_ExcessLocal:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_ExcessLocal:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.1501
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_ExcessReduction:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_ExcessReduction:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.6001
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_MissingPrior:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_MissingPrior:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 0.5
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_ExcessRate:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_ExcessRate:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 0.3001
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent

declaration scope Reject_PLV2_ExcessBonus:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Reject_PLV2_ExcessBonus:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.50
  definition result.municipal_rate equals 30%
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Present content (0.9501)
```
