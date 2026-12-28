> Module Alava_family_deductions
> Using Fiscal_types

```catala-metadata
declaration enumeration AlavaFamilyRelation:
  -- Taxpayer
  -- Spouse
  -- Descendant
  -- Ascendant
  -- Collateral
  -- Equivalent
  -- Other

declaration structure AlavaFamilyMember:
  data relation content AlavaFamilyRelation
  data birth_date content date
  data deceased_on content optional of date
  data coexists_with_taxpayer content boolean
  data annual_non_exempt_income content money
  data other_family_unit_above_minimum_wage content boolean
  data files_own_tax_return content boolean
  data must_file_tax_return content boolean
  data entitled_ascendant_degree content boolean
  data ascendants_sharing_the_deduction content integer
  data judicial_support_exclusive content boolean
  data judicial_support_shared content boolean
  data disability_percentage content decimal
  data dependency_grade content integer
  data kinship_degree content integer
  data eligible_residential_care_paid content boolean
  data disability_deduction_assigned_here content boolean
  data taxpayers_sharing_the_deduction content integer

declaration scope AlavaFamilyDeductions:
  # Arts. 79, 82 y 84. Una fila por persona, incluido el declarante. Orden familiar acreditado.
  input accrual_date content date
  input family_members content list of AlavaFamilyMember
  input minimum_wage content money
  input residence_in_alava_municipality content boolean
  input municipality_population content integer
  input main_interests_in_municipality content boolean
  output eligible_descendants content integer
  output descendant_ordinal_amount content money
  output under_six_supplement content money
  output school_age_supplement content money
  output descendants_deduction content money
  output disability_or_dependency_deduction content money
```

## NF-33-2013 · 2407-2443

Artículo 79. Deducción por descendientes.

1. (9) (24) (28) (29) (32) (34) Por cada descendiente que conviva con la o el contribuyente se practicará la siguiente deducción:

a) 734,80 euros anuales por la primera o el primero.

b) 909,70 euros anuales por la segunda o el segundo.

c) 1.532,30 euros anuales por la tercera o el tercero.

d) 1.811,70 euros anuales por la cuarta o el cuarto.

e) 2.366,10 euros anuales por la quinta o el quinto y por cada una o uno de las sucesivas o sucesivos descendientes.

2. (9) (13) (24) (28) (29) (32) (34) Por cada descendiente menor de seis años que conviva con la o el contribuyente, además de la deducción que corresponda conforme al apartado anterior, se practicará una deducción complementaria de 424,60 euros anuales.

Por cada descendiente mayor de seis años, incluyendo esta edad, y menor de dieciséis años que conviva con la o el contribuyente, además de la deducción que corresponda conforme al apartado anterior, se practicará una deducción complementaria de 68,20 euros anuales. Esta deducción será incompatible con la establecida en el párrafo anterior.

2. bis (10) La deducción a que se refiere el apartado 1 anterior se incrementará en un 15 por ciento en los casos en que los contribuyentes fijen su residencia habitual en un término municipal de Álava que cuente con menos de 4.000 habitantes. A estos efectos se precisará que la unidad familiar ubique en dicho término municipal su principal centro de intereses, entendiendo por tal la ubicación en el mismo de, entre otras, sus relaciones personales, sociales, sanitarias y educativas.

3. No se practicará esta deducción por los descendientes que se encuentren en alguna de las siguientes circunstancias:

a) Que tengan más de treinta años, excepto cuando los descendientes originen el derecho a practicar la deducción contemplada en el artículo 82 de esta Norma Foral.

b) Que obtengan rentas anuales superiores al salario mínimo interprofesional, sin incluir las exentas, en el período impositivo de que se trate, o que formen parte de otra unidad familiar en la que cualquiera de sus miembros tenga rentas anuales, sin incluir las exentas, en superiores al salario mínimo interprofesional en el período impositivo de que se trate.

c) Que presenten, o que estén obligados a presentar, autoliquidación por este Impuesto correspondiente al período impositivo de que se trate.

4. (10) Cuando los descendientes convivan con varios ascendientes del mismo grado, la deducción se prorrateará y practicará por partes iguales por cada uno de los ascendientes.

