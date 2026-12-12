> Module Navarre_capital_gains

# W2-NA-17 — Variaciones patrimoniales: concepto, importe y supuestos de no sujeción (arts. 39 y 40)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-17`; artículos: CCAA_NAVARRA 39, CCAA_NAVARRA 40). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d182212cb1615b8646935894d1f216c9b9f13761b5df41a7e635ca06d94816bb`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreCapitalGains:
  # Art. 39.1 y 39.2: alteraciones en la composición del patrimonio y supuestos en los que no
  # existe incremento.
  input alteration_arises_from_transmission content boolean
  input exceeds_award_in_community_dissolution content boolean
  input transmission_is_lucrative_inter_vivos_of_business content boolean
  # Art. 39.4.c) y 39.4.e): empresa familiar, con cinco años de ejercicio o de tenencia y
  # adquirentes que mantengan la participación cinco años.
  input transferor_exercised_activity_years content integer
  input participations_acquired_years_ago content integer
  input acquirer_maintenance_years content integer
  input acquirer_worked_in_company_years content integer
  input transferor_completed_age content integer
  input acquirer_family_participation_percentage content decimal
  # Art. 39.5.b): primera transmisión de vivienda habitual por mayores de 70 años, con el
  # límite de 300.000 euros.
  input property_is_primary_residence content money
  input transferor_severely_or_greatly_dependent content boolean
  input capital_gain_amount content money
  input prior_years_primary_residence_exemption_applied content boolean
  # Art. 39.5.d): transmisiones onerosas de escasa cuantía, 3.000 euros y 50 %.
  input aggregate_annual_onerous_transmissions content money
  input taxable_gain_amount content money
  # Art. 40: importe = valor de transmisión menos valor de adquisición.
  input transmission_value content money
  input acquisition_value content money
  internal exempt_gain content decimal
  internal gain_amount content decimal
  output capital_gain_or_loss_amount content money
  output exempt_capital_gain content money
  output capital_gain_or_loss_balance content money
```
