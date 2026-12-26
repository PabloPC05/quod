> Module Bizkaia_social_security_deductions
> Using Fiscal_types

# Norma Foral 13/2013 de Bizkaia — deducciones de los artículos 91 bis y 91 ter

Texto legal literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md`, norma fijada en `sources/MANIFEST.json`.

## `catala-metadata` congelada por el Planner

```catala-metadata
declaration scope BizkaiaPreferenceSocialPlanDeduction:
  # Art. 91 bis.1: 15 %, 20 % o 25 % según el peso del «conjunto de las aportaciones y
  # contribuciones empresariales realizadas» sobre el salario bruto anual total en la entidad
  # empleadora, con el 25 % también cuando la persona contribuyente es menor de 36 años a la fecha
  # de devengo del Impuesto.
  input contributions_and_employer_contributions content money
  input annual_gross_salary content money
  input taxpayer_age content integer
  # Art. 91 bis.2: «La base de deducción estará constituida por la suma de las aportaciones
  # realizadas por la persona contribuyente que deriven de la negociación colectiva y hayan
  # reducido la base imponible en los términos previstos en la presente Norma Foral»: es la base
  # sobre la que se aplica el porcentaje, nunca el conjunto de las aportaciones del apartado 1.
  input contributions_from_collective_bargaining_reducing_the_tax_base content money
  output preference_social_plan_deduction content money

declaration scope BizkaiaSelfEmployedEmploymentPlanDeduction:
  # Art. 91 ter: 10 %, o 15 % si el contribuyente es menor de 36 años o aporta a planes de
  # previsión preferentes de una EPSV; base = aportación que redujo la base imponible (art. 71.1.c).
  input contributions_reducing_the_tax_base content money
  input taxpayer_age content integer
  input contribution_to_preference_social_plan content boolean
  output self_employed_employment_plan_deduction content money
```

## Texto literal

Artículo 91 bis. Deducción por aportaciones a Planes de Previsión Social Preferentes integrados en Entidades de Previsión Social Voluntaria.

1. Las aportaciones realizadas por las personas contribuyentes a planes de previsión social preferentes integrados en Entidades de Previsión Social Voluntaria darán derecho a una deducción en la cuota íntegra del impuesto en las siguientes condiciones:

a) Cuando el conjunto de las aportaciones y contribuciones empresariales realizadas sean iguales o superiores al 3 por 100 e inferiores al 5 por 100 del salario bruto anual total en la entidad empleadora, el porcentaje de deducción será del 15 por 100.

b) Cuando el conjunto de las aportaciones y contribuciones empresariales realizadas sean iguales o superiores al 5 por 100 e inferiores al 8 por 100 del salario bruto anual total en la entidad empleadora, el porcentaje de deducción será del 20 por 100.

c) Cuando el conjunto de las aportaciones y contribuciones empresariales realizadas sean iguales o superiores al 8 por 100 del salario bruto anual total en la entidad empleadora o la persona contribuyente sea menor de 36 años a la fecha de devengo del Impuesto, el porcentaje de deducción será del 25 por 100.

2. La base de deducción estará constituida por la suma de las aportaciones realizadas por la persona contribuyente que deriven de la negociación colectiva y hayan reducido la base imponible en los términos previstos en la presente Norma Foral.

3. Las deducciones no aplicadas por insuficiencia de cuota íntegra podrán aplicarse en las declaraciones de los 5 períodos impositivos inmediatos y sucesivos.

Artículo 91 ter. Deducción por aportaciones a sistemas de previsión de empleo en los que las y los partícipes o socios y socias de número sean personas trabajadoras por cuenta propia o autónomas y por aportaciones a sistemas de previsión de empleo realizadas por personas trabajadoras por cuenta propia o autónomas que carezcan de trabajadoras y trabajadores a su cargo.

1. Las aportaciones realizadas por las personas contribuyentes a los sistemas de previsión social de empleo en los que las y los partícipes o socios y socias de número sean personas trabajadoras por cuenta propia o autónomas, incluidos los creados al amparo de la legislación de otros Estados miembros de la Unión Europea o del Espacio Económico Europeo, darán derecho a una deducción del 10 por 100 en la cuota íntegra del impuesto.

El porcentaje previsto en el párrafo anterior será del 15 por 100 cuando las aportaciones sean realizadas por personas contribuyentes con edad inferior a 36 años a la fecha de devengo del Impuesto o cuando las aportaciones sean realizadas a Planes de Previsión Preferentes integrados en Entidades de Previsión Social Voluntaria.

La deducción prevista en los párrafos anteriores será de aplicación, asimismo, cuando se trate de aportaciones a sistemas de previsión de empleo realizadas por personas trabajadoras por cuenta propia o autónomas que carezcan de trabajadoras y trabajadores a su cargo.

2. La base de deducción estará constituida por la suma de las aportaciones realizadas por la persona contribuyente que hayan reducido la base imponible en los términos previstos en el artículo 71.1. c) de la presente Norma Foral.

3. Las deducciones no aplicadas por insuficiencia de cuota íntegra podrán aplicarse en las declaraciones de los 5 períodos impositivos inmediatos y sucesivos.

CAPÍTULO VI TER DEDUCCIONES EN EL ÁMBITO DE LA MOVILIDAD SOSTENIBLE, LA EFICIENCIA Y LA TRANSICIÓN ENERGÉTICA.

## Formalización

```catala
scope BizkaiaPreferenceSocialPlanDeduction:
  # Los tramos se evalúan sobre el conjunto de aportaciones y contribuciones empresariales.
  definition preference_social_plan_deduction equals
    $1.00 * ((decimal of (Money.max of ($0, contributions_from_collective_bargaining_reducing_the_tax_base))) *
      (if taxpayer_age < 36 then 25%
       else if annual_gross_salary > $0 and (decimal of contributions_and_employer_contributions) / (decimal of annual_gross_salary) >= 8% then 25%
       else if annual_gross_salary > $0 and (decimal of contributions_and_employer_contributions) / (decimal of annual_gross_salary) >= 5% then 20%
       else if annual_gross_salary > $0 and (decimal of contributions_and_employer_contributions) / (decimal of annual_gross_salary) >= 3% then 15%
       else 0%))

scope BizkaiaSelfEmployedEmploymentPlanDeduction:
  # Art. 91 ter: 10 %, o 15 % para menores de 36 años o aportantes a un plan preferente.
  definition self_employed_employment_plan_deduction equals
    $1.00 * ((decimal of (Money.max of ($0, contributions_reducing_the_tax_base))) *
      (if taxpayer_age < 36 or contribution_to_preference_social_plan then 15% else 10%))
```
