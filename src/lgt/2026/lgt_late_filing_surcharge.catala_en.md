> Module Lgt_late_filing_surcharge

# W6-LGT-02 — Recargos por declaración extemporánea sin requerimiento previo: escala del 1 por ciento mensual, 15 por ciento pasados 12 meses y reducción del 25 por ciento

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-02`; artículos: LGT 27). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7a7ebdf7daabe74587ff4331585bf91bb7cb8cd016a955154442205ae4996de1`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LgtLateFilingSurchargeApplicability:
  # Arts. 27.1 y 27.3: prestación accesoria por presentación fuera de plazo sin requerimiento
  # previo, y compatibilidad con los recargos del período ejecutivo.
  input prior_administrative_requirement content boolean
  input presented_after_statutory_deadline content boolean
  input paid_or_requested_deferral_at_presentation content boolean
  output late_filing_surcharge_applies content boolean
  output enforcement_period_surcharges_also_chargeable content boolean

declaration scope LgtLateFilingSurcharge:
  # Art. 27.2, párrafos primero a tercero: 1 por ciento más 1 por ciento por cada mes completo de
  # retraso y 15 por ciento una vez transcurridos 12 meses desde el término del plazo.
  input filing_deadline_date content date
  input presentation_date content date
  input complete_months_of_delay content integer
  input amount_to_be_paid content money
  internal twelve_months_elapsed content boolean
  internal monthly_surcharge_percentage content decimal
  output surcharge_percentage content decimal
  output late_filing_surcharge content money
  output interest_excluded_by_surcharge content boolean

declaration scope LgtLateFilingSurchargeInterest:
  # Art. 27.2, párrafos tercero y cuarto: desde cuándo se exigen intereses de demora en la rama del
  # 15 por ciento y qué tramo no se exige en las liquidaciones derivadas de declaraciones
  # extemporáneas.
  input filing_deadline_date content date
  input liquidation_derived_from_late_declaration content boolean
  output late_filing_interest_start_date content date
  output interest_waived_from_presentation_to_voluntary_period_end content boolean

declaration scope LgtLateFilingSurchargeWaiver:
  # Art. 27.2, párrafos quinto a séptimo: no se exige el recargo si el obligado regulariza, en otros
  # períodos del mismo concepto impositivo, hechos o circunstancias idénticos a los regularizados por
  # la Administración y concurren las cuatro circunstancias de las letras a) a d).
  input administration_notice_date content date
  input presentation_date content date
  input full_acknowledgement_and_payment content boolean
  input rectification_or_appeal_filed content boolean
  input sanction_derived_from_administration_regularisation content boolean
  internal six_month_period_elapsed content boolean
  output surcharge_waiver_applies content boolean

declaration scope LgtLateFilingSurchargeReduction:
  # Art. 27.5: reducción del 25 por ciento condicionada al ingreso en los plazos del art. 62.2 o al
  # cumplimiento del aplazamiento o fraccionamiento garantizado con aval o seguro de caución.
  input surcharge_amount content money
  input surcharge_paid_within_voluntary_period content boolean
  input tax_debt_paid_within_voluntary_period content boolean
  input instalment_granted_with_guarantee content boolean
  internal reduction_applicable content boolean
  output surcharge_reduction_amount content money
  output reduced_surcharge_amount content money
  output reduction_requirements_met content boolean
```
