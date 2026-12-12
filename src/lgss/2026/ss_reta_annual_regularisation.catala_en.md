> Module Ss_reta_annual_regularisation

> Using Ss_contribution_quota

> Using Ss_reta_contribution

# W4-SS-05 — RETA: bases definitivas y regularización anual de la cotización

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-05`; artículos: LGSS 308.1.c), reglas 3.ª a 5.ª, LGSS 308.1.c), regla 6.ª). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2acc8b804a3f37f2e2deba15f75a943bb2d7d29d9596ffab41b7c5001314b28b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope SsRetaDefinitiveContributionBase:
  # Art. 308.1.c) reglas 3.ª y 5.ª: bases mensuales definitivas que resultan de distribuir
  # proporcionalmente los rendimientos computables en el período a regularizar, y base mínima del
  # grupo 7 del Régimen General cuando no se presentó la declaración del IRPF o no se declararon
  # ingresos.
  input annual_net_computable_income content money
  input months_of_the_regularised_period content integer
  input applicable_bracket content Ss_reta_contribution.SsRetaBracket
  input income_tax_return_filed_with_declared_income content boolean
  input general_regime_group_7_minimum_base content money
  internal proportional_definitive_base content money
  output definitive_contribution_base content money
  output minimum_base_of_group_7_applied content boolean

declaration scope SsRetaAnnualRegularisation:
  # Art. 308.1.c) reglas 3.ª, 4.ª y 6.ª: diferencia entre la cotización provisional y la cuota
  # correspondiente a la base definitiva, con ingreso de la diferencia o devolución de oficio.
  input provisional_contribution_base content money
  input provisional_quota content money
  input definitive_contribution_base content money
  input contingency_rates content list of Ss_contribution_quota.SsContingencyRate
  input months_of_the_regularised_period content integer
  input provisional_quota_paid_in_the_voluntary_period content boolean
  internal definitive_monthly_quota content money
  internal definitive_total_quota content money
  output regularisation_difference content money
  output amount_due content money
  output refund_due content money
```
