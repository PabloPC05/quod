> Module Bizkaia_ascendants_and_disability_deduction
> Using Fiscal_types

Artículo 81. Deducción por ascendientes.

1. Por cada ascendiente que conviva de forma continua y permanente durante todo el año natural con el o la contribuyente se podrá aplicar una deducción de 328 euros.

A los efectos de la aplicación de esta deducción, se asimilarán a la convivencia descrita en el párrafo anterior los supuestos en que el descendiente satisfaga de su propio patrimonio cantidades a residencias donde el ascendiente viva de forma continua y permanente durante todo el año natural.

2. Para la aplicación de la deducción a que se refiere el apartado anterior se requerirá:

a) Que el ascendiente no tenga rentas anuales, sin incluir las exentas, superiores al salario mínimo interprofesional en el período impositivo de que se trate.

b) Que el ascendiente no forme parte de una unidad familiar en la que cualquiera de sus miembros tenga rentas anuales, sin incluir las exentas, superiores al salario mínimo interprofesional en el período impositivo de que se trate.

c) Que el ascendiente no presente, o no esté obligado a presentar, autoliquidación por este Impuesto correspondiente al período impositivo de que se trate.

3. Cuando los ascendientes convivan con varios descendientes del mismo grado, la deducción se prorrateará y practicará por partes iguales por cada uno de los descendientes.

Tratándose de ascendientes que convivan con descendientes con los que tengan distinto grado de parentesco, sólo tendrán derecho a esta deducción los descendientes de grado más próximo, que la prorratearán y practicarán por partes iguales entre ellos. Si ninguno de los descendientes obtiene rentas anuales superiores al salario mínimo interprofesional, sin incluir las exentas, en el período impositivo de que se trate, la deducción pasará a los descendientes de grado más lejano.

4. Tratándose de ascendientes que vivan en centros residenciales, la deducción se practicará por los descendientes del grado más próximo que acrediten, con la correspondiente factura, haber satisfecho cantidades para sufragar los gastos de estancia del ascendiente en dichos centros. En los supuestos de existir varios descendientes de igual grado que sufraguen dichos gastos, la deducción se prorrateará y practicará entre todos ellos por partes iguales.

Artículo 82. Deducción por discapacidad o dependencia.

1. Por cada contribuyente que sea persona con dependencia o discapacidad, se aplicará la deducción que, en función del grado de dependencia o discapacidad acreditado que conforme a lo que reglamentariamente se determine, se señala a continuación:

| Grado de dependencia o discapacidad | Deducción |

(euros)

| Igual o superior al 33% e inferior al 65% de discapacidad | 906 |
| Igual o superior al 65% de discapacidad. Dependencia moderada (Grado I) | 1.294 |
| Dependencia severa (Grado II) | 1.552 |
| Gran dependencia (Grado III) | 1.935 |

El grado de discapacidad y de dependencia a que se refiere el párrafo anterior se medirán conforme a lo establecido en el Real Decreto 888/2022, de 18 de octubre, por el que se establece el procedimiento para el reconocimiento, declaración y calificación del grado de discapacidad, y en el Real Decreto 174/2011, de 11 de febrero, por el que se aprueba el baremo de valoración de la situación de dependencia establecido por la Ley 39/2006, de 14 de diciembre, de Promoción de la Autonomía Personal y Atención a las personas en situación de dependencia.

La misma deducción se aplicará por el cónyuge o pareja de hecho que sea persona con discapacidad o dependiente y que cumpla los requisitos establecidos en este apartado.

2. Igual deducción cabrá aplicar por cada descendiente, ascendiente o por cada pariente colateral hasta el cuarto grado inclusive, cualquiera que sea su edad, que, conviviendo con el contribuyente y no teniendo, aquellos familiares, rentas anuales, sin incluir las exentas, superiores al doble del salario mínimo interprofesional en el período impositivo de que se trate, sean personas con discapacidad o dependientes.

Tratándose de ascendientes, descendientes y colaterales hasta el cuarto grado de consanguinidad que vivan en centros residenciales, la deducción se practicará por aquellos parientes de grado más próximo que acrediten, con la correspondiente factura, haber satisfecho cantidades para sufragar los gastos de estancia de su pariente en dichos centros. En los supuestos de existir varios parientes de igual grado que sufraguen dichos gastos, la deducción se prorrateará y practicará entre todos ellos por partes iguales.

Asimismo, procederá la aplicación de esta deducción cuando la persona afectada por la discapacidad o dependencia esté vinculada al o a la contribuyente por razones de tutela o acogimiento formalizado ante la Entidad Pública con competencias en materia de protección de menores o cuando el o la contribuyente, en el marco de lo dispuesto en el Título XI del Código Civil, ejerza respecto de la persona con discapacidad la curatela con facultades de representación, siempre y cuando se produzcan el resto de las circunstancias previstas en este apartado.

3. Por cada persona de edad igual o superior a 65 años que no estando incluida en la relación de familiares o asimilados contemplados en el apartado anterior, tenga ingresos inferiores al doble del salario mínimo interprofesional, sin incluir las exentas, y conviva con el contribuyente, se aplicarán las deducciones establecidas en el apartado 1 anterior, atendiendo al grado de dependencia o de discapacidad.

4. La persona con discapacidad o dependencia, al presentar su declaración por este Impuesto, aplicará en su totalidad la deducción, salvo que opte por que se la practique en su totalidad la persona contribuyente con quien conviva o de quien dependa, en los términos previstos en los apartados 2 y 3 anteriores. En el caso de que se opte por esta alternativa y la persona con discapacidad o dependencia conviva con varios contribuyentes, la deducción se prorrateará y practicará por partes iguales por cada uno de estos contribuyentes.

