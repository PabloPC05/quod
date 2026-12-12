> Module Ss_general_regime_contribution_base

# W4-SS-01 — Base de cotización del Régimen General: remuneraciones computables, exclusiones y topes

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-01`; artículos: LGSS 147, LGSS 148). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5ac85c2e32155ba5e413e704b2821a0b3d96c118603c89af86dd8ed2f1ceec1d`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration SsContributionBaseExclusion:
  # Art. 147.2: conceptos que no se computan en la base de cotización del Régimen General.
  -- TravelExpensesWithPublicTransport
  -- TravelAndSubsistenceAllowances
  -- DeathTransferSuspensionAndDismissalCompensations
  -- SocialSecurityBenefitsAndTrainingAllowances
  -- Overtime

declaration structure SsExcludedRemuneration:
  # Art. 147.2: importe del concepto excluido y letra que lo excluye.
  data amount content money
  data exclusion_reason content SsContributionBaseExclusion

declaration scope SsGeneralRegimeComputableRemuneration:
  # Art. 147.1: remuneración total, cualquiera que sea su forma o denominación, tanto en metálico
  # como en especie, que con carácter mensual tenga derecho a percibir el trabajador «o la que
  # efectivamente perciba de ser esta superior», con el prorrateo a doce meses de las percepciones
  # de vencimiento superior al mensual; art. 147.2: minoración de los conceptos excluidos, con las
  # horas extraordinarias separadas para la cotización del art. 147.2.e) in fine.
  input entitled_monthly_remuneration content money
  input actually_received_monthly_remuneration content money
  input non_monthly_remunerations content list of money
  input excluded_remunerations content list of SsExcludedRemuneration
  internal monthly_remuneration content money
  internal prorated_non_monthly_remunerations content money
  internal exclusions_applied content money
  output monthly_computable_remuneration content money
  output overtime_remuneration content money

declaration scope SsGeneralRegimeMinimumContributionBase:
  # Art. 148.3 con art. 19.2: el tope mínimo de la base de cotización es la cuantía que fija la Ley
  # de Presupuestos Generales del Estado y, «salvo disposición expresa en contrario», el salario
  # mínimo interprofesional vigente incrementado en un sexto.
  input minimum_interprofessional_wage content money
  input minimum_base_fixed_by_the_budget_law content optional of money
  internal one_sixth_increase_factor content decimal
  internal wage_increased_by_one_sixth content money
  output minimum_contribution_base content money
  output budget_law_minimum_base_applies content boolean

declaration scope SsGeneralRegimeContributionBase:
  # Art. 148.1, 148.2 y 148.3: la base de cotización tiene como tope máximo el que fija la Ley de
  # Presupuestos Generales del Estado, único para todas las actividades y categorías profesionales
  # y aplicable también en pluriempleo, y como tope mínimo la cuantía del art. 19.2.
  input monthly_computable_remuneration content money
  input minimum_contribution_base content money
  input maximum_contribution_base content money
  internal base_after_minimum_cap content money
  output contribution_base content money
  output minimum_cap_applied content boolean
  output maximum_cap_applied content boolean

declaration scope SsGeneralRegimeVacationSettlement:
  # Art. 147.1, párrafos tercero y cuarto: vacaciones devengadas y no disfrutadas retribuidas a la
  # finalización de la relación laboral, liquidadas sin prorrateo alguno y con el tope máximo del
  # mes o meses afectados.
  input vacation_days content integer
  input daily_vacation_remuneration content money
  input affected_months content integer
  input maximum_contribution_base content money
  internal settlement_remuneration content money
  internal maximum_base_for_affected_months content money
  output complementary_settlement_base content money
```
