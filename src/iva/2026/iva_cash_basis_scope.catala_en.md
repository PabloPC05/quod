> Module Iva_cash_basis_scope

# W4-IVR-08 — Régimen especial del criterio de caja: requisitos subjetivos, opción, exclusión y ámbito objetivo

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-08`; artículos: LIVA 163 decies, LIVA 163 undecies, LIVA 163 duodecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7dafe07e79c4c5d4019598c9d46cd96e136cebabd8bf73974b0071a19481fd3f`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaCashBasisExclusionCause:
  # Art. 163 decies y RIVA 61 nonies: causas de exclusión del criterio de caja.
  # `NoOptionForTheRegime` recoge las dos formas de no tener opción vigente del art. 163
  # undecies —no haber optado y haber renunciado—, de modo que `applicable` nunca es falso
  # con la lista vacía (ADR 027 §3).
  -- PriorYearOperationsVolumeExceeded
  -- CashCollectionsFromTheSameRecipientExceeded
  -- NoOptionForTheRegime

declaration scope IvaCashBasisApplicability:
  # Art. 163 decies y undecies; RIVA 61 septies a 61 nonies.
  input prior_year_operations_volume content money
  input activity_started_in_the_prior_year content boolean
  input activity_not_started_before_the_current_year content boolean
  input cash_collections_from_the_same_recipient content money
  input opted_for_the_regime content boolean
  input renounced_the_regime content boolean
  internal operations_volume_limit content money
  internal cash_collections_limit content money
  internal renunciation_minimum_years content integer
  output exclusion_causes content list of IvaCashBasisExclusionCause
  output applicable content boolean

declaration enumeration IvaCashBasisOperationExclusion:
  # Art. 163 duodecies.dos: operaciones excluidas del criterio de caja.
  -- OperationUnderAnotherSpecialRegime
  -- ExemptDeliveryOfGoodsUnderArticles21To25
  -- IntraCommunityAcquisition
  -- OperationWhereTheRecipientIsTheTaxablePerson
  -- ImportationOrOperationAssimilatedToAnImportation
  -- OperationUnderArticle9OneOrArticle12

declaration scope IvaCashBasisObjectiveScope:
  # Art. 163 duodecies: operaciones cubiertas por el régimen.
  input operation_performed_in_the_application_territory content boolean
  input operation_exclusion content optional of IvaCashBasisOperationExclusion
  output operation_covered_by_the_regime content boolean
```
