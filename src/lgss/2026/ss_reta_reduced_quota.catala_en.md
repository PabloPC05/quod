> Module Ss_reta_reduced_quota

> Using Fiscal_types

> Using Fiscal_math

# W4-SS-06 — RETA: cuota reducida por inicio de actividad (tarifa plana) y sus períodos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-06`; artículos: LETA 38 ter, RDL 13/2022 DT 5.ª). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0d094da1f49007393d926fad15308fbd957144650998229d95213a4cb30c15e1`) al implementar el bloque `catala`.

La metadata no contiene hechos para la solicitud previa del segundo período, la baja ni la
renuncia. Por tanto, `reduced_quota_applies` debe llegar ya evaluado para esos hechos y ser `false`
desde la fecha en que el derecho se extingue o la renuncia surte efecto. La interfaz no permite
deducir esas fechas; ADR 068 delimita este contrato. Para el segundo período, «superasen» se lee
como comparación estricta: la igualdad exacta con el SMI no activa regularización (ADR 068).
Cuando el segundo período abarca dos años, el llamador debe definir
`prior_natural_year_income_below_interprofessional_wage` como `true` solo si el ingreso del año
previo fue estrictamente inferior a su SMI; la igualdad se representa con `false` (art. 38 ter.2,
ADR 068 §4).

```catala-metadata
declaration enumeration SsReducedQuotaPeriod:
  # Art. 38 ter.1, 2 y 10: período de disfrute de la cuota reducida aplicable a la fecha de
  # referencia.
  -- FirstPeriod
  -- SecondPeriod
  -- OutsideReducedQuotaPeriod

declaration scope SsRetaReducedQuotaEligibility:
  # Art. 38 ter, párrafo introductorio y apartados 3, 4 y 11: alta inicial o ausencia de alta en
  # los dos años inmediatamente anteriores, solicitud expresa en el alta, ausencia de alta durante
  # el período exigido y exclusiones de los familiares hasta el segundo grado y de los miembros de
  # institutos de vida consagrada.
  input initial_registration content boolean
  input years_since_previous_registration content integer
  input requested_at_registration content boolean
  input family_member_up_to_second_degree content boolean
  input member_of_consecrated_life_institute content boolean
  input previously_enjoyed_reductions content boolean
  internal required_absence_years content integer
  output reduced_quota_applies content boolean

declaration scope SsRetaReducedQuota:
  # Art. 38 ter.1, 2, 5, 6, 9 y 10: cuota reducida mensual, exención de la cotización por cese de
  # actividad y formación profesional, base de cotización a efectos de prestaciones y alcance de la
  # regularización del art. 308.1.c).
  input registration_effective_date content date
  input reference_date content date
  input reduced_quota_applies content boolean
  input severe_disability_gender_violence_or_terrorism_victim content boolean
  input annual_net_computable_income content money
  input annual_minimum_interprofessional_wage content money
  input prior_natural_year_income_below_interprofessional_wage content boolean
  input second_period_spans_two_natural_years content boolean
  input monthly_reduced_quota content money
  input monthly_reduced_quota_from_twenty_fifth_month content money
  input first_general_table_bracket_minimum_base content money
  input months_of_the_second_period_affected_by_reduction content integer
  internal months_since_registration content integer
  internal applicable_period content SsReducedQuotaPeriod
  internal income_below_interprofessional_wage content boolean
  output monthly_quota content money
  output cessation_of_activity_and_training_contribution_due content boolean
  output contribution_base_for_benefits content money
  output regularisation_applies content boolean
```

Texto literal copiado de `sources/aux/2026/BOE-A-2007-13409.md` y `sources/lgss_8_2015/2026/BOE-A-2022-12482.md`.

## Artículo 38 ter LETA y disposición transitoria quinta del RDL 13/2022

La cotización a la Seguridad Social de los trabajadores por cuenta propia o autónomos que causen alta inicial o que no hubieran estado en situación de alta en los dos años inmediatamente anteriores, a contar desde la fecha de efectos del alta, en el Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos, se efectuará de la siguiente forma:

1\. Con carácter general, se aplicará una cuota reducida por contingencias comunes y profesionales, a contar desde la fecha de efectos del alta y durante los doce meses naturales completos siguientes, quedando los trabajadores excepcionados de cotizar por cese de actividad y por formación profesional.

