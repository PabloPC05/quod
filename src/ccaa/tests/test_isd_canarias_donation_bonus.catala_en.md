> Using Isd_canarias_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-CA-15 · Coder · ADR 083 · ISD 2026 · Canarias · Donaciones · documento e histórico

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA15_Negative.
declaration scope Reject_CA15_Negative:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation

scope Reject_CA15_Negative:
  definition result.reduced_taxable_base equals -$0.01
  definition result.accumulated_previous_taxable_bases equals $0.00

#[test]
declaration scope Test_CA15_Zero:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation

scope Test_CA15_Zero:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00

#[test]
declaration scope Test_CA15_Cent:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation

scope Test_CA15_Cent:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01

#[test]
declaration scope Test_CA15_Accumulation:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation

scope Test_CA15_Accumulation:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $2,000.00
  assertion result.theoretical_taxable_base = $3,000.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA15_NegativePrevious.
declaration scope Reject_CA15_NegativePrevious:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation

scope Reject_CA15_NegativePrevious:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals -$0.01

#[test]
declaration scope Test_CA15_ZeroDivisor:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_ZeroDivisor:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_CA15_ZeroCurrent:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_ZeroCurrent:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA15_InvalidTotal.
declaration scope Reject_CA15_InvalidTotal:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Reject_CA15_InvalidTotal:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA15_Mismatch.
declaration scope Reject_CA15_Mismatch:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Reject_CA15_Mismatch:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $99.99
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA15_NegativeGross.
declaration scope Reject_CA15_NegativeGross:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Reject_CA15_NegativeGross:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals -$0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent

#[test]
declaration scope Test_CA15_AboveGross:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_AboveGross:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $101.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_CA15_GroupI:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_GroupI:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_CA15_GroupII:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_GroupII:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_CA15_GroupIII:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_GroupIII:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_CA15_GroupIV:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_GroupIV:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_CA15_StateFirst:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_StateFirst:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $15.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $85.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_CA15_Exhausted:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_Exhausted:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $110.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_CA15_SingleRounding:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_SingleRounding:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $100.01
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $2.00
  definition result.state_tax_liability equals $103.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $34.34
  assertion result.regional_bonus_amount = $34.30
  assertion result.net_tax = $0.03

#[test]
declaration scope Test_CA15_ExactBonus:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_ExactBonus:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $50.12
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $2.00
  definition result.state_tax_liability equals $50.63
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $16.88
  assertion result.regional_bonus_amount = $16.86
  assertion result.net_tax = $0.02

#[test]
declaration scope Test_CA15_Private:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_Private:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals false
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_CA15_Insurance:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_Insurance:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals false
  definition result.insurance_taxed_as_gift equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_CA15_Previous20230629:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_Previous20230629:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-06-29|
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_CA15_Previous20230630:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_Previous20230630:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-06-30|
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_CA15_Previous20230701:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_Previous20230701:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-07-01|
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_CA15_Inheritance:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_Inheritance:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-06-30|
  definition result.intervening_inheritance_date equals Present content |2024-02-29|
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_CA15_EarlierInheritance:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_EarlierInheritance:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2025-06-30|
  definition result.intervening_inheritance_date equals Present content |2024-02-29|
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA15_Future.
declaration scope Reject_CA15_Future:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Reject_CA15_Future:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2026-07-01|
  definition result.intervening_inheritance_date equals Absent

#[test]
declaration scope Test_CA15_InsuranceStillRepeated:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement

scope Test_CA15_InsuranceStillRepeated:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals false
  definition result.insurance_taxed_as_gift equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2024-02-29|
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA15_AccumulationWindowBefore:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation

scope Test_CA15_AccumulationWindowBefore:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals
    if |2026-06-30| <= (Date.add_round_down of |2023-06-29|, 3 year)
    then $250 else $0
  assertion result.theoretical_taxable_base = $1,000.00

#[test]
declaration scope Test_CA15_AccumulationWindowAt:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation

scope Test_CA15_AccumulationWindowAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals
    if |2026-06-30| <= (Date.add_round_down of |2023-06-30|, 3 year)
    then $250 else $0
  assertion result.theoretical_taxable_base = $1,250.00

#[test]
declaration scope Test_CA15_AccumulationWindowAfter:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation

scope Test_CA15_AccumulationWindowAfter:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals
    if |2026-06-30| <= (Date.add_round_down of |2023-07-01|, 3 year)
    then $250 else $0
  assertion result.theoretical_taxable_base = $1,250.00
```
