> Module Ss_reta_contribution

> Using Ss_contribution_quota

# W4-SS-04 — RETA: tramo de la tabla, base de cotización elegida y cuota mensual

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-04`; artículos: LGSS 308.1.a), LGSS 308.1.b)). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d74d039bdbf966361eb18dfa676fd7de706c5da5ef921acba9107857dd83e3ef`) al implementar el bloque `catala`.

```catala-metadata
declaration structure SsRetaBracket:
  # Art. 308.1, párrafo tercero, y 308.1.a) reglas 1.ª y 2.ª: tramo de la tabla general o reducida
  # que fija anualmente la Ley de Presupuestos Generales del Estado, con la base mínima y la base
  # máxima mensuales asignadas al tramo.
  data bracket_floor content money
  data bracket_ceiling content optional of money
  data minimum_contribution_base content money
  data maximum_contribution_base content money

declaration scope SsRetaContributionBracket:
  # Art. 308.1, párrafo tercero, y 308.1.a) reglas 1.ª y 2.ª: las dos tablas se dividen en tramos
  # consecutivos de rendimientos netos mensuales y el tramo 1 de la tabla general arranca en la base
  # mínima de cotización del Régimen General. Un promedio mensual negativo sigue siendo un
  # rendimiento computable (regla 2.ª) y cae en el primer tramo de la tabla reducida
  # (ADR 028 §3.2).
  input monthly_average_net_income content money
  input general_table_brackets content list of SsRetaBracket
  input reduced_table_brackets content list of SsRetaBracket
  input general_regime_minimum_contribution_base content money
  output reduced_table_applies content boolean
  output applicable_bracket content SsRetaBracket

declaration scope SsRetaContributionBase:
  # Art. 308.1.a) reglas 1.ª a 5.ª: base de cotización mensual elegida dentro de la base mínima y la
  # base máxima de su tramo, con la base mínima del grupo 7 del Régimen General para las letras b),
  # e) y k) del art. 305.2 y la base mínima del tramo 1 en las altas de oficio. En los períodos
  # de la regla 5.ª la base elegida no opera —la regla 3.ª excluye la opción—:
  # `chosen_contribution_base` lleva ahí la base que la Inspección de Trabajo y Seguridad Social
  # haya fijado expresamente, que el precepto exige superior, y sin ella la base es la mínima
  # del tramo 1 (ADR 028 §3.1).
  input chosen_contribution_base content money
  input applicable_bracket content SsRetaBracket
  input general_regime_group_7_minimum_base content money
  input first_general_table_bracket_minimum_base content money
  input autonomous_worker_under_article_305_2_b_e_or_k content boolean
  input days_registered_in_special_regime content integer
  input ex_officio_registration content boolean
  internal minimum_contribution_base content money
  internal maximum_contribution_base content money
  output contribution_base content money
  output minimum_base_raised_to_group_7 content boolean

declaration scope SsRetaMonthlyQuota:
  # Art. 308.1.b): cuota mensual obtenida aplicando a la base de cotización los tipos que la Ley de
  # Presupuestos Generales del Estado fija para las contingencias comunes y profesionales, la
  # protección por cese de actividad y la formación profesional.
  input contribution_base content money
  input contingency_rates content list of Ss_contribution_quota.SsContingencyRate
  output monthly_quota content money
  output monthly_quota_by_contingency content list of money
```
