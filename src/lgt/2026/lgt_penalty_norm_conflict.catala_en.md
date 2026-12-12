> Module Lgt_penalty_norm_conflict
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-06 — Infracción en supuestos de conflicto en la aplicación de la norma tributaria (art. 206 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_sanciones.json`, ticket `W6-SAN-06`; artículos: LGT 206 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `70d3b342d32e7652c9aa71da1146c881f25f7ff54105966025d1e92d09be9ed7`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LgtConflictPenaltySituation:
  # Art. 206 bis.1 LGT, letras a) a d).
  -- FailureToPay
  -- ImproperRefundObtained
  -- ImproperRefundRequested
  -- ImproperItemsDetermined

declaration scope LgtPenaltyNormConflict:
  # Art. 206 bis LGT: infracción en supuestos de conflicto en la aplicación de la norma tributaria.
  input regularisation_under_article_15 content boolean
  input situation content LgtConflictPenaltySituation
  input substantially_identical_case_to_administrative_criterion content boolean
  input administrative_criterion_published_before_filing_deadline content boolean
  input amount content money
  input improper_items_relate_to_taxable_base content boolean
  internal regularisation_requirements_met content boolean
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output penalty_percentage content decimal
  output incompatible_with_articles_191_193_194_195_penalties content boolean
  output article_188_reductions_apply content boolean
```
