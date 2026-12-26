> Module Ss_reta_annual_regularisation

> Using Fiscal_types

> Using Fiscal_math

> Using Ss_contribution_quota

> Using Ss_reta_contribution

# W4-SS-05 — RETA: bases definitivas y regularización anual de la cotización

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-05`; artículos: LGSS 308.1.c), reglas 3.ª a 5.ª, LGSS 308.1.c), regla 6.ª). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2acc8b804a3f37f2e2deba15f75a943bb2d7d29d9596ffab41b7c5001314b28b`) al implementar el bloque `catala`.

La entrada `months_of_the_regularised_period` debe ser estrictamente positiva: las reglas 3.ª y
5.ª del art. 308.1.c) distribuyen rendimientos en un período existente. El llamador debe aportar
los meses naturales que forman ese período; cero o un valor negativo no describen un período
regularizable y se rechazan con una precondición ejecutable. En particular, el modelo no sustituye
el divisor por uno ni publica una base definitiva ficticia (ADR 001 §6).

La interfaz congelada de `SsRetaAnnualRegularisation` no recibe `applicable_bracket` ni sus bases
mínima y máxima. Por eso este scope calcula la diferencia de cuotas, pero no puede decidir por sí
solo el presupuesto de regularización de la regla 3.ª. El llamador solo debe aplicar sus salidas
cuando la base definitiva quede fuera de ese intervalo. La limitación y la necesidad de ampliar la
interfaz están arbitradas en ADR 068; `provisional_contribution_base` no sustituye a la base
definitiva en esa comparación.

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

Texto literal copiado de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md`.

## Artículo 308.1.c), reglas 3.ª a 5.ª

3.ª Una vez fijado el importe de los rendimientos, se distribuirá proporcionalmente en el período a regularizar y se determinarán las bases de cotización mensuales definitivas y se procederá a regularizar la cotización provisional mensual efectuada por cada persona trabajadora por cuenta propia o autónoma en el año anterior, en los términos que se establezcan reglamentariamente, siempre y cuando su base de cotización definitiva no esté comprendida entre la base de cotización mínima y la máxima correspondiente al tramo en el que estén comprendidos sus rendimientos.

4.ª Si la cotización provisional efectuada fuese inferior a la cuota correspondiente a la base mínima de cotización del tramo en el que estén comprendidos sus rendimientos, el trabajador por cuenta propia deberá ingresar la diferencia entre ambas cotizaciones hasta el último día del mes siguiente a aquel en que se le notifique el resultado de la regularización, sin aplicación de interés de demora ni recargo alguno de abonarse en ese plazo.

Si la cotización provisional efectuada fuese superior a la cuota correspondiente a la base máxima del tramo en el que estén comprendidos sus rendimientos, la Tesorería General de la Seguridad Social procederá a devolver de oficio la diferencia entre ambas cotizaciones, sin aplicación de interés alguno, antes del 30 de abril del ejercicio siguiente a aquel en que la correspondiente Administración tributaria haya comunicado los rendimientos computables a la Tesorería General de la Seguridad Social.

Sin perjuicio de lo indicado en los párrafos anteriores, determinada la base de cotización definitiva, las deudas generadas por las cuotas no ingresadas en período voluntario calculadas de acuerdo con las bases de cotización provisionales no serán objeto de devolución o modificación alguna. Con independencia de lo anterior, conforme a lo establecido en el primer párrafo si la base de cotización definitiva fuese superior al importe de la base de cotización provisional por la que se generó deuda, la diferencia deberá ser ingresada conforme a lo indicado en dicho primer párrafo.

En ningún caso serán objeto de devolución los recargos e intereses.

5.ª La base de cotización definitiva para aquellas personas trabajadoras por cuenta propia o autónomas que no hubiesen presentado la declaración del Impuesto de la Renta de las Personas Físicas ante la correspondiente Administración tributaria o que, habiéndola presentado, no hayan declarado ingresos a efectos de la determinación de los rendimientos netos cuando resulte de aplicación el régimen de estimación directa, será la base mínima de cotización para contingencias comunes para los trabajadores incluidos en el Régimen General de la Seguridad Social del grupo de cotización 7.

```catala
scope SsRetaDefinitiveContributionBase:
  #[error.message = "SsRetaDefinitiveContributionBase: months_of_the_regularised_period debe ser positivo (art. 308.1.c), reglas 3.ª y 5.ª; ADR 068)"]
  assertion months_of_the_regularised_period > 0
  definition proportional_definitive_base equals
    $1.00 * ((decimal of annual_net_computable_income) / (decimal of months_of_the_regularised_period))
  definition definitive_contribution_base equals
    if income_tax_return_filed_with_declared_income then
      Money.min of applicable_bracket.maximum_contribution_base,
        (Money.max of applicable_bracket.minimum_contribution_base, proportional_definitive_base)
    else general_regime_group_7_minimum_base
  definition minimum_base_of_group_7_applied equals not income_tax_return_filed_with_declared_income

scope SsRetaAnnualRegularisation:
  #[error.message = "SsRetaAnnualRegularisation: months_of_the_regularised_period debe ser positivo (art. 308.1.c), regla 3.ª; ADR 068)"]
  assertion months_of_the_regularised_period > 0
  definition definitive_monthly_quota equals
    Money.sum of (map each rate among contingency_rates to
      $1.00 * ((rate.employer_rate + rate.employee_rate) * (decimal of definitive_contribution_base)))
  # La regularización anual conserva el producto de tipos, base y meses en decimal; convertir cada
  # cuota mensual a money antes de multiplicar por los meses puede acumular un céntimo de error.
  definition definitive_total_quota equals
    $1.00 * ((Decimal.sum of (map each rate among contingency_rates to
      (rate.employer_rate + rate.employee_rate) * (decimal of definitive_contribution_base)))
      * (decimal of months_of_the_regularised_period))
  definition regularisation_difference equals
    $1.00 * ((decimal of definitive_total_quota)
      - ((decimal of provisional_quota) * (decimal of months_of_the_regularised_period)))
  label no_amount_due_art_308_1_c_regla_4
  definition amount_due equals $0.00
  label positive_difference_due_art_308_1_c_regla_4
  exception no_amount_due_art_308_1_c_regla_4
  definition amount_due
  under condition regularisation_difference > $0.00
  consequence equals regularisation_difference

  label no_refund_due_art_308_1_c_regla_4
  definition refund_due equals $0.00
  label refund_of_voluntary_contributions_art_308_1_c_regla_4
  exception no_refund_due_art_308_1_c_regla_4
  definition refund_due
  under condition provisional_quota_paid_in_the_voluntary_period
    and regularisation_difference < $0.00
    and definitive_contribution_base < provisional_contribution_base
  consequence equals -regularisation_difference
```
