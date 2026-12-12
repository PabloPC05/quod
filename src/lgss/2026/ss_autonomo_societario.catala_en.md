> Module Ss_autonomo_societario

# W4-SS-07 — Autónomo societario: control efectivo, rendimientos computables y base mínima del grupo 7

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-07`; artículos: LGSS 305.2.b), LGSS 308.1.c), regla 1.ª, párrafo quinto). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2cdb405dc982c6127a6dfc87ac2a4ddd39b6c07062bd52a3586eff678c2a646d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope SsCorporateAutonomoControlTest:
  # Art. 305.2.b): inclusión en el régimen especial de quien ejerce funciones de dirección y
  # gerencia o presta otros servicios a una sociedad de capital con control efectivo, directo o
  # indirecto, con la presunción de la mitad del capital, de la tercera parte o de la cuarta parte
  # cuando desempeña funciones de dirección y gerencia.
  input capital_share content decimal
  input performs_direction_and_management_functions content boolean
  input family_holds_at_least_half_of_the_capital content boolean
  input administration_proves_effective_control content boolean
  output compulsorily_included_in_reta content boolean

declaration scope SsCorporateAutonomoComputableIncome:
  # Art. 308.1.c) regla 1.ª, párrafo quinto: rendimientos íntegros derivados de la participación en
  # los fondos propios de la entidad (participación igual o superior al 33 por ciento del capital
  # social o, con la condición de administrador, igual o superior al 25 por ciento) y rendimientos
  # de trabajo derivados de su actividad en la entidad.
  input capital_share content decimal
  input is_director content boolean
  input equity_profit_distributions content money
  input work_income_from_the_entity content money
  internal participation_threshold_met content boolean
  output computable_income content money

declaration scope SsCorporateAutonomoContributionFloor:
  # Art. 308.1.a) regla 4.ª: base mínima de cotización del grupo 7 del Régimen General para los
  # autónomos de las letras b) y e) del art. 305.2, con el requisito de noventa días en alta en el
  # período a regularizar.
  input general_regime_group_7_minimum_base content money
  input days_registered_in_special_regime content integer
  input chosen_contribution_base content money
  output minimum_contribution_base content money
  output definitive_base_floored_at_group_7 content money
```
