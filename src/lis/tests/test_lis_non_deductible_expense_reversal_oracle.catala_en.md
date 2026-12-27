# Oracle ciego — W4-IS-11

Los casos del art. 11.5 se calculan con el reparto aprobado en ADR 078 §5 y ADR 039 §3.2. La reversión conserva su signo. La parte de origen que nunca se dedujo no se integra; la parte efectivamente deducida sí. No se usa el techo como importe deducido ni se prorratea sin evidencia. R1–R7, incluida la cota del saldo del gasto de origen, se aplican como condiciones de contrato.

> Using Lis_non_deductible_expense_reversal
> Using Lis_non_deductible_expenses

```catala
#[test]
declaration scope Test_W4IS11_EmptyReversalList_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_EmptyReversalList_Oracle:
  definition result.reversals equals []
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
        -- reversal_status: ReversalDetermined

        -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
          -- non_integrated_reversal_amount: $0.00

          -- integrable_reversal_amount: $0.00

        })

      }

#[test]
declaration scope Test_W4IS11_TotalReversal_TC1_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_TotalReversal_TC1_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$500.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToBothParts

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: -$300.00

        -- integrable_reversal_amount: -$200.00

      })

    }

#[test]
declaration scope Test_W4IS11_PartialReversalToDeductedPart_TC2_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_PartialReversalToDeductedPart_TC2_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$120.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToDeductedPart

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: $0.00

        -- integrable_reversal_amount: -$120.00

      })

    }

#[test]
declaration scope Test_W4IS11_PartialReversalToNonDeductedPart_TC3_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_PartialReversalToNonDeductedPart_TC3_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$120.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToNonDeductedPart

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: -$120.00

        -- integrable_reversal_amount: $0.00

      })

    }

#[test]
declaration scope Test_W4IS11_PartialReversalWithoutTrace_TC4_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_PartialReversalWithoutTrace_TC4_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$120.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributionNotTraceable

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalBlockedByUntraceableAttribution

      -- amounts: Absent

    }

#[test]
declaration scope Test_W4IS11_ReversalOfRemainingOriginAfterPriorReversal_TC5_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_ReversalOfRemainingOriginAfterPriorReversal_TC5_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$350.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToBothParts

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $150.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: -$300.00

        -- integrable_reversal_amount: -$50.00

      })

    }

#[test]
declaration scope Test_W4IS11_ReversalExceedsOrigin_TC6_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_ReversalExceedsOrigin_TC6_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$600.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToBothParts

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalBlockedByInconsistentAmounts

      -- amounts: Absent

    }

#[test]
declaration scope Test_W4IS11_MissingOriginEvidence_TC7_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_MissingOriginEvidence_TC7_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$500.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToBothParts

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginNotAvailable

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalBlockedByMissingOriginEvidence

      -- amounts: Absent

    }

#[test]
declaration scope Test_W4IS11_CustomerEntertainmentRefund_TC8_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_CustomerEntertainmentRefund_TC8_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$500.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities

        -- reversal_attribution: AttributedToBothParts

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: -$300.00

        -- integrable_reversal_amount: -$200.00

      })

    }

#[test]
declaration scope Test_W4IS11_SeveranceRefundAttributedToNonDeductedPart_TC9_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_SeveranceRefundAttributedToNonDeductedPart_TC9_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$120.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.ActsContraryToLegalOrder

        -- reversal_attribution: AttributedToNonDeductedPart

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $200.00

          -- origin_non_deducted_amount: $300.00

          -- origin_deduction_cap: $200.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: -$120.00

        -- integrable_reversal_amount: $0.00

      })

    }

#[test]
declaration scope Test_W4IS11_PriorValueIncreaseIsOnlyCap_TC10_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_PriorValueIncreaseIsOnlyCap_TC10_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$120.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FairValueDecreases

        -- reversal_attribution: AttributedToDeductedPart

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $500.00

          -- origin_deducted_amount: $120.00

          -- origin_non_deducted_amount: $380.00

          -- origin_deduction_cap: $500.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: $0.00

        -- integrable_reversal_amount: -$120.00

      })

    }

#[test]
declaration scope Test_W4IS11_Threshold_NegativeCent_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Threshold_NegativeCent_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$0.01

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToNonDeductedPart

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $1.00

          -- origin_deducted_amount: $0.00

          -- origin_non_deducted_amount: $1.00

          -- origin_deduction_cap: $0.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: -$0.01

        -- integrable_reversal_amount: $0.00

      })

    }

#[test]
declaration scope Test_W4IS11_Threshold_ZeroReversal_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Threshold_ZeroReversal_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: $0.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToNonDeductedPart

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $1.00

          -- origin_deducted_amount: $0.00

          -- origin_non_deducted_amount: $1.00

          -- origin_deduction_cap: $0.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalBlockedByInconsistentAmounts

      -- amounts: Absent

    }

#[test]
declaration scope Test_W4IS11_Threshold_PositiveCentWrongSign_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_Threshold_PositiveCentWrongSign_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: $0.01

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToNonDeductedPart

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $1.00

          -- origin_deducted_amount: $0.00

          -- origin_non_deducted_amount: $1.00

          -- origin_deduction_cap: $0.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginEvidenced

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalBlockedByInconsistentAmounts

      -- amounts: Absent

    }

#[test]
declaration scope Test_W4IS11_ClassDeterminesUnconditionalNonDeductibility_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_ClassDeterminesUnconditionalNonDeductibility_Oracle:
  definition result.reversals equals [Lis_non_deductible_expense_reversal.LisExpenseReversal {
        -- reversal_amount: -$50.00

        -- reversal_expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties

        -- reversal_attribution: AttributedToBothParts

        -- origin: Lis_non_deductible_expense_reversal.LisReversalOrigin {
          -- origin_expense_amount: $0.00

          -- origin_deducted_amount: $0.00

          -- origin_non_deducted_amount: $0.00

          -- origin_deduction_cap: $0.00

          -- already_reversed_deducted_amount: $0.00

          -- already_reversed_non_deducted_amount: $0.00

          -- origin_evidence: ReversalOriginDeterminedByExpenseClass

        }

      }]
  assertion result.outcome = Lis_non_deductible_expense_reversal.LisReversalOutcome {
      -- reversal_status: ReversalDetermined

      -- amounts: Present content (Lis_non_deductible_expense_reversal.LisReversalAmounts {
        -- non_integrated_reversal_amount: -$50.00

        -- integrable_reversal_amount: $0.00

      })

    }
```

```catala
#[test]
declaration scope Test_W4IS11_FairValueDecrease_OriginDeductedAmountAboveCap_Oracle:
  output result scope Lis_non_deductible_expense_reversal.LisNonDeductibleExpenseReversal

scope Test_W4IS11_FairValueDecrease_OriginDeductedAmountAboveCap_Oracle:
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
```
