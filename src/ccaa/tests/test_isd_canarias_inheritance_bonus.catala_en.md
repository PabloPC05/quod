> Using Isd_canarias_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-CA-09 · Coder · ADR 083 · ISD 2026 · Canarias · Sucesiones · bonificación de la cuota

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA09_Negative.
declaration scope Reject_CA09_Negative:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation

scope Reject_CA09_Negative:
  definition result.reduced_taxable_base equals -$0.01
  definition result.accumulated_previous_taxable_bases equals $0.00

#[test]
declaration scope Test_CA09_Zero:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation

scope Test_CA09_Zero:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00

#[test]
declaration scope Test_CA09_Cent:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation

scope Test_CA09_Cent:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01

#[test]
declaration scope Test_CA09_Accumulation:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation

scope Test_CA09_Accumulation:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $2,000.00
  assertion result.theoretical_taxable_base = $3,000.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA09_NegativePrevious.
declaration scope Reject_CA09_NegativePrevious:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation

scope Reject_CA09_NegativePrevious:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals -$0.01

#[test]
declaration scope Test_CA09_ZeroDivisor:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_ZeroDivisor:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_CA09_ZeroCurrent:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_ZeroCurrent:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA09_InvalidTotal.
declaration scope Reject_CA09_InvalidTotal:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Reject_CA09_InvalidTotal:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA09_Mismatch.
declaration scope Reject_CA09_Mismatch:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Reject_CA09_Mismatch:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $99.99
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA09_NegativeGross.
declaration scope Reject_CA09_NegativeGross:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Reject_CA09_NegativeGross:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals -$0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0

#[test]
declaration scope Test_CA09_AboveGross:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_AboveGross:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $101.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_CA09_GroupI:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_GroupI:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_CA09_GroupII:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_GroupII:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_CA09_GroupIII:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_GroupIII:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_CA09_GroupIV:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_GroupIV:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_CA09_StateFirst:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_StateFirst:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $15.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_CA09_Exhausted:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_Exhausted:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $110.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_CA09_SingleRounding:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_SingleRounding:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $100.01
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $2.00
  definition result.state_tax_liability equals $103.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $34.34
  assertion result.regional_bonus_amount = $34.30
  assertion result.net_tax = $0.03

#[test]
declaration scope Test_CA09_ExactBonus:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_ExactBonus:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $50.12
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $2.00
  definition result.state_tax_liability equals $50.63
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $16.88
  assertion result.regional_bonus_amount = $16.86
  assertion result.net_tax = $0.02

#[test]
declaration scope Test_CA09_Partial:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_Partial:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $20.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 50%
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $49.95
  assertion result.net_tax = $30.05

#[test]
declaration scope Test_CA09_NoAccumulatedInsurance:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Test_CA09_NoAccumulatedInsurance:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 0%
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA09_ExcessFraction.
declaration scope Reject_CA09_ExcessFraction:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement

scope Reject_CA09_ExcessFraction:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.eligible_inheritance_share equals 100.01%

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA09_AccumulationWindowBefore:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation

scope Test_CA09_AccumulationWindowBefore:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals
    if |2026-06-30| <= (Date.add_round_down of |2022-06-29|, 4 year)
    then $250 else $0
  assertion result.theoretical_taxable_base = $1,000.00

#[test]
declaration scope Test_CA09_AccumulationWindowAt:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation

scope Test_CA09_AccumulationWindowAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals
    if |2026-06-30| <= (Date.add_round_down of |2022-06-30|, 4 year)
    then $250 else $0
  assertion result.theoretical_taxable_base = $1,250.00

#[test]
declaration scope Test_CA09_AccumulationWindowAfter:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation

scope Test_CA09_AccumulationWindowAfter:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals
    if |2026-06-30| <= (Date.add_round_down of |2022-07-01|, 4 year)
    then $250 else $0
  assertion result.theoretical_taxable_base = $1,250.00
```
