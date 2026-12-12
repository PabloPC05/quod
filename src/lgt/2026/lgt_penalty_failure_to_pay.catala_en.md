> Module Lgt_penalty_failure_to_pay
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-03 — Dejar de ingresar la deuda tributaria de una autoliquidación (art. 191)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_sanciones.json`, ticket `W6-SAN-03`; artículos: LGT 191). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3cbc91f75239703f79af7198b9b3f91a85347925b149a61d68566e58d893879b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LgtPenaltyFailureToPay:
  # Art. 191 LGT: dejar de ingresar la deuda tributaria que debiera resultar de una autoliquidación.
  input unpaid_amount content money
  input ocultation_exists content boolean
  input fraudulent_means_used content boolean
  input false_or_falsified_documents_used content boolean
  input incorrect_bookkeeping_incidence_share content decimal
  input withholdings_and_payments_on_account_not_paid content money
  input refund_improperly_obtained content money
  input total_amount_that_should_have_been_paid content money
  input self_regularisation_without_article_27_four_requirements content boolean
  input prior_requirement_for_same_concepts_and_periods content boolean
  internal withholdings_share content optional of decimal
  internal improper_refund_case content boolean
  internal sanction_base_amount content money
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output minimum_penalty_percentage content decimal
  output maximum_penalty_percentage content decimal
  output economic_damage_is_one_hundred_percent content boolean
  output article_193_penalty_excluded content boolean
```