En el supuesto que el derecho a aplicar la deducción señalada en el apartado 2.bis anterior no corresponda a todos los ascendientes, a efectos del prorrateo dispuesto en el párrafo anterior, cada ascendiente tendrá en cuenta, a efectos de determinar la deducción que le corresponda, el importe que se ajuste a su situación en función de que le sea aplicable o no lo señalado en el referido apartado 2.bis.

Tratándose de descendientes que convivan con ascendientes con los que tengan distinto grado de parentesco, sólo tendrán derecho a esta deducción los ascendientes de grado más próximo, que la prorratearán y practicarán por partes iguales entre ellos. Si ninguno de los ascendientes obtiene rentas anuales, sin incluir las exentas, superiores al salario mínimo interprofesional en el período impositivo de que se trate, la deducción pasará a los ascendientes de grado más lejano.

5. (10) En los supuestos en que por decisión judicial se esté obligado al mantenimiento económico de los descendientes, la deducción se practicará en la autoliquidación del progenitor de quien dependa el mantenimiento económico del descendiente si tal carga es asumida exclusivamente por él, o se practicará por mitades, teniendo en cuenta lo señalado en el párrafo segundo del apartado 4 anterior, en la autoliquidación de cada progenitor siempre que el mantenimiento económico del descendiente dependa de ambos. En los supuestos a que se refiere este apartado se estará a lo dispuesto por la autoridad judicial competente y deberá acreditarse la realidad y efectividad del referido mantenimiento económico.

6. (32) (34) A los efectos de este artículo, se asimilarán a las o a los descendientes aquellas personas vinculadas a la o al contribuyente por razón de tutela o acogimiento formalizado ante la entidad pública con competencia en materia de protección de menores, y aquellas respecto a las cuales la o el contribuyente ejerza la curatela con facultades de representación.

## NF-33-2013 · 2530-2561

Artículo 82. Deducción por discapacidad o dependencia.

1. (9) (16) (24) (28) (29) (32) (34) Por cada contribuyente que sea persona con dependencia o discapacidad, se aplicará la deducción que, en función del grado de dependencia o discapacidad, acreditado conforme a lo que reglamentariamente se determine, se señala a continuación:

DEDUCCIÓN GRADO DE DEPENDENCIA O DISCAPACIDAD (EUROS)

| Igual o superior al 33 por ciento e inferior al 65 por ciento de | 1.025,64 |

discapacidad.

| Igual o superior al 65 por ciento de discapacidad. | 1.464,54 |

Dependencia moderada (Grado I).

| Dependencia severa (Grado II). | 1.756,75 |
| Gran dependencia (Grado III). | 2.191,03 |

El grado de dependencia o discapacidad a que se refiere el párrafo anterior se medirá conforme a lo establecido en el Real Decreto 174/2011, de 11 de febrero, por el que se aprueba el baremo de valoración de la situación de dependencia establecido por la Ley 39/2006, de 14 de diciembre, de Promoción de la Autonomía Personal y Atención a las personas en situación de dependencia, y en el Real Decreto 888/2022, de 18 de octubre, por el que se establece el procedimiento para el reconocimiento, declaración y calificación del grado de discapacidad.

La misma deducción se aplicará por la o el cónyuge o pareja de hecho que sea persona con discapacidad o dependiente y que cumpla los requisitos establecidos en este apartado.

2. Igual deducción cabrá aplicar por cada descendiente, ascendiente o por cada pariente colateral hasta el cuarto grado inclusive, cualquiera que sea su edad, que, conviviendo con el contribuyente y no teniendo, aquellos familiares, rentas anuales, sin incluir las exentas, superiores al doble del salario mínimo interprofesional en el período impositivo de que se trate, sean personas con discapacidad o dependientes.

Tratándose de ascendientes, descendientes y colaterales hasta el cuarto grado de consanguinidad o afinidad que vivan en centros residenciales, no incluidas en la red foral o asimilada de servicios sociales, la deducción se practicará por aquellos parientes de grado más próximo que acrediten, con la correspondiente factura, haber satisfecho cantidades para sufragar los gastos de estancia de su pariente en dichos centros. En los supuestos de existir varios parientes de igual grado que sufraguen dichos gastos, la deducción se prorrateará y practicará entre todos ellos por partes iguales.

