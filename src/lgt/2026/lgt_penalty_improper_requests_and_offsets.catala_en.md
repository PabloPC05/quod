> Module Lgt_penalty_improper_requests_and_offsets
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-05 — Solicitud indebida de devoluciones y beneficios y partidas improcedentes (arts. 194 y 195)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_sanciones.json`, ticket `W6-SAN-05`; artículos: LGT 194, LGT 195). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f3d2be2a3061c0588d945c084f85bfdbeff10af0fffca01e6ec2845c04b79897`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LgtImproperItemKind:
  # Art. 195.2 LGT: partidas a compensar o deducir en la base, partidas a deducir en la cuota y
  # créditos tributarios aparentes.
  -- TaxableBaseOffsetOrDeductionItem
  -- TaxDueDeductionItem
  -- ApparentTaxCredit

declaration scope LgtPenaltyImproperRefundRequest:
  # Art. 194.1 LGT: solicitar indebidamente devoluciones sin haberlas obtenido.
  input improperly_requested_refund_amount content money
  input relevant_data_omitted_or_false_data_included content boolean
  input refund_actually_obtained content boolean
  output infringement_exists content boolean
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output penalty_percentage content decimal

declaration scope LgtPenaltyImproperBenefitRequest:
  # Art. 194.2 LGT: solicitar indebidamente beneficios o incentivos fiscales.
  input relevant_data_omitted_or_false_data_included content boolean
  input other_penalty_under_articles_191_192_195_or_194_one content boolean
  output infringement_exists content boolean
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output fixed_penalty_amount content money

declaration scope LgtPenaltyImproperItems:
  # Arts. 195.1 y 195.2 LGT: determinar o acreditar improcedentemente partidas y créditos aparentes.
  input improper_item_kind content LgtImproperItemKind
  input improperly_determined_or_credited_amount content money
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output penalty_percentage content decimal
  output later_penalties_deduction_applies content boolean
```
