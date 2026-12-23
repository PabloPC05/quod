> Module Ss_reta_contribution

> Using Fiscal_types

> Using Fiscal_math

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

Texto literal copiado de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md`.

## Artículo 308.1.a) y b)

1.ª Las personas trabajadoras por cuenta propia o autónomas deberán elegir la base de cotización mensual que corresponda en función de su previsión del promedio mensual de sus rendimientos netos anuales dentro de la tabla general de bases fijada en la respectiva Ley de Presupuestos Generales del Estado.

2.ª Cuando prevean que el promedio mensual de sus rendimientos netos anuales pueda quedar por debajo del importe de aquellos que determinen la base mínima del tramo 1 de la tabla general establecida para cada ejercicio en este régimen especial, las personas trabajadoras por cuenta propia o autónomas deberán elegir una base de cotización mensual inferior a aquella, dentro de la tabla reducida de bases que se determinará al efecto, anualmente en la Ley de Presupuestos Generales del Estado.

3.ª Las personas trabajadoras por cuenta propia o autónomas deberán cambiar su base de cotización, en los términos que se determinen reglamentariamente, a fin de ajustar su cotización anual a las previsiones que vayan teniendo de sus rendimientos netos anuales, pudiendo optar a tal efecto por cualquiera de las bases de cotización comprendidas en las tablas a que se refieren las reglas 1.ª y 2.ª, excepto en los supuestos a que se refieren las reglas 4.ª y 5.ª

4.ª Los familiares de las personas trabajadoras por cuenta propia o autónomas incluidas en este régimen especial al amparo de lo establecido en el artículo 305.2.k), así como las personas trabajadoras por cuenta propia o autónomas incluidas en este régimen especial al amparo de lo establecido en las letras b) y e) del artículo 305.2 de esta ley no podrán elegir una base de cotización mensual inferior a aquella que determine la correspondiente Ley de Presupuestos Generales del Estado como base de cotización mínima para contingencias comunes para los trabajadores incluidos en el Régimen General de la Seguridad Social del grupo de cotización 7. A tal efecto, en el procedimiento de regularización a que se refiere el apartado c) del presente artículo, la base de cotización definitiva no podrá ser inferior a dicha base mínima.

Para la aplicación de esta base de cotización mínima bastará con haber figurado noventa días en alta en este régimen especial, en cualquiera de los supuestos contemplados en las referidas letras, durante el período a regularizar al que se refiere la letra c).

5.ª En los supuestos de alta de oficio en este régimen especial, durante el período comprendido entre la fecha del alta y el último día del mes natural inmediatamente anterior a la fecha de efectos del alta, así como durante el período comprendido entre el inicio de la actividad por cuenta propia y el mes en el que se solicite el alta, de formularse esta solicitud a partir del mes siguiente al del inicio de la actividad, la base de cotización mensual aplicable será la base mínima del tramo 1 de la tabla general a que se refiere la regla 1.ª, establecida en cada ejercicio, salvo que, en las altas de oficio efectuadas a propuesta de la Inspección de Trabajo y Seguridad Social, esta hubiese fijado expresamente otra base de cotización mensual superior. En los períodos indicados no resultará de aplicación el procedimiento de regularización a que se refiere el párrafo c) de este apartado 1.

b) La cotización mensual en este régimen especial se obtendrá mediante la aplicación, a la base de cotización determinada conforme al párrafo a), de los tipos de cotización que la Ley de Presupuestos Generales del Estado establezca cada año para financiar las contingencias comunes y profesionales de la Seguridad Social, la protección por cese de actividad y la formación profesional de las personas trabajadoras por cuenta propia o autónomas incluidas en el mismo.

```catala
# Precondición del llamador: ambas tablas contienen tramos ordenados, contiguos y no vacíos; la
# tabla seleccionada contiene el promedio mensual de entrada. El registro de ceros solo totaliza
# las reglas porque Catala exige una definición total y no representa una tabla legal vacía.
scope SsRetaContributionBracket:
  definition reduced_table_applies equals monthly_average_net_income < general_regime_minimum_contribution_base
  definition applicable_bracket equals
    if reduced_table_applies then
      let bracket_positions equals
        list of position among (List.sequence of 1, ((number of reduced_table_brackets) + 1)) such that
          (match (List.nth_element of reduced_table_brackets, position) with pattern
           -- Absent: false
           -- Present content bracket:
             monthly_average_net_income >= bracket.bracket_floor
             and (match bracket.bracket_ceiling with pattern
                  -- Absent: true
                  -- Present content ceiling: monthly_average_net_income <= ceiling)) in
      match (List.last_element of bracket_positions) with pattern
      -- Absent: SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $0.00 -- maximum_contribution_base: $0.00 }
      -- Present content position:
        match (List.nth_element of reduced_table_brackets, position) with pattern
        -- Absent: SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $0.00 -- maximum_contribution_base: $0.00 }
        -- Present content bracket: bracket
    else
      let bracket_positions equals
        list of position among (List.sequence of 1, ((number of general_table_brackets) + 1)) such that
          (match (List.nth_element of general_table_brackets, position) with pattern
           -- Absent: false
           -- Present content bracket:
             monthly_average_net_income >= bracket.bracket_floor
             and (match bracket.bracket_ceiling with pattern
                  -- Absent: true
                  -- Present content ceiling: monthly_average_net_income <= ceiling)) in
      match (List.last_element of bracket_positions) with pattern
      -- Absent: SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $0.00 -- maximum_contribution_base: $0.00 }
      -- Present content position:
        match (List.nth_element of general_table_brackets, position) with pattern
        -- Absent: SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $0.00 -- maximum_contribution_base: $0.00 }
        -- Present content bracket: bracket

scope SsRetaContributionBase:
  definition minimum_contribution_base equals
    if autonomous_worker_under_article_305_2_b_e_or_k and days_registered_in_special_regime >= 90 then general_regime_group_7_minimum_base else applicable_bracket.minimum_contribution_base
  definition maximum_contribution_base equals applicable_bracket.maximum_contribution_base
  definition contribution_base equals
    if ex_officio_registration then Money.max of first_general_table_bracket_minimum_base, chosen_contribution_base
    else Money.min of maximum_contribution_base, (Money.max of minimum_contribution_base, chosen_contribution_base)
  definition minimum_base_raised_to_group_7 equals
    autonomous_worker_under_article_305_2_b_e_or_k and days_registered_in_special_regime >= 90 and general_regime_group_7_minimum_base > applicable_bracket.minimum_contribution_base

scope SsRetaMonthlyQuota:
  definition monthly_quota_by_contingency equals
    map each rate among contingency_rates to
      Money.max of $0.00, (rate.employer_rate * contribution_base)
      + Money.max of $0.00, (rate.employee_rate * contribution_base)
  definition monthly_quota equals Money.sum of monthly_quota_by_contingency
```
