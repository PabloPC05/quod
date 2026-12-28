> Using Alava_settlement

# W2-VI-12 · Cuota líquida, arrastre de descendientes y cuota diferencial · Coder

```catala
#[test]
declaration scope Test_VI12_gross__0_01:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_gross__0_01:
  definition result.gross_tax equals (-$0.01)
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 0
  definition result.pending_descendant_deductions equals []
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_VI12_differential__0_01:
  output result scope Alava_settlement.AlavaSettlement

scope Test_VI12_differential__0_01:
  definition result.net_tax equals $99.99
  definition result.withholdings equals $100.00
  definition result.payments_on_account equals $0.00
  definition result.instalment_payments equals $0.00
  definition result.special_withholdings equals $0.00
  definition result.acquired_residence_during_period equals false
  definition result.residence_change_withholdings_and_payments equals $0.00
  definition result.non_resident_tax_paid_on_residence_change equals $0.00
  assertion result.total_payments_on_account = $100.00
  assertion result.differential_tax = (-$0.01)
```

```catala
#[test]
declaration scope Test_VI12_gross_0:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_gross_0:
  definition result.gross_tax equals $0.00
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 0
  definition result.pending_descendant_deductions equals []
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_VI12_differential_0:
  output result scope Alava_settlement.AlavaSettlement

scope Test_VI12_differential_0:
  definition result.net_tax equals $100.00
  definition result.withholdings equals $100.00
  definition result.payments_on_account equals $0.00
  definition result.instalment_payments equals $0.00
  definition result.special_withholdings equals $0.00
  definition result.acquired_residence_during_period equals false
  definition result.residence_change_withholdings_and_payments equals $0.00
  definition result.non_resident_tax_paid_on_residence_change equals $0.00
  assertion result.total_payments_on_account = $100.00
  assertion result.differential_tax = $0.00
```

```catala
#[test]
declaration scope Test_VI12_gross_0_01:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_gross_0_01:
  definition result.gross_tax equals $0.01
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 0
  definition result.pending_descendant_deductions equals []
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $0.00
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_VI12_differential_0_01:
  output result scope Alava_settlement.AlavaSettlement

scope Test_VI12_differential_0_01:
  definition result.net_tax equals $100.01
  definition result.withholdings equals $100.00
  definition result.payments_on_account equals $0.00
  definition result.instalment_payments equals $0.00
  definition result.special_withholdings equals $0.00
  definition result.acquired_residence_during_period equals false
  definition result.residence_change_withholdings_and_payments equals $0.00
  definition result.non_resident_tax_paid_on_residence_change equals $0.00
  assertion result.total_payments_on_account = $100.00
  assertion result.differential_tax = $0.01
```

```catala
#[test]
declaration scope Test_VI12_age_0:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_age_0:
  definition result.gross_tax equals $1,000.00
  definition result.descendants_deduction equals $200.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 0
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2025
      -- amount: $300.00
    }]
  assertion result.eligible_prior_descendant_deduction = $300.00
  assertion result.total_deductions = $500.00
  assertion result.net_tax = $500.00
```

```catala
#[test]
declaration scope Test_VI12_age_35:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_age_35:
  definition result.gross_tax equals $1,000.00
  definition result.descendants_deduction equals $200.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 35
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2025
      -- amount: $300.00
    }]
  assertion result.eligible_prior_descendant_deduction = $300.00
  assertion result.total_deductions = $500.00
  assertion result.net_tax = $500.00
```

```catala
#[test]
declaration scope Test_VI12_age_36:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_age_36:
  definition result.gross_tax equals $1,000.00
  definition result.descendants_deduction equals $200.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 36
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2025
      -- amount: $300.00
    }]
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $200.00
  assertion result.net_tax = $800.00
```

```catala
#[test]
declaration scope Test_VI12_age_37:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_age_37:
  definition result.gross_tax equals $1,000.00
  definition result.descendants_deduction equals $200.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 37
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2025
      -- amount: $300.00
    }]
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $200.00
  assertion result.net_tax = $800.00
```

```catala
#[test]
declaration scope Test_VI12_pending_0:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_pending_0:
  definition result.gross_tax equals $500.00
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 35
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2026
      -- amount: $100.00
    }]
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $0.00
  assertion result.net_tax = $500.00
```

```catala
#[test]
declaration scope Test_VI12_pending_1:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_pending_1:
  definition result.gross_tax equals $500.00
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 35
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2025
      -- amount: $100.00
    }]
  assertion result.eligible_prior_descendant_deduction = $100.00
  assertion result.total_deductions = $100.00
  assertion result.net_tax = $400.00
```

```catala
#[test]
declaration scope Test_VI12_pending_4:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_pending_4:
  definition result.gross_tax equals $500.00
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 35
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2022
      -- amount: $100.00
    }]
  assertion result.eligible_prior_descendant_deduction = $100.00
  assertion result.total_deductions = $100.00
  assertion result.net_tax = $400.00
```

```catala
#[test]
declaration scope Test_VI12_pending_5:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_pending_5:
  definition result.gross_tax equals $500.00
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 35
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2021
      -- amount: $100.00
    }]
  assertion result.eligible_prior_descendant_deduction = $100.00
  assertion result.total_deductions = $100.00
  assertion result.net_tax = $400.00
```