A efectos de lo previsto en el artículo 105 de esta Norma Foral, la mencionada opción se realizará al presentar la declaración. La opción ejercitada para un período impositivo no podrá ser modificada una vez finalizado el plazo voluntario de declaración del Impuesto.

```catala-metadata
declaration enumeration BizkaiaDependencyDegree:
  -- NoDependency
  -- ModerateDependency
  -- SevereDependency
  -- GreatDependency

declaration structure BizkaiaDisabledRelative:
  data dependency_degree content BizkaiaDependencyDegree
  data disability_level content Fiscal_types.DisabilityLevel
  data relation content BizkaiaRelativeRelation
  data coexists_with_taxpayer content boolean
  data income_above_twice_minimum_wage content boolean
  data age content integer

declaration enumeration BizkaiaRelativeRelation:
  -- SpouseOrPartner
  -- Descendant
  -- Ascendant
  -- CollateralUpToFourthDegree
  -- CohabitingPersonOver65

declaration scope BizkaiaAscendantsDeduction:
  input ascendants content list of BizkaiaAscendant
  input minimum_wage content money
  # Art. 81.3: descendientes del mismo grado que comparten al ascendiente.
  input descendants_sharing_the_deduction content integer
  internal deductible_ascendants content list of BizkaiaAscendant
  output ascendants_deduction content money

declaration structure BizkaiaAscendant:
  data coexists_all_year_or_lives_in_a_residence content boolean
  data income_above_minimum_wage content boolean
  data files_own_tax_return content boolean
  data shares_family_unit_with_high_income content boolean

declaration scope BizkaiaDisabilityOrDependencyDeduction:
  # Art. 82: contribuyente y cónyuge o pareja (ap. 1), familiares hasta el cuarto grado con
  # rentas inferiores al doble del salario mínimo (ap. 2) y personas de 65 años o más (ap. 3).
  input disabled_relatives content list of BizkaiaDisabledRelative
  input minimum_wage content money
  input deduction_applied_by_the_disabled_person content boolean
  # Art. 82.4: contribuyentes con los que convive la persona con discapacidad.
  input taxpayers_sharing_the_deduction content integer
  internal deductible_disabled_relatives content list of BizkaiaDisabledRelative
  output disability_or_dependency_deduction content money
```

```catala
scope BizkaiaAscendantsDeduction:
  definition deductible_ascendants equals ascendants

  label no_ascendants_deduction_art_81
  definition ascendants_deduction equals $0

  label eligible_ascendants_deduction_art_81
  exception no_ascendants_deduction_art_81
  definition ascendants_deduction
  under condition
    (Decimal.sum of
      (map each ascendant among deductible_ascendants to
        if minimum_wage >= $0.00
          and descendants_sharing_the_deduction > 0
          and ascendant.coexists_all_year_or_lives_in_a_residence
          and ascendant.income_above_minimum_wage = false
          and ascendant.files_own_tax_return = false
          and ascendant.shares_family_unit_with_high_income = false
        then 1.0 else 0.0)) > 0.0
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.sum of
        (map each ascendant among deductible_ascendants to
          if minimum_wage >= $0.00
            and descendants_sharing_the_deduction > 0
            and ascendant.coexists_all_year_or_lives_in_a_residence
            and ascendant.income_above_minimum_wage = false
            and ascendant.files_own_tax_return = false
            and ascendant.shares_family_unit_with_high_income = false
          then 328.00 / (decimal of descendants_sharing_the_deduction)
          else 0.0)))

scope BizkaiaDisabilityOrDependencyDeduction:
  definition deductible_disabled_relatives equals disabled_relatives

  label no_disability_or_dependency_deduction_art_82
  definition disability_or_dependency_deduction equals $0

  label eligible_disability_or_dependency_deduction_art_82
  exception no_disability_or_dependency_deduction_art_82
  definition disability_or_dependency_deduction
  under condition
    (deduction_applied_by_the_disabled_person or taxpayers_sharing_the_deduction > 0)
    and (Decimal.sum of
      (map each relative among deductible_disabled_relatives to
        if minimum_wage >= $0.00
          and relative.coexists_with_taxpayer
          and (relative.relation = SpouseOrPartner
            or relative.relation = Descendant
            or relative.relation = Ascendant
            or relative.relation = CollateralUpToFourthDegree
            or (relative.relation = CohabitingPersonOver65 and relative.age >= 65))
          and (relative.relation = SpouseOrPartner
            or relative.income_above_twice_minimum_wage = false)
        then 1.0 else 0.0)) > 0.0
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.sum of
        (map each relative among deductible_disabled_relatives to
          if minimum_wage >= $0.00
            and relative.coexists_with_taxpayer
            and (relative.relation = SpouseOrPartner
              or relative.relation = Descendant
              or relative.relation = Ascendant
              or relative.relation = CollateralUpToFourthDegree
              or (relative.relation = CohabitingPersonOver65 and relative.age >= 65))
            and (relative.relation = SpouseOrPartner
              or relative.income_above_twice_minimum_wage = false)
          then
            (match relative.dependency_degree with pattern
              -- GreatDependency: 1935.00
              -- SevereDependency: 1552.00
              -- ModerateDependency: 1294.00
              -- NoDependency:
                (match relative.disability_level with pattern
                  -- AtLeast65: 1294.00
                  -- Between33And65: 906.00
                  -- None: 0.00))
            / (if deduction_applied_by_the_disabled_person then 1.0
               else (decimal of taxpayers_sharing_the_deduction))
          else 0.0)))
```
