> Module Iva_base_modification
> Using Fiscal_types

# W4-IVA-03 — Modificación de la base imponible: reducciones, concurso, créditos incobrables, reglas de exclusión y base provisional (art. 80)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-03`; artículos: LIVA 80). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `abf5196a3b3d650669df7aaff1276bc4d52404927d4c355402781eb0b14f4e79`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaBaseReduction:
  # Art. 80.uno y 80.dos: reducciones por devolución de envases, descuentos
  # posteriores y operaciones dejadas sin efecto o con precio alterado.
  input taxable_base_before_reduction content money
  input returned_reusable_packaging_amount content money
  input post_operation_discounts_amount content money
  input operation_void_amount content money
  input price_altered_amount content money
  internal total_reduction content money
  output modified_taxable_base content money

declaration enumeration IvaInsolvencyConclusionGround:
  # Art. 80.tres, párrafo segundo: causas del art. 176.1, apartados 1.º, 4.º y
  # 5.º de la Ley Concursal, que no está fijada en sources/.
  -- Article176OneFirst
  -- Article176OneFourth
  -- Article176OneFifth
  -- OtherGround

declaration scope IvaInsolvencyBaseReduction:
  # Art. 80.tres: reducción por auto de declaración de concurso.
  input taxable_base_before_reduction content money
  input unpaid_repercutied_vat_amount content money
  input insolvency_order_date content date
  input accrual_date content date
  input insolvency_debtor_report_deadline_end_date content date
  input reduction_request_date content date
  input taxpayer_elects_reduction content boolean
  input insolvency_conclusion_ground content IvaInsolvencyConclusionGround
  internal two_month_period_end content date
  internal reduction_deadline content date
  output reduction_applies content boolean
  output modified_taxable_base content money
  output reinstatement_required content boolean

declaration enumeration IvaUncollectibleCreditTerm:
  # Art. 80.cuatro.A.1.ª, párrafo tercero: el plazo puede ser de seis meses o de
  # un año cuando el volumen de operaciones no excedió de 6.010.121,04 euros.
  -- SixMonths
  -- OneYear

declaration scope IvaUncollectibleCreditReduction:
  # Art. 80.cuatro: reducción proporcional por créditos total o parcialmente
  # incobrables.
  input taxable_base_before_reduction content money
  input repercutied_vat_amount content money
  input accrual_date content date
  input last_or_only_instalment_due_date content date
  input operation_is_deferred_price_with_period_over_one_year content boolean
  input annual_volume_of_operations_previous_year content money
  input uncollectible_term content IvaUncollectibleCreditTerm
  input unpaid_credit_amount content money
  input credit_recorded_in_required_ledgers content boolean
  input recipient_is_business_or_professional content boolean
  input taxable_base_of_operation_without_vat content money
  input collection_claimed_judicially_notarially_or_by_other_means content boolean
  input public_entity_certificate_provided content boolean
  input credit_owed_by_public_entity content boolean
  input cash_basis_regime_applies content boolean
  input cash_basis_accrual_date content date
  input reduction_request_date content date
  internal six_month_term_available content boolean
  internal term_start_date content date
  internal term_end_date content date
  internal modification_deadline content date
  internal uncollectibility_conditions_met content boolean
  internal uncollectible_share content decimal
  output uncollectible_credit_amount content money
  output reduction_applies content boolean
  output reduction_deadline content date
  output modified_taxable_base content money

declaration scope IvaBaseModificationExclusion:
  # Art. 80.cinco, reglas 1.ª a 4.ª: supuestos en que no procede la modificación.
  input taxable_base_before_modification content money
  input credit_has_real_guarantee content boolean
  input real_guaranteed_amount content money
  input credit_guaranteed_or_insured_by_entity content boolean
  input guaranteed_or_insured_amount content money
  input credit_between_linked_parties content boolean
  input credit_owed_or_guaranteed_by_public_entity content boolean
  input modification_under_article_80_four content boolean
  input recipient_established_in_application_territory_or_canaries_ceuta_melilla content boolean
  input insolvency_order_date content date
  input accrual_date content date
  internal prohibition_applies content boolean
  output base_modification_is_prohibited content boolean
  output modifiable_amount content money

declaration scope IvaTreasuryCreditOnModification:
  # Art. 80.cinco, regla 5.ª: crédito a favor de la Hacienda Pública por la
  # rectificación de las deducciones del destinatario.
  input repercutied_vat_amount content money
  input recipient_applied_deduction_amount content money
  internal non_deductible_quota_amount content money
  output treasury_credit_amount content money
  output recipient_is_also_debtor content boolean

declaration scope IvaProvisionalTaxableBase:
  # Art. 80.seis: contraprestación no conocida en el momento del devengo.
  input provisional_amount_determined_on_founded_criteria content money
  input final_amount content optional of money
  output taxable_base content money
  output taxable_base_is_provisional content boolean
```