La cuantía anual de la cuota reducida se establecerá en la respectiva Ley de Presupuestos Generales del Estado y su distribución entre las referidas contingencias se determinará reglamentariamente.

2\. Transcurrido el período indicado en el apartado anterior, podrá también aplicarse una cuota reducida durante los siguientes doce meses naturales completos, respecto a aquellos trabajadores por cuenta propia cuyos rendimientos económicos netos anuales, en los términos del artículo 308.1.c) del texto refundido de la Ley General de la Seguridad Social, sean inferiores al salario mínimo interprofesional anual que corresponda a este período.

Cuando este segundo periodo abarque parte de dos años naturales, el requisito relativo a los rendimientos económicos se deberá cumplir en cada uno de ellos.

3\. La aplicación de las reducciones contempladas en este artículo deberá ser solicitada por los trabajadores en el momento de su alta en el Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos y, además, en su caso, antes del inicio del período a que se refiere el apartado 2.

Respecto al período señalado en el apartado 2, la solicitud deberá acompañarse de una declaración relativa a que los rendimientos económicos netos que se prevén obtener serán inferiores al salario mínimo interprofesional vigente durante los años naturales en que se aplique la cuota reducida.

Los trabajadores por cuenta propia que disfruten de las reducciones contempladas en este artículo podrán renunciar expresamente a su aplicación, con efectos a partir del día primero del mes siguiente al de la comunicación de la renuncia correspondiente.

4\. El derecho a las reducciones en la cotización a que se refiere este artículo se extinguirá cuando los trabajadores por cuenta propia causen baja en el Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos durante cualquiera de los períodos en que resulten aplicables.

El período de baja en el Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos, exigido en este artículo para tener derecho a las reducciones en la cotización en caso de reemprender una actividad por cuenta propia, será de tres años cuando los trabajadores autónomos hubieran disfrutado de dichas reducciones en su anterior período de alta en el citado régimen especial.

5\. Las cuantías de las prestaciones económicas a que puedan causar derecho los trabajadores por cuenta propia durante el período o los períodos en que se beneficien de la cuota reducida regulada en este artículo, se determinarán con arreglo al importe de la base mínima del tramo inferior de la tabla general de bases que resulte aplicable durante los mismos, contemplada en la regla 1.ª del artículo 308.1.a) del texto refundido de la Ley General de la Seguridad Social.

6\. La cuota reducida no será objeto de regularización, conforme a lo previsto en el artículo 308.1.c) del texto refundido de la Ley General de la Seguridad Social, durante el período previsto en el apartado 1.

Durante el período previsto en el apartado 2, la regularización no se llevará a efecto si en el año o años que abarque los rendimientos económicos netos de los trabajadores autónomos hubieran sido inferiores al salario mínimo interprofesional anual vigente en cada uno de esos años.

Si en el año o años que abarque el segundo período, los rendimientos económicos superasen el importe del salario mínimo interprofesional vigente en alguno de ellos, la cotización reducida en el año en que concurra esta circunstancia, será objeto de la regularización correspondiente. A tal efecto, de los rendimientos obtenidos durante el año en que se supere dicho importe, para la regularización se tomará en consideración la parte proporcional, de dichos rendimientos, correspondiente a los meses afectados por la reducción.

7\. Lo previsto en el presente artículo resultará de aplicación aun cuando los beneficiarios de las reducciones, una vez iniciada su actividad, empleen a trabajadores por cuenta ajena.

8\. Finalizado el periodo máximo de disfrute de las reducciones en la cotización contempladas en este artículo, procederá la cotización por todas las contingencias protegidas a partir del día primero del mes siguiente a aquel en que se produzca esa finalización.

9\. Lo dispuesto en los apartados anteriores será también de aplicación, cuando cumplan los requisitos en ellos establecidos, a los trabajadores por cuenta propia que queden incluidos en el grupo primero de cotización del Régimen Especial de la Seguridad Social de los Trabajadores del Mar, así como a los socios de sociedades de capital y de sociedades laborales y a los socios trabajadores de cooperativas de trabajo asociado que queden encuadrados en el Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos o en el Régimen Especial de la Seguridad Social de los Trabajadores del Mar, dentro del grupo primero de cotización.

