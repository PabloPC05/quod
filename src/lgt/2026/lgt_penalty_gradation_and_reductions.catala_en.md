> Module Lgt_penalty_gradation_and_reductions
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-07 — Graduación de las sanciones y reducciones (arts. 187 y 188)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_sanciones.json`, ticket `W6-SAN-07`; artículos: LGT 187, LGT 188). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3a266077acc00553112c5f3fa5e422bb0cba8c0558e97881f515b99632a0a38d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LgtPenaltyGradation:
  # Art. 187.1 LGT: comisión repetida, perjuicio económico, incumplimiento sustancial de la
  # obligación de facturación y acuerdo o conformidad.
  input minimum_penalty_percentage content decimal
  input prior_sanction_within_four_years content boolean
  input prior_sanction_class content Lgt_penalty_common_rules.LgtInfringementClass
  input prior_infringement_same_nature content boolean
  input sanction_base content money
  input total_amount_that_should_have_been_paid content money
  input operations_subject_to_invoicing_duty_amount content money
  input invoicing_breach_affected_amount content money
  input administration_cannot_know_invoicing_amount content boolean
  input agreement_with_tax_administration content boolean
  input conformity_of_the_interested_party content boolean
  internal repetition_increase content decimal
  internal economic_damage_share content optional of decimal
  internal economic_damage_increase content decimal
  internal invoicing_breach_share content optional of decimal
  internal invoicing_increase content decimal
  output repetition_criterion_applies content boolean
  output economic_damage_percentage content optional of decimal
  output invoicing_breach_is_substantial content boolean
  output reduction_criterion_applies content boolean
  output graded_minimum_penalty_percentage content decimal

declaration scope LgtPenaltyReduction:
  # Art. 188.1 y 188.3 LGT: reducciones por actas con acuerdo, por conformidad y por pronto pago.
  input sanction_amount content money
  input agreement_with_tax_administration content boolean
  input conformity_of_the_interested_party content boolean
  input prompt_payment_without_appeal content boolean
  output first_reduction_percentage content decimal
  output amount_after_first_reduction content money
  output prompt_payment_reduction_percentage content decimal
  output reduced_sanction_amount content money
```
