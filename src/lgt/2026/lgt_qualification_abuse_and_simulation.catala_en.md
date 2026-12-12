> Module Lgt_qualification_abuse_and_simulation
> Using Fiscal_types

# W6-SAN-01 — Calificación (art. 13), conflicto en la aplicación de la norma (art. 15) y simulación (art. 16)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_sanciones.json`, ticket `W6-SAN-01`; artículos: LGT 13, LGT 15, LGT 16). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `86d276061d87911b58c88022293d4ab5eec57c79e67a10ded61f7f091dc74c85`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LgtTaxationRegime:
  # Art. 13: la obligación se exige con arreglo a la naturaleza jurídica del hecho, acto o negocio.
  -- DeclaredForm
  -- LegalNatureRequalification
  # Art. 15.3: se exige el tributo aplicando la norma de los actos o negocios usuales o propios.
  -- UsualOrProperActs
  # Art. 16.1: el hecho imponible gravado es el efectivamente realizado por las partes.
  -- ActuallyPerformedAct

declaration scope LgtQualification:
  # Art. 13 LGT: calificación; la forma o denominación de los interesados no altera la exigencia.
  input declared_form_differs_from_legal_nature content boolean
  input validity_defects_affecting_the_act content boolean
  output applicable_taxation_regime content LgtTaxationRegime
  output taxation_follows_legal_nature content boolean
  output declared_denomination_is_binding content boolean
  output validity_defects_are_disregarded content boolean

declaration scope LgtNormConflictApplication:
  # Art. 15.1 LGT: supuesto y circunstancias acumulativas del conflicto en la aplicación de la norma.
  input taxable_event_avoided_totally_or_partially content boolean
  input tax_base_or_tax_debt_reduced content boolean
  input acts_notoriously_artificial_or_improper content boolean
  input no_relevant_effects_distinct_from_tax_saving content boolean
  # Art. 15.2 LGT: informe previo favorable de la Comisión consultiva del art. 159.
  input advisory_committee_favourable_report content boolean
  internal conflict_requirements_met content boolean
  output conflict_in_norm_application_declared content boolean
  output applicable_taxation_regime content LgtTaxationRegime
  output tax_charged_under_usual_or_proper_acts content boolean
  output late_payment_interest_liquidated content boolean
  output penalty_requires_article_206_bis content boolean

declaration scope LgtSimulation:
  # Art. 16 LGT: simulación.
  input simulation_exists content boolean
  input actually_performed_act_covered_by_taxable_event content boolean
  output applicable_taxation_regime content LgtTaxationRegime
  output taxable_event_is_actually_performed_act content boolean
  output late_payment_interest_liquidated content boolean
  output penalty_proceeds content boolean
```