10\. Cuando los trabajadores por cuenta propia o autónomos a que se refiere este artículo tengan un grado de discapacidad igual o superior al 33 por ciento, o sean víctimas de violencia de género o víctimas de terrorismo, los periodos de aplicación de la cuota reducida a que se refieren los apartados 1 y 2 serán, respectivamente, de 24 meses naturales completos y de 36 meses naturales completos.

11\. Las reducciones en la cotización previstas en este artículo no resultarán aplicables a los familiares de trabajadores autónomos por consanguinidad o afinidad hasta el segundo grado inclusive y, en su caso, por adopción, que se incorporen al Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos o, como trabajadores por cuenta propia, al grupo primero de cotización del Régimen Especial de la Seguridad Social de los Trabajadores del Mar, ni a los miembros de institutos de vida consagrada de la Iglesia Católica incluidos en el primero de dichos regímenes.

12\. Las reducciones de cuotas previstas en este artículo se financiarán con cargo a las aportaciones del Estado a los presupuestos de la Seguridad Social destinadas a financiar reducciones en la cotización.

Durante el periodo comprendido entre los años 2023 y 2025, la cuantía de la cuota reducida regulada en el artículo 38 ter de la Ley 20/2007, de 11 de julio, del Estatuto del trabajo autónomo, será de 80 euros mensuales.

```catala
scope SsRetaReducedQuotaEligibility:
  definition required_absence_years equals if previously_enjoyed_reductions then 3 else 2
  definition reduced_quota_applies equals
    (initial_registration or years_since_previous_registration >= required_absence_years)
    and requested_at_registration
    and not family_member_up_to_second_degree
    and not member_of_consecrated_life_institute

scope SsRetaReducedQuota:
  # Contract: `months_since_registration` counts complete natural months from the effective
  # registration date; for a mid-month registration the caller supplies `reference_date` on the
  # first day after the last complete calendar month to count (ADR 068 §5; art. 38 ter.1 LETA).
  definition months_since_registration equals
    ((Date.get_year of reference_date - Date.get_year of registration_effective_date) * 12)
    + Date.get_month of reference_date - Date.get_month of registration_effective_date
    - (if Date.get_day of reference_date < Date.get_day of registration_effective_date then 1 else 0)
  definition applicable_period equals
    if not reduced_quota_applies then OutsideReducedQuotaPeriod
    else if months_since_registration < (if severe_disability_gender_violence_or_terrorism_victim then 24 else 12) then FirstPeriod
    else if months_since_registration < (if severe_disability_gender_violence_or_terrorism_victim then 36 else 24) then SecondPeriod
    else OutsideReducedQuotaPeriod
  definition income_below_interprofessional_wage equals
    # `true` means prior-year income < SMI; equality and a higher income are false (ADR 068 §4).
    if second_period_spans_two_natural_years then prior_natural_year_income_below_interprofessional_wage and annual_net_computable_income < annual_minimum_interprofessional_wage
    else annual_net_computable_income < annual_minimum_interprofessional_wage
  definition monthly_quota equals
    if applicable_period = FirstPeriod then
      if months_since_registration >= 24 then monthly_reduced_quota_from_twenty_fifth_month else monthly_reduced_quota
    else if applicable_period = SecondPeriod and income_below_interprofessional_wage then
      if months_since_registration >= 24 then monthly_reduced_quota_from_twenty_fifth_month else monthly_reduced_quota
    else $0.00
  # Art. 38 ter.1 exempts cessation and training only during the first period. The second period
  # has no such exemption, and outside both periods all ordinary contributions are due.
  definition cessation_of_activity_and_training_contribution_due equals
    applicable_period = SecondPeriod or applicable_period = OutsideReducedQuotaPeriod
  definition contribution_base_for_benefits equals
    if applicable_period = OutsideReducedQuotaPeriod then $0.00 else Money.max of $0.00, first_general_table_bracket_minimum_base
  definition regularisation_applies equals
    applicable_period = SecondPeriod
    and (if second_period_spans_two_natural_years
         then (not prior_natural_year_income_below_interprofessional_wage
               or annual_net_computable_income > annual_minimum_interprofessional_wage)
         else annual_net_computable_income > annual_minimum_interprofessional_wage)
    and months_of_the_second_period_affected_by_reduction > 0
```
