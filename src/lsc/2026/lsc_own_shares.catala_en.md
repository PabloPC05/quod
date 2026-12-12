> Module Lsc_own_shares
> Using Fiscal_types

# W4-LSC-07 — Autocartera: supuestos de la sociedad limitada, límite del veinte por ciento, plazo de la autorización y reserva indisponible

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, ticket `W4-LSC-07`; artículos: LSC 140, LSC 146, LSC 148). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `1013962e8f5fd69c125662a50a2ac31f2e07134d75c33b7ac3afe98f6c37ccc8`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LscOwnSharesAcquisitionCase:
  # Art. 140.1, letras a) a d): casos en que la sociedad de responsabilidad limitada puede
  # adquirir sus propias participaciones o las participaciones o acciones de su sociedad
  # dominante.
  -- UniversalPatrimonyGratuitousTitleOrJudicialAward
  -- CapitalReductionAgreementExecution
  -- AcquisitionUnderArticle109_3
  -- AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves

declaration scope LscLimitedLiabilityOwnSharesAcquisition:
  # Art. 140.1 y 140.2: fuera de los casos del precepto la adquisición es nula de pleno derecho;
  # la letra d) exige además autorización de la junta, cargo a beneficios o reservas de libre
  # disposición y que la adquisición tenga por objeto participaciones de un socio separado o
  # excluido, afectadas por una cláusula restrictiva de la transmisión o adquiridas mortis causa.
  input acquisition_case content LscOwnSharesAcquisitionCase
  input authorised_by_general_meeting content boolean
  input charged_to_profits_or_freely_disposable_reserves content boolean
  input separated_excluded_or_restricted_shareholding content boolean
  internal case_requirements_met content boolean
  output acquisition_permitted content boolean
  output acquisition_null content boolean

declaration scope LscPublicLimitedOwnSharesLimit:
  # Art. 146.1.b), párrafo segundo, y 146.2: el patrimonio neto, tal como lo define el precepto,
  # no puede resultar inferior al capital social más las reservas legal o estatutariamente
  # indisponibles, y el valor nominal de las acciones propias, sumado al de las que ya posea la
  # sociedad y su grupo, no puede ser superior al veinte por ciento.
  input equity_recognised_in_annual_accounts content money
  input profit_directly_recognised_in_equity content money
  input uncalled_subscribed_capital content money
  input nominal_and_share_premium_recorded_as_liability content money
  input share_capital content money
  input legal_and_statutory_indisposable_reserves content money
  input acquired_own_shares_nominal_value content money
  input prior_own_shares_nominal_value content money
  input group_own_shares_nominal_value content money
  internal own_shares_percentage content decimal
  internal net_assets_condition_met content boolean
  output net_assets_for_acquisition content money
  output own_shares_nominal_limit content money
  output net_assets_condition_met_for_acquisition content boolean
  output own_shares_acquisition_permitted content boolean

declaration scope LscOwnSharesAuthorisationDuration:
  # Art. 146.1.a): la autorización de la junta general debe fijar la duración y esta no podrá
  # exceder de cinco años.
  input authorisation_date content date
  input acquisition_date content date
  output authorisation_end_date content date
  output acquisition_within_authorisation content boolean

declaration scope LscOwnSharesIndisposableReserve:
  # Art. 148.c): se establecerá en el patrimonio neto una reserva indisponible equivalente al
  # importe de las participaciones o acciones de la sociedad dominante computado en el activo,
  # que se mantiene en tanto no sean enajenadas.
  input parent_shares_amount_in_assets content money
  input shares_still_held content boolean
  output indisposable_reserve_amount content money
```