```catala
#[test]
declaration scope Test_VI12_pending_6:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_pending_6:
  definition result.gross_tax equals $500.00
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 35
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2020
      -- amount: $100.00
    }]
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $0.00
  assertion result.net_tax = $500.00
```

```catala
#[test]
declaration scope Test_VI12_all_deductions:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_all_deductions:
  definition result.gross_tax equals $1,200.00
  definition result.descendants_deduction equals $600.00
  definition result.disability_or_dependency_deduction equals $100.00
  definition result.age_deduction equals (-$50.00)
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $200.00
  definition result.taxpayer_age equals 35
  definition result.pending_descendant_deductions equals
    [Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2020
      -- amount: $160.00
    };
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2021
      -- amount: $200.00
    };
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2024
      -- amount: (-$50.00)
    };
    Alava_settlement.AlavaPendingDescendantDeduction {
      -- origin_year: 2025
      -- amount: $300.00
    }]
  assertion result.eligible_prior_descendant_deduction = $500.00
  assertion result.total_deductions = $1,400.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_VI12_age_deduction:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_age_deduction:
  definition result.gross_tax equals $1,000.00
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $393.00
  definition result.widowhood_deduction equals $0.00
  definition result.other_admissible_deductions equals $100.00
  definition result.taxpayer_age equals 66
  definition result.pending_descendant_deductions equals []
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $493.00
  assertion result.net_tax = $507.00
```

```catala
#[test]
declaration scope Test_VI12_widowhood:
  output result scope Alava_settlement.AlavaTaxLiability

scope Test_VI12_widowhood:
  definition result.gross_tax equals $1,000.00
  definition result.descendants_deduction equals $0.00
  definition result.disability_or_dependency_deduction equals $0.00
  definition result.age_deduction equals $0.00
  definition result.widowhood_deduction equals $200.00
  definition result.other_admissible_deductions equals $0.00
  definition result.taxpayer_age equals 52
  definition result.pending_descendant_deductions equals []
  assertion result.eligible_prior_descendant_deduction = $0.00
  assertion result.total_deductions = $200.00
  assertion result.net_tax = $800.00
```

```catala
#[test]
declaration scope Test_VI12_residence_True:
  output result scope Alava_settlement.AlavaSettlement

scope Test_VI12_residence_True:
  definition result.net_tax equals $1,000.00
  definition result.withholdings equals $400.00
  definition result.payments_on_account equals $150.00
  definition result.instalment_payments equals $200.00
  definition result.special_withholdings equals $50.00
  definition result.acquired_residence_during_period equals true
  definition result.residence_change_withholdings_and_payments equals $100.00
  definition result.non_resident_tax_paid_on_residence_change equals $300.00
  assertion result.total_payments_on_account = $1,200.00
  assertion result.differential_tax = (-$200.00)
```

```catala
#[test]
declaration scope Test_VI12_residence_False:
  output result scope Alava_settlement.AlavaSettlement

scope Test_VI12_residence_False:
  definition result.net_tax equals $1,000.00
  definition result.withholdings equals $400.00
  definition result.payments_on_account equals $150.00
  definition result.instalment_payments equals $200.00
  definition result.special_withholdings equals $50.00
  definition result.acquired_residence_during_period equals false
  definition result.residence_change_withholdings_and_payments equals $100.00
  definition result.non_resident_tax_paid_on_residence_change equals $300.00
  assertion result.total_payments_on_account = $800.00
  assertion result.differential_tax = $200.00
```

```catala
#[test]
declaration scope Test_VI12_invalid_payments:
  output result scope Alava_settlement.AlavaSettlement

scope Test_VI12_invalid_payments:
  definition result.net_tax equals $180.00
  definition result.withholdings equals $100.00
  definition result.payments_on_account equals (-$50.00)
  definition result.instalment_payments equals (-$100.00)
  definition result.special_withholdings equals $0.00
  definition result.acquired_residence_during_period equals true
  definition result.residence_change_withholdings_and_payments equals $0.00
  definition result.non_resident_tax_paid_on_residence_change equals (-$100.00)
  assertion result.total_payments_on_account = $100.00
  assertion result.differential_tax = $80.00
```

```catala
#[test]
declaration scope Test_VI12_liability_to_settlement:
  output liability scope Alava_settlement.AlavaTaxLiability
  output result scope Alava_settlement.AlavaSettlement

scope Test_VI12_liability_to_settlement:
  definition liability.gross_tax equals $2,000
  definition liability.descendants_deduction equals $734.80
  definition liability.disability_or_dependency_deduction equals $0
  definition liability.age_deduction equals $0
  definition liability.widowhood_deduction equals $0
  definition liability.other_admissible_deductions equals $100
  definition liability.taxpayer_age equals 35
  definition liability.pending_descendant_deductions equals [
    Alava_settlement.AlavaPendingDescendantDeduction { -- origin_year: 2021 -- amount: $200 }
  ]
  definition result.net_tax equals liability.net_tax
  definition result.withholdings equals $1,000
  definition result.payments_on_account equals $0
  definition result.instalment_payments equals $0
  definition result.special_withholdings equals $0
  definition result.acquired_residence_during_period equals false
  definition result.residence_change_withholdings_and_payments equals $0
  definition result.non_resident_tax_paid_on_residence_change equals $0
  assertion liability.net_tax = $965.20
  assertion result.differential_tax = (-$34.80)
```
