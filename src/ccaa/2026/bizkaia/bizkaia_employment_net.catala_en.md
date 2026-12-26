> Module Bizkaia_employment_net
> Using Fiscal_types

```catala-metadata
declaration scope BizkaiaEmploymentNetIncome:
  # Art. 21: neto = íntegro (art. 19) − gastos deducibles (art. 22) − bonificación (art. 23).
  input gross_employment_income content money
  # Art. 22.a): cotizaciones a la Seguridad Social y derechos pasivos.
  input social_security_contributions content money
  # Art. 22.b): aportaciones obligatorias a la organización política, con el límite del 25 por 100
  # de los rendimientos íntegros cuando el puesto sea la principal fuente de renta.
  input mandatory_political_organization_contributions content money
  input public_office_is_main_income_source content boolean
  # Art. 23.2: rentas no procedentes del trabajo computadas en la base imponible.
  input non_employment_income_in_tax_base content money
  # Art. 23.3.a) y b): discapacidad del trabajador activo y estado carencial de movilidad reducida.
  input disability_level content Fiscal_types.DisabilityLevel
  input reduced_mobility content boolean
  internal bonus_base content money
  internal bonus_percentage_increase content decimal
  output net_employment_income content money
  output employment_bonus content money
```

## Texto legal literal

Artículo 21. Rendimiento neto del trabajo.

El rendimiento neto del trabajo se determinará por la minoración de los rendimientos íntegros en el importe de los gastos deducibles y de la bonificación.

Artículo 22. Gastos deducibles.

Tendrán la consideración de gastos deducibles exclusivamente los siguientes:

a) Las cotizaciones a la Seguridad Social o a mutualidades generales obligatorias de funcionarios y las detracciones por derechos pasivos y cotizaciones a los colegios de huérfanos o instituciones similares, así como las cantidades que satisfagan los contribuyentes a las entidades o instituciones que, de conformidad con la normativa vigente, hayan asumido la prestación de determinadas contingencias correspondientes a la Seguridad Social.

b) Las cantidades aportadas obligatoriamente a su organización política por los cargos políticos de elección popular, así como por los cargos políticos de libre designación.

Estas cantidades tendrán como límite el 25 por 100 de los rendimientos íntegros obtenidos en el desempeño del citado puesto de trabajo, cuando éstos representen la principal fuente de renta del contribuyente.

Únicamente podrán aplicar lo previsto en esta letra aquellos contribuyentes incluidos en el modelo informativo a que se refiere la letra i) del artículo 116 de esta Norma Foral.

Artículo 23. Bonificación del rendimiento del trabajo.

1. La diferencia positiva entre el conjunto del rendimiento íntegro del trabajo y los gastos deducibles se bonificará en las siguientes cuantías:

a) Cuando la diferencia sea igual o inferior a 14.800 euros, se aplicará una bonificación de 8.000 euros.

b) Cuando la diferencia esté comprendida entre 14.800,01 y 23.000 euros, se aplicará una bonificación de 8.000 euros menos el resultado de multiplicar por 0,6098 la cuantía resultante de minorar la citada diferencia en 14.800,00 euros.

c) Cuando la diferencia sea superior a 23.000 euros, se aplicará una bonificación de 3.000 euros.

2. Cuando en la base imponible se computen rentas no procedentes del trabajo cuyo importe exceda de 7.500 euros, la cuantía de la bonificación será de 3.000 euros.

3. Las bonificaciones contempladas en los apartados anteriores se incrementarán:

a) En un 100 por 100 para aquellos trabajadores activos discapacitados con un grado de discapacidad igual o superior al 33 por 100 e inferior al 65 por 100.

b) En un 250 por ciento para aquellas personas trabajadoras activas discapacitadas con un grado de discapacidad igual o superior al 33 por ciento e inferior al 65 por ciento que se encuentren en estado carencial de movilidad reducida, entendiéndose por tal la obtención en el sub-baremo de Limitaciones en las Actividades de Movilidad (BLAM) del Real Decreto 888/2022, de 18 de octubre, por el que se establece el procedimiento para el reconocimiento, declaración y calificación del grado de discapacidad, de una limitación final de movilidad igual o superior al 25 por ciento, así como para aquellas personas trabajadoras activas discapacitadas con un grado de discapacidad igual o superior al 65 por ciento.

4. La aplicación de la bonificación prevista en este artículo no podrá dar lugar a un rendimiento neto del trabajo negativo.

## Formalización

```catala
scope BizkaiaEmploymentNetIncome:
  # Art. 22.b): el límite solo opera cuando el cargo es la principal fuente de renta.
  definition bonus_base equals
    (gross_employment_income -
      (Money.max of $0, social_security_contributions) -
      (if public_office_is_main_income_source
       then Money.min of (Money.max of $0, mandatory_political_organization_contributions),
         ((Money.max of $0, gross_employment_income) * 25%)
       else $0))
  definition bonus_percentage_increase equals
    if disability_level = AtLeast65 then 2.5
    else if disability_level = Between33And65 and reduced_mobility then 2.5
    else if disability_level = Between33And65 then 1.0
    else 0.0
  definition employment_bonus equals
    if bonus_base <= $0 then $0 else
      $1.00 * ((decimal of
        (if non_employment_income_in_tax_base > $7,500.00 then $3,000.00
         else if bonus_base <= $14,800.00 then $8,000.00
         else if bonus_base <= $23,000.00
           then Money.max of $0,
             ($8,000.00 - (($1.00 * ((decimal of bonus_base) - 14800.00)) * 0.6098))
         else $3,000.00)) * (1.0 + bonus_percentage_increase))
  definition net_employment_income equals
    if bonus_base < $0 then bonus_base
    else Money.max of $0, (bonus_base - employment_bonus)
```
