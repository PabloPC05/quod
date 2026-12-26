> Module Navarre_care_deduction
> Using Fiscal_types

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, norma fijada `CCAA_NAVARRA` en `sources/MANIFEST.json`.


## Metadata congelada

```catala-metadata
declaration scope NavarreCareContributionsDeduction:
  # Art. 62.9.c): 75 por 100 de las cotizaciones a la Seguridad Social a cargo de la persona
  # empleadora de personas que trabajen en el hogar familiar.
  input employer_social_security_contributions content money
  # Art. 62.9.c).a’): descendientes menores de dieciséis años.
  input cared_person_completed_age content integer
  input cared_person_is_descendant content boolean
  # Art. 62.9.c).b’): personas que generen el mínimo familiar de las letras a’) o c’).
  input cared_person_gives_right_to_family_minimum content boolean
  # Art. 62.9.c), párrafo segundo: cuidado del propio sujeto pasivo desde 65 años o con
  # discapacidad igual o superior al 65 por 100.
  input taxpayer_completed_age content integer
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  internal care_rate content decimal
  output care_deduction content money
  output cared_person_qualifies content boolean
```

```catala
scope NavarreCareContributionsDeduction:
  definition cared_person_qualifies equals
    (cared_person_is_descendant and cared_person_completed_age < 16)
    or cared_person_gives_right_to_family_minimum
    or (taxpayer_completed_age >= 65)
    or (taxpayer_disability_level = AtLeast65)
  definition care_rate equals 75%
  definition care_deduction equals
    if cared_person_qualifies then
      $1.00 * (Decimal.max of 0.0, ((decimal of employer_social_security_contributions) * care_rate))
    else $0
```

## Texto legal literal


b) Sujetos pasivos con rentas entre 20.000,01 y 30.000 euros: el 40 por ciento menos el resultado de multiplicar por 50 la proporción que represente el exceso de rentas del sujeto pasivo sobre 20.000 euros, respecto de esta última cantidad.

El porcentaje que resulte se expresará redondeado con dos decimales.

3.º) Se asimilará a la convivencia con el sujeto pasivo, la dependencia económica de los descendientes respecto de aquel, salvo cuando resulte de aplicación lo dispuesto el artículo 59.3.

c’) Por cada descendiente soltero o cada ascendiente, cualquiera que sea su edad, que conviva con el sujeto pasivo, siempre que aquellos no tengan rentas anuales, excluidas las exentas, superiores al indicador público de renta de efectos múltiples (IPREM) en el periodo impositivo de que se trate, y acredite un grado de discapacidad igual o superior al 33 por ciento e inferior al 65 por ciento, además de las cuantías que procedan de acuerdo con las letras anteriores, 674 euros anuales. Esta cuantía será de 2.360 euros anuales cuando el grado de discapacidad acreditado sea igual o superior al 65 por ciento.

Si tales ascendientes forman parte de una unidad familiar, el límite de rentas previsto en el párrafo anterior será el doble del indicador público de renta de efectos múltiples (IPREM) para el conjunto de la unidad familiar.

A efectos de lo previsto en las letras b’) y c’) anteriores, aquellas personas vinculadas al sujeto pasivo por razón de tutela, acogimiento o curatela representativa en los términos establecidos en la legislación civil aplicable y que no sean ascendientes ni descendientes se asimilarán a los descendientes. También se asimilarán a los descendientes aquellas personas que, cumpliendo los requisitos establecidos en el artículo 50.1 del Decreto Foral 7/2009, de 19 de enero, por el que se aprueba el Reglamento de desarrollo parcial de la Ley Foral 15/2005, de 5 de diciembre, de Promoción, Atención y Protección a la Infancia y a la Adolescencia, convengan libremente la continuación de la convivencia con quienes les acogieron hasta su mayoría de edad o emancipación. Esta situación deberá ser acreditada por el departamento competente en materia de asuntos sociales. También se asimilarán a los descendientes aquellas personas cuya guarda y custodia esté atribuida al sujeto pasivo por resolución judicial, en situaciones diferentes a las anteriores.

Cuando dos o más sujetos pasivos tengan derecho a la aplicación de las deducciones por mínimos familiares, su importe, salvo el incremento establecido en la letra b’)2.º), se prorrateará entre ellos por partes iguales. Igualmente se procederá en relación con los descendientes en los supuestos de custodia compartida.

No obstante, cuando los sujetos pasivos tengan distinto grado de parentesco con el ascendiente o con el descendiente, la aplicación de la deducción por mínimo familiar corresponderá a los de grado más cercano, salvo que estos no tengan rentas superiores al indicador público de renta de efectos múltiples (IPREM), excluidas las exentas, en cuyo caso corresponderá a los del siguiente grado».

c) Por cuidado de descendientes, ascendientes, otros parientes y personas discapacitadas:

Será deducible el 75 por 100 de las cantidades satisfechas en el período impositivo por el sujeto pasivo por las cotizaciones a la Seguridad Social a cargo de la persona empleadora como consecuencia de contratos formalizados con personas que trabajen en el hogar familiar en el cuidado de:

a’) Descendientes menores de dieciséis años. A estos efectos los menores de dieciséis años vinculados al sujeto pasivo por razón de tutela o acogimiento en los términos establecidos en la legislación civil aplicable se asimilarán a los descendientes. También se asimilarán a los descendientes aquellas personas cuya guarda y custodia o curatela representativa esté atribuida al sujeto pasivo por resolución judicial, en situaciones diferentes a las anteriores.

b’) Aquellas por las que el sujeto pasivo tenga derecho a la aplicación de la deducción por mínimo familiar prevista en las letras a’) o c’) de la letra b) de este artículo, o a la aplicación de la deducción por familiares que tengan la consideración de persona asistida en los términos establecidos en la disposición transitoria decimotercera.

c’) Ascendientes por afinidad, hermanos y tíos que cumplan los requisitos que se establecen para los ascendientes en las letras a’) o c’) de la letra b) de este artículo.

También podrá aplicarse esta deducción en el supuesto de contratos formalizados para el cuidado del propio sujeto pasivo cuando su edad sea igual o superior a sesenta y cinco años o cuando acredite un grado de discapacidad igual o superior al 65 por 100.
