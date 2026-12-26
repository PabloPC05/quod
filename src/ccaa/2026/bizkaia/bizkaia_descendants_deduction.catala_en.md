> Module Bizkaia_descendants_deduction
> Using Fiscal_types

```catala-metadata
declaration structure BizkaiaDescendant:
  # Art. 79: edad, convivencia, rentas y autoliquidación deciden el derecho; la posición da la
  # cuantía del apartado 1 y el menor de seis años el complemento del apartado 2.
  data age content integer
  data coexists_with_taxpayer content boolean
  data income_above_minimum_wage content boolean
  data files_own_tax_return content boolean
  data generates_disability_deduction content boolean
  data shares_family_unit_with_high_income content boolean
  # Art. 80: anualidades por alimentos satisfechas por decisión judicial en exclusiva.
  data alimony_paid content money
  data alimony_ordinal_amount content money

declaration scope BizkaiaDescendantsDeduction:
  input descendants content list of BizkaiaDescendant
  input minimum_wage content money
  # Art. 79.4: ascendientes del mismo grado con los que convive el descendiente.
  input ascendants_sharing_the_deduction content integer
  internal deductible_descendants content list of BizkaiaDescendant
  output descendant_ordinal_amount content money
  output descendants_deduction content money

declaration scope BizkaiaDescendantsAlimonyDeduction:
  # Art. 80: 15 % de las cantidades abonadas, con el límite por descendiente del 30 % de la
  # deducción del art. 79.1 que le corresponda.
  input descendants content list of BizkaiaDescendant
  output alimony_deduction content money
```

## Artículos 79, 80 y 84. Deducciones por descendientes y anualidades por alimentos

1. Por cada descendiente que conviva con el o la contribuyente se practicará la siguiente deducción:

- 682 euros anuales por el primero.

- 844 euros anuales por el segundo.

- 1.421 euros anuales por el tercero.

- 1.680 euros anuales por el cuarto.

- 2.195 euros anuales por el quinto y por cada uno de los sucesivos descendientes.

2. Por cada descendiente menor de seis años que conviva con el o la contribuyente, además de la deducción que corresponda conforme al apartado anterior, se practicará una deducción complementaria de 394 euros anuales.

3. No se practicará esta deducción por los descendientes que se encuentren en alguna de las siguientes circunstancias:

a) Que tengan más de treinta años, excepto cuando los descendientes originen el derecho a practicar la deducción contemplada en el artículo 82 de esta Norma Foral.

b) Que obtengan rentas anuales superiores al salario mínimo interprofesional, sin incluir las exentas, en el período impositivo de que se trate, o que formen parte de otra unidad familiar en la que cualquiera de sus miembros tenga rentas anuales, sin incluir las exentas, superiores al salario mínimo interprofesional en el período impositivo de que se trate.

c) Que presenten, o que estén obligados a presentar, autoliquidación por este Impuesto correspondiente al período impositivo de que se trate.

4. Cuando los descendientes convivan con varios ascendientes del mismo grado, la deducción se prorrateará y practicará por partes iguales por cada uno de los ascendientes.

Tratándose de descendientes que convivan con ascendientes con los que tengan distinto grado de parentesco, sólo tendrán derecho a esta deducción los ascendientes de grado más próximo, que la prorratearán y practicarán por partes iguales entre ellos. Si ninguno de los ascendientes obtiene rentas anuales, sin incluir las exentas, superiores al salario mínimo interprofesional en el período impositivo de que se trate, la deducción pasará a los ascendientes de grado más lejano.

5. En los supuestos en que, por decisión judicial se esté obligado al mantenimiento económico de los descendientes, la deducción se practicará en la autoliquidación del progenitor de quien dependa el mantenimiento económico del descendiente si tal carga es asumida exclusivamente por él, o se practicará por mitades en la autoliquidación de cada progenitor siempre que el mantenimiento económico del descendiente dependa de ambos. En los supuestos a que se refiere este apartado se estará a lo dispuesto por la autoridad judicial competente y deberá acreditarse la realidad y efectividad del referido mantenimiento económico.

6. A los efectos de este artículo, se asimilarán a los descendientes aquellas personas vinculadas a la persona contribuyente por razón de tutela o acogimiento formalizado ante la Entidad Pública con competencia en materia de protección de menores, o por ejercer respecto del mismo la curatela con facultades de representación.

Las y los contribuyentes que, por decisión judicial, satisfagan en exclusiva anualidades por alimentos a favor de sus descendientes hasta el segundo grado, tendrán derecho a la aplicación de una deducción del 15 por ciento de las cantidades abonadas por este concepto, con el límite, para cada descendiente, del 30 por ciento del importe que corresponda de la deducción establecida en el apartado 1 del artículo anterior.

1. La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de la aplicación de las deducciones previstas en este Capítulo se realizará atendiendo a la situación existente a la fecha de devengo del Impuesto.

Para el cómputo de dichas deducciones en ningún caso se efectuará el cálculo proporcional al número de días del año natural en que se hayan dado las circunstancias exigidas para la aplicación de las mismas.

2. No obstante lo dispuesto en el apartado anterior, cuando en el período impositivo haya fallecido la persona que genere el derecho a la deducción, la determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de la aplicación de las deducciones previstas en este Capítulo, se realizará atendiendo a la situación existente en la fecha de fallecimiento de dicha persona, sin que el importe de las deducciones se reduzca proporcionalmente hasta dicha fecha.

## Implementación

```catala
scope BizkaiaDescendantsDeduction:
  definition deductible_descendants equals
    (list of d among descendants such that
      d.coexists_with_taxpayer
      and (d.age <= 30 or d.generates_disability_deduction)
      and d.income_above_minimum_wage = false
      and d.shares_family_unit_with_high_income = false
      and d.files_own_tax_return = false)
  definition descendant_ordinal_amount equals
    if number of deductible_descendants = 0 then $0.00
    else if number of deductible_descendants = 1 then $682.00
    else if number of deductible_descendants = 2 then $844.00
    else if number of deductible_descendants = 3 then $1,421.00
    else if number of deductible_descendants = 4 then $1,680.00
    else $2,195.00
  definition descendants_deduction equals
    $1.00 * ((Decimal.sum of
      (map each position among
        (List.sequence of 1, ((number of deductible_descendants) + 1)) to
        (let slot equals List.nth_element of deductible_descendants, position in
         match slot with pattern
         -- Absent: 0.0
         -- Present content d:
           (decimal of ((if position = 1 then $682.00
             else if position = 2 then $844.00
             else if position = 3 then $1,421.00
             else if position = 4 then $1,680.00 else $2,195.00)
             + (if d.age < 6 then $394.00 else $0.00))))))
      / (decimal of (Integer.max of ascendants_sharing_the_deduction, 1)))

scope BizkaiaDescendantsAlimonyDeduction:
  definition alimony_deduction equals
    $1.00 * (Decimal.sum of (map each descendant among descendants to
      Decimal.min of (
        ((decimal of (Money.max of $0, descendant.alimony_paid)) * 15%),
        ((decimal of (Money.max of $0, descendant.alimony_ordinal_amount)) * 30%))))
```
