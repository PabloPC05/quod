> Using Lis_non_deductible_expense_reversal
> Using Lis_non_deductible_expenses
> Using Lis_non_deductible_expenses

# Tests (Coder) — W4-IS-11

```catala
#[test]
declaration scope Test_W4IS11_Empty_List:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Empty_List:
  definition result.reversals equals []
  assertion result.outcome.reversal_status = ReversalDetermined
  assertion result.outcome.amounts = Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
    -- non_integrated_reversal_amount: $0.00
    -- integrable_reversal_amount: $0.00 })

#[test]
declaration scope Test_W4IS11_Singleton_Nondeductible_Origin:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Singleton_Nondeductible_Origin:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
    -- reversal_amount: -$300.00
    -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties
    -- reversal_attribution: AttributionNotTraceable
    -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
      -- origin_expense_amount: $0.00
      -- origin_deducted_amount: $0.00
      -- origin_non_deducted_amount: $0.00
      -- origin_deduction_cap: $0.00
      -- already_reversed_deducted_amount: $0.00
      -- already_reversed_non_deducted_amount: $0.00
      -- origin_evidence: ReversalOriginDeterminedByExpenseClass } }]
  assertion result.outcome.reversal_status = ReversalDetermined
  assertion result.outcome.amounts = Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
    -- non_integrated_reversal_amount: -$300.00
    -- integrable_reversal_amount: $0.00 })

#[test]
declaration scope Test_W4IS11_Traceable_Nondeductible_Attribution:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Traceable_Nondeductible_Attribution:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
    -- reversal_amount: -$300.00
    -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
    -- reversal_attribution: AttributedToNonDeductedPart
    -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
      -- origin_expense_amount: $500.00
      -- origin_deducted_amount: $200.00
      -- origin_non_deducted_amount: $300.00
      -- origin_deduction_cap: $0.00
      -- already_reversed_deducted_amount: $0.00
      -- already_reversed_non_deducted_amount: $0.00
      -- origin_evidence: ReversalOriginEvidenced } }]
  assertion result.outcome.reversal_status = ReversalDetermined
  assertion result.outcome.amounts = Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
    -- non_integrated_reversal_amount: -$300.00
    -- integrable_reversal_amount: $0.00 })

#[test]
declaration scope Test_W4IS11_Fair_Value_Decrease_Exceeds_Origin_Cap:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Fair_Value_Decrease_Exceeds_Origin_Cap:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
    -- reversal_amount: -$50.00
    -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FairValueDecreases
    -- reversal_attribution: AttributedToDeductedPart
    -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
      -- origin_expense_amount: $500.00
      -- origin_deducted_amount: $200.00
      -- origin_non_deducted_amount: $300.00
      -- origin_deduction_cap: $100.00
      -- already_reversed_deducted_amount: $0.00
      -- already_reversed_non_deducted_amount: $0.00
      -- origin_evidence: ReversalOriginEvidenced } }]
  assertion result.outcome.reversal_status = ReversalBlockedByInconsistentAmounts
  assertion result.outcome.amounts = Absent

#[test]
declaration scope Test_W4IS11_Missing_Evidence:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Missing_Evidence:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
    -- reversal_amount: -$100.00
    -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
    -- reversal_attribution: AttributedToBothParts
    -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
      -- origin_expense_amount: $100.00
      -- origin_deducted_amount: $40.00
      -- origin_non_deducted_amount: $60.00
      -- origin_deduction_cap: $0.00
      -- already_reversed_deducted_amount: $0.00
      -- already_reversed_non_deducted_amount: $0.00
      -- origin_evidence: ReversalOriginNotAvailable } }]
  assertion result.outcome.reversal_status = ReversalBlockedByMissingOriginEvidence
  assertion result.outcome.amounts = Absent

#[test]
declaration scope Test_W4IS11_Untraceable_Attribution:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Untraceable_Attribution:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
    -- reversal_amount: -$100.00
    -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
    -- reversal_attribution: AttributionNotTraceable
    -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
      -- origin_expense_amount: $100.00
      -- origin_deducted_amount: $40.00
      -- origin_non_deducted_amount: $60.00
      -- origin_deduction_cap: $0.00
      -- already_reversed_deducted_amount: $0.00
      -- already_reversed_non_deducted_amount: $0.00
      -- origin_evidence: ReversalOriginEvidenced } }]
  assertion result.outcome.reversal_status = ReversalBlockedByUntraceableAttribution
  assertion result.outcome.amounts = Absent

#[test]
declaration scope Test_W4IS11_Inconsistent_Origin:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Inconsistent_Origin:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
    -- reversal_amount: -$100.00
    -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
    -- reversal_attribution: AttributedToBothParts
    -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
      -- origin_expense_amount: $100.00
      -- origin_deducted_amount: $60.00
      -- origin_non_deducted_amount: $60.00
      -- origin_deduction_cap: $0.00
      -- already_reversed_deducted_amount: $0.00
      -- already_reversed_non_deducted_amount: $0.00
      -- origin_evidence: ReversalOriginEvidenced } }]
  assertion result.outcome.reversal_status = ReversalBlockedByInconsistentAmounts
  assertion result.outcome.amounts = Absent

#[test]
declaration scope Test_W4IS11_Negative_Money:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Negative_Money:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
    -- reversal_amount: -$0.01
    -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties
    -- reversal_attribution: AttributionNotTraceable
    -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
      -- origin_expense_amount: $0.00
      -- origin_deducted_amount: $0.00
      -- origin_non_deducted_amount: $0.00
      -- origin_deduction_cap: $0.00
      -- already_reversed_deducted_amount: $0.00
      -- already_reversed_non_deducted_amount: $0.00
      -- origin_evidence: ReversalOriginDeterminedByExpenseClass } }]
  assertion result.outcome.reversal_status = ReversalDetermined
  assertion result.outcome.amounts = Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
    -- non_integrated_reversal_amount: -$0.01
    -- integrable_reversal_amount: $0.00 })

```
