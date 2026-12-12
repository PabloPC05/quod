> Module Ss_contribution_quota

# W4-SS-02 — Tipos de cotización y cuota del Régimen General: aportación empresarial y obrera por contingencia

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-02`; artículos: LGSS 145, LGSS 146). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `928df821c231112ef35219787848b10432f2c127f45ee36ca35b588497447be4`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration SsSocialSecurityContingency:
  # Art. 145.1 y 308.1.b): contingencias y conceptos cuya cotización financia el sistema.
  -- CommonContingencies
  -- ProfessionalContingencies
  -- Unemployment
  -- WageGuaranteeFund
  -- VocationalTraining
  -- CessationOfActivity

declaration structure SsContingencyRate:
  # Art. 145.1 y 146: tipo de cotización único por contingencia, con la distribución entre la
  # aportación empresarial y la del trabajador que fija la Ley de Presupuestos Generales del
  # Estado; `applies_to_overtime_remuneration` recoge la salvedad del art. 147.2.e) in fine.
  data contingency content SsSocialSecurityContingency
  data employer_rate content decimal
  data employee_rate content decimal
  data applies_to_overtime_remuneration content boolean

declaration scope SsGeneralRegimeContributionQuota:
  # Art. 145.1: cuota resultante de aplicar a la base de cotización los tipos de la Ley de
  # Presupuestos Generales del Estado, separando la aportación empresarial de la del trabajador.
  input contribution_base content money
  input overtime_remuneration content money
  input contingency_rates content list of SsContingencyRate
  internal rate_base content money
  output employer_contribution content money
  output employee_contribution content money
  output total_contribution content money

declaration scope SsProfessionalContingenciesRateAdjustment:
  # Art. 146.3: la cuantía de los tipos de accidentes de trabajo y enfermedades profesionales puede
  # reducirse en las empresas que se distingan por el empleo de medios eficaces de prevención y
  # aumentarse en las que incumplan sus obligaciones, sin exceder del 10 por ciento, salvo el
  # reiterado incumplimiento, que puede llegar hasta el 20 por ciento.
  input tariff_rate content decimal
  input uses_effective_prevention_means content boolean
  input breaches_occupational_safety_obligations content boolean
  input repeated_breach content boolean
  internal adjustment_rate content decimal
  output adjusted_rate content decimal
```