(29) Asimismo, procederá la aplicación de esta deducción cuando la persona afectada por la discapacidad o dependencia esté vinculada a la persona contribuyente por razones de tutela o acogimiento formalizado ante la entidad pública con competencias en materia de protección de menores, o cuando la o el contribuyente, en el marco de lo dispuesto en el título XI del libro I del Código Civil, ejerza respecto de la persona con discapacidad la curatela con facultades de representación, siempre y cuando se produzcan el resto de circunstancias previstas en este apartado.

3. (34) Por cada persona de edad igual o superior a 65 años que, no estando incluida en la relación de familiares o asimilados contemplados en el apartado anterior, tenga ingresos inferiores al doble del salario mínimo interprofesional, sin incluir las exentas, y conviva con la o el contribuyente, se aplicarán las deducciones establecidas en el apartado 1 anterior, atendiendo al grado de dependencia o de discapacidad.

4. Cuando la persona con discapacidad o dependencia presente autoliquidación por este Impuesto podrá optar entre aplicarse en su totalidad la deducción o que se la practique en su totalidad el contribuyente de quien dependa. En el caso de que se opte por esta segunda posibilidad y la persona con discapacidad o dependencia dependa de varios contribuyentes, la deducción se prorrateará y practicará por partes iguales por cada uno de estos contribuyentes.

(16)

## NF-33-2013 · 2641-2647

Artículo 84. Determinación de la situación personal y familiar.

1. La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de la aplicación de las deducciones previstas en este Capítulo se realizará atendiendo a la situación existente a la fecha de devengo del Impuesto.

Para el cómputo de dichas deducciones en ningún caso se efectuará el cálculo proporcional al número de días del año natural en que se hayan dado las circunstancias exigidas para la aplicación de las mismas.

2. No obstante lo dispuesto en el apartado anterior, cuando en el período impositivo haya fallecido la persona que genere el derecho a la deducción, la determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de la aplicación de las deducciones previstas en este Capítulo, se realizará atendiendo a la situación existente en la fecha de fallecimiento de dicha persona, sin que el importe de las deducciones se reduzca proporcionalmente hasta dicha fecha.

## W2-VI-10 · Descendientes, discapacidad y fecha de referencia familiar

