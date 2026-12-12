> Module Lgt_penalty_common_rules
> Using Fiscal_types

# W6-SAN-02 — Calificación de las infracciones: clases, ocultación, medios fraudulentos y base de la sanción (art. 184)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_sanciones.json`, ticket `W6-SAN-02`; artículos: LGT 184). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6dbf89931cb116dc6993f822ed295776b0cac40923c723c7bad46d9750d38068`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LgtInfringementClass:
  # Arts. 183.2 y 184.1 LGT: clases de infracción tributaria.
  -- Minor
  -- Serious
  -- VerySerious

declaration scope LgtPenaltyBaseApplication:
  # Art. 184.1, párrafo segundo LGT: calificación unitaria y multa proporcional sobre la totalidad
  # de la base de la sanción, salvo en el supuesto del art. 191.6.
  input sanction_base_amount content money
  input falls_under_article_191_six content boolean
  output sanction_base content money
  output unitary_classification content boolean
  output penalty_applies_over_whole_sanction_base content boolean

declaration scope LgtOcultation:
  # Art. 184.2 LGT: ocultación de datos, con la incidencia superior al 10 por ciento de la base.
  input declaration_not_filed_or_with_inexistent_or_false_data content boolean
  input operations_income_or_other_data_partially_omitted content boolean
  input debt_derived_from_ocultation content money
  input sanction_base content money
  internal hidden_debt_share content optional of decimal
  output ocultation_exists content boolean

declaration scope LgtFraudulentMeans:
  # Art. 184.3 LGT: anomalías sustanciales en la contabilidad, documentos falsos o falseados y
  # utilización de personas o entidades interpuestas.
  input absolute_failure_to_keep_accounting_or_books content boolean
  input separate_accountings_not_disclosing_true_position content boolean
  input incorrect_keeping_of_books content boolean
  input incorrect_bookkeeping_affected_amount content money
  input false_or_falsified_documents_used content boolean
  input false_documents_affected_amount content money
  input interposed_persons_used_to_conceal_identity content boolean
  input sanction_base content money
  internal incorrect_bookkeeping_share content optional of decimal
  internal false_documents_share content optional of decimal
  output substantial_accounting_anomaly content boolean
  output fraudulent_means_used content boolean
```
