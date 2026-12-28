> Using Alava_settlement

# W2-VI-12 · Cuota líquida, arrastre de descendientes y cuota diferencial

ADR 081 · CCAA_ALAVA 78 · CCAA_ALAVA 94 bis · CCAA_ALAVA 95

```catala
#[test]
declaration scope Test_Alava_12_Zero_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Zero_Oracle:
  definition liability.gross_tax equals $0.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 0
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $0.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $0.00)

#[test]
declaration scope Test_Alava_12_DifferentialBelow_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_DifferentialBelow_Oracle:
  definition liability.gross_tax equals $100.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $100.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $100.01
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $100.01)
  assertion (settlement.differential_tax = (-$0.01))

#[test]
declaration scope Test_Alava_12_GrossBelow_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_GrossBelow_Oracle:
  definition liability.gross_tax equals -$0.01
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $0.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $0.00)

#[test]
declaration scope Test_Alava_12_LiquidBelow_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_LiquidBelow_Oracle:
  definition liability.gross_tax equals $99.99
  definition liability.descendants_deduction equals $100.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $100.00)
  assertion (liability.net_tax = $0.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $0.00)

#[test]
declaration scope Test_Alava_12_DifferentialAt_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_DifferentialAt_Oracle:
  definition liability.gross_tax equals $100.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $100.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $100.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $100.00)
  assertion (settlement.differential_tax = $0.00)

#[test]
declaration scope Test_Alava_12_GrossAt_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_GrossAt_Oracle:
  definition liability.gross_tax equals $0.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $0.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $0.00)

#[test]
declaration scope Test_Alava_12_LiquidAt_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_LiquidAt_Oracle:
  definition liability.gross_tax equals $100.00
  definition liability.descendants_deduction equals $100.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $100.00)
  assertion (liability.net_tax = $0.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $0.00)

#[test]
declaration scope Test_Alava_12_DifferentialAbove_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_DifferentialAbove_Oracle:
  definition liability.gross_tax equals $100.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $100.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $99.99
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $99.99)
  assertion (settlement.differential_tax = $0.01)

#[test]
declaration scope Test_Alava_12_GrossAbove_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_GrossAbove_Oracle:
  definition liability.gross_tax equals $0.01
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $0.01)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $0.01)

#[test]
declaration scope Test_Alava_12_LiquidAbove_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_LiquidAbove_Oracle:
  definition liability.gross_tax equals $100.01
  definition liability.descendants_deduction equals $100.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $100.00)
  assertion (liability.net_tax = $0.01)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $0.01)

#[test]
declaration scope Test_Alava_12_Age0_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Age0_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $200.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 0
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2021
      -- amount: $400.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $400.00)
  assertion (liability.total_deductions = $600.00)
  assertion (liability.net_tax = $400.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $400.00)

#[test]
declaration scope Test_Alava_12_Age35_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Age35_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $200.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2021
      -- amount: $400.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $400.00)
  assertion (liability.total_deductions = $600.00)
  assertion (liability.net_tax = $400.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $400.00)

#[test]
declaration scope Test_Alava_12_Age36_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Age36_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $200.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 36
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2021
      -- amount: $400.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $200.00)
  assertion (liability.net_tax = $800.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $800.00)

#[test]
declaration scope Test_Alava_12_Age37_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Age37_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $200.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 37
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2021
      -- amount: $400.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $200.00)
  assertion (liability.net_tax = $800.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $800.00)

#[test]
declaration scope Test_Alava_12_Origin2020_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Origin2020_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2020
      -- amount: $300.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $1,000.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $1,000.00)

#[test]
declaration scope Test_Alava_12_Origin2021_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Origin2021_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2021
      -- amount: $300.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $300.00)
  assertion (liability.total_deductions = $300.00)
  assertion (liability.net_tax = $700.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $700.00)

#[test]
declaration scope Test_Alava_12_Origin2022_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Origin2022_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2022
      -- amount: $300.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $300.00)
  assertion (liability.total_deductions = $300.00)
  assertion (liability.net_tax = $700.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $700.00)

#[test]
declaration scope Test_Alava_12_Origin2025_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Origin2025_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2025
      -- amount: $300.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $300.00)
  assertion (liability.total_deductions = $300.00)
  assertion (liability.net_tax = $700.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $700.00)

#[test]
declaration scope Test_Alava_12_Origin2026_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Origin2026_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2026
      -- amount: $300.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $1,000.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $1,000.00)

#[test]
declaration scope Test_Alava_12_Origin2027_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Origin2027_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2027
      -- amount: $300.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $0.00)
  assertion (liability.net_tax = $1,000.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $1,000.00)

#[test]
declaration scope Test_Alava_12_PriorFirst_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_PriorFirst_Oracle:
  definition liability.gross_tax equals $700.00
  definition liability.descendants_deduction equals $500.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $0.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2020
      -- amount: $200.00
    };
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2021
      -- amount: $300.00
    };
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2025
      -- amount: $300.00
    };
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2026
      -- amount: $100.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $600.00)
  assertion (liability.total_deductions = $1,100.00)
  assertion (liability.net_tax = $0.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $0.00)

#[test]
declaration scope Test_Alava_12_NegativeAmounts_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_NegativeAmounts_Oracle:
  definition liability.gross_tax equals $1,000.00
  definition liability.descendants_deduction equals $100.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals -$20.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2024
      -- amount: -$100.00
    }
  ]
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $100.00)
  assertion (liability.net_tax = $900.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals -$10.00
  definition settlement.payments_on_account equals $0.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $0.00)
  assertion (settlement.differential_tax = $900.00)

#[test]
declaration scope Test_Alava_12_Widow_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Widow_Oracle:
  definition liability.gross_tax equals $800.00
  definition liability.descendants_deduction equals $0.00
  definition liability.disability_or_dependency_deduction equals $0.00
  definition liability.age_deduction equals $0.00
  definition liability.widowhood_deduction equals $200.00
  definition liability.other_admissible_deductions equals $100.00
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $300.00)
  assertion (liability.net_tax = $500.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $0.00
  definition settlement.payments_on_account equals $600.00
  definition settlement.instalment_payments equals $0.00
  definition settlement.special_withholdings equals $0.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $0.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $0.00
  assertion (settlement.total_payments_on_account = $600.00)
  assertion (settlement.differential_tax = (-$100.00))

#[test]
declaration scope Test_Alava_12_Resident_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Resident_Oracle:
  definition liability.gross_tax equals $4,000.00
  definition liability.descendants_deduction equals $700.00
  definition liability.disability_or_dependency_deduction equals $1,000.00
  definition liability.age_deduction equals $393.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $407.00
  definition liability.taxpayer_age equals 67
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $2,500.00)
  assertion (liability.net_tax = $1,500.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $400.00
  definition settlement.payments_on_account equals $200.00
  definition settlement.instalment_payments equals $300.00
  definition settlement.special_withholdings equals $100.00
  definition settlement.acquired_residence_during_period equals false
  definition settlement.residence_change_withholdings_and_payments equals $500.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $250.00
  assertion (settlement.total_payments_on_account = $1,000.00)
  assertion (settlement.differential_tax = $500.00)

#[test]
declaration scope Test_Alava_12_Change_Oracle:
  liability scope Alava_settlement.AlavaTaxLiability
  settlement scope Alava_settlement.AlavaSettlement

scope Test_Alava_12_Change_Oracle:
  definition liability.gross_tax equals $4,000.00
  definition liability.descendants_deduction equals $700.00
  definition liability.disability_or_dependency_deduction equals $1,000.00
  definition liability.age_deduction equals $393.00
  definition liability.widowhood_deduction equals $0.00
  definition liability.other_admissible_deductions equals $407.00
  definition liability.taxpayer_age equals 67
  definition liability.pending_descendant_deductions equals []
  assertion (liability.eligible_prior_descendant_deduction = $0.00)
  assertion (liability.total_deductions = $2,500.00)
  assertion (liability.net_tax = $1,500.00)
  definition settlement.net_tax equals liability.net_tax
  definition settlement.withholdings equals $400.00
  definition settlement.payments_on_account equals $200.00
  definition settlement.instalment_payments equals $300.00
  definition settlement.special_withholdings equals $100.00
  definition settlement.acquired_residence_during_period equals true
  definition settlement.residence_change_withholdings_and_payments equals $500.00
  definition settlement.non_resident_tax_paid_on_residence_change equals $250.00
  assertion (settlement.total_payments_on_account = $1,750.00)
  assertion (settlement.differential_tax = (-$250.00))
```