```catala
# Art. 82. El derecho objetivo se determina antes de la opción y del reparto.
declaration disability_amount content decimal
  depends on person content AlavaFamilyMember, age content integer, wage content money
  equals
    let level equals
      if person.dependency_grade = 3 then 2191.03
      else if person.dependency_grade = 2 then 1756.75
      else if person.dependency_grade = 1 or person.disability_percentage >= 65% then 1464.54
      else if person.disability_percentage >= 33% then 1025.64
      else 0.0 in
    let income equals decimal of person.annual_non_exempt_income in
    let limit_amount equals 2.0 * (decimal of wage) in
    let entitled equals
      if person.relation = Taxpayer or person.relation = Spouse then true
      else if person.relation = Other then
        age >= 65 and person.coexists_with_taxpayer and income < limit_amount
      else
        (if person.relation = Collateral then person.kinship_degree <= 4 else true)
        and income <= limit_amount
        and (person.coexists_with_taxpayer or person.eligible_residential_care_paid) in
    if entitled then level else 0.0

declaration scope AlavaMemberRights:
  input person content AlavaFamilyMember
  input accrual content date
  input wage content money
  internal age content integer
  internal disability content decimal
  internal age_eligible content boolean
  output eligible content boolean
  output share content decimal
  output under_six content decimal
  output school_age content decimal
  output disability_share content decimal

scope AlavaMemberRights:
  definition age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: person.birth_date
      -- reference_date:
        match person.deceased_on with pattern
        -- Absent: accrual
        -- Present content d: d
    }).completed_age
  definition disability equals disability_amount of person, age, wage
  definition disability_share equals
    if person.disability_deduction_assigned_here and person.taxpayers_sharing_the_deduction > 0
    then disability / (decimal of person.taxpayers_sharing_the_deduction)
    else 0.0

  label ordinary_age
  definition age_eligible equals age <= 30
  exception ordinary_age
  definition age_eligible
  under condition disability > 0.0
  consequence equals true

  definition eligible equals
    (person.relation = Descendant or person.relation = Equivalent)
    and (person.coexists_with_taxpayer or person.judicial_support_exclusive or person.judicial_support_shared)
    and person.entitled_ascendant_degree and age_eligible
    and person.annual_non_exempt_income <= wage
    and person.other_family_unit_above_minimum_wage = false
    and person.files_own_tax_return = false and person.must_file_tax_return = false

  label ordinary_share
  definition share equals
    if person.ascendants_sharing_the_deduction > 0
    then 1.0 / (decimal of person.ascendants_sharing_the_deduction)
    else 0.0
  exception ordinary_share
  definition share
  under condition person.judicial_support_exclusive
  consequence equals 1.0
  exception ordinary_share
  definition share
  under condition person.judicial_support_shared
  consequence equals 0.5

  definition under_six equals if age < 6 then 424.60 * share else 0.0
  definition school_age equals if age >= 6 and age < 16 then 68.20 * share else 0.0

declaration structure AlavaFamilyAmounts:
  data count_eligible content integer
  data ordinal_total content decimal
  data under_six_total content decimal
  data school_age_total content decimal
  data disability_total content decimal

declaration scope AlavaFamilyTotals:
  input members content list of AlavaFamilyMember
  input accrual content date
  input wage content money
  input rural content boolean
  output totals content AlavaFamilyAmounts

scope AlavaFamilyTotals:
  definition totals equals
    let rights equals map each m among members to
      (output of AlavaMemberRights with { -- person: m -- accrual: accrual -- wage: wage }) in
    let children equals list of r among rights such that r.eligible in
    let ordinals equals Decimal.sum of (map each position among
      (List.sequence of 1, ((number of children) + 1)) to
        (match (List.nth_element of children, position) with pattern
         -- Absent: 0.0
         -- Present content child:
           child.share * (if position = 1 then 734.80
             else if position = 2 then 909.70
             else if position = 3 then 1532.30
             else if position = 4 then 1811.70
             else 2366.10))) in
    AlavaFamilyAmounts {
      -- count_eligible: number of children
      -- ordinal_total: ordinals * (if rural then 1.15 else 1.0)
      -- under_six_total: Decimal.sum of (map each child among children to child.under_six)
      -- school_age_total: Decimal.sum of (map each child among children to child.school_age)
      -- disability_total: Decimal.sum of (map each r among rights to r.disability_share)
    }

scope AlavaFamilyDeductions:
  assertion minimum_wage > $0
  definition eligible_descendants equals
    let amounts equals (output of AlavaFamilyTotals with {
      -- members: family_members
      -- accrual: accrual_date
      -- wage: minimum_wage
      -- rural: residence_in_alava_municipality and municipality_population < 4000
        and main_interests_in_municipality
    }).totals in
    amounts.count_eligible
  definition descendant_ordinal_amount equals
    let amounts equals (output of AlavaFamilyTotals with {
      -- members: family_members
      -- accrual: accrual_date
      -- wage: minimum_wage
      -- rural: residence_in_alava_municipality and municipality_population < 4000
        and main_interests_in_municipality
    }).totals in
    $1 * amounts.ordinal_total
  definition under_six_supplement equals
    let amounts equals (output of AlavaFamilyTotals with {
      -- members: family_members
      -- accrual: accrual_date
      -- wage: minimum_wage
      -- rural: residence_in_alava_municipality and municipality_population < 4000
        and main_interests_in_municipality
    }).totals in
    $1 * amounts.under_six_total
  definition school_age_supplement equals
    let amounts equals (output of AlavaFamilyTotals with {
      -- members: family_members
      -- accrual: accrual_date
      -- wage: minimum_wage
      -- rural: residence_in_alava_municipality and municipality_population < 4000
        and main_interests_in_municipality
    }).totals in
    $1 * amounts.school_age_total
  definition descendants_deduction equals
    let amounts equals (output of AlavaFamilyTotals with {
      -- members: family_members
      -- accrual: accrual_date
      -- wage: minimum_wage
      -- rural: residence_in_alava_municipality and municipality_population < 4000
        and main_interests_in_municipality
    }).totals in
    $1 * (amounts.ordinal_total + amounts.under_six_total + amounts.school_age_total)
  definition disability_or_dependency_deduction equals
    let amounts equals (output of AlavaFamilyTotals with {
      -- members: family_members
      -- accrual: accrual_date
      -- wage: minimum_wage
      -- rural: residence_in_alava_municipality and municipality_population < 4000
        and main_interests_in_municipality
    }).totals in
    $1 * amounts.disability_total
```
