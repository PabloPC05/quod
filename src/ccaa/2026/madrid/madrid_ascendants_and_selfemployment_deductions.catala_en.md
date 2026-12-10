> Module Madrid_ascendants_and_selfemployment_deductions

# W2-M-08 — Deducción por cuidado de ascendientes y para el fomento del autoempleo de jóvenes menores de 35 años (arts. 7 bis y 16)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
La última modificación de los dos artículos es la del art. único. 10 y del art. único. 20 de la Ley
13/2023, de 15 de diciembre, con efectos desde el 1 de enero de 2023, y el fichero no contiene texto
posterior en el cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-08`, huella
`032a864ed9aab623b0d4fa6279ddc4e5ac0a983112e01b5be27a705467ea9bf0`) y se reproducen aquí sin
cambios.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El derecho al mínimo por ascendientes no se reconstruye aquí.** El art. 7 bis.1 no concede la
   deducción a cualquier ascendiente, sino al «ascendiente mayor de 65 años o con discapacidad» por
   el que el contribuyente «pueda aplicarse el mínimo por ascendientes a que se refiere el artículo
   59 de la Ley 35/2006». Esos requisitos —edad, discapacidad, convivencia y rentas del ascendiente—
   los resuelve la Oleada 1 en `Minimo_personal.AllowanceGeneratingAscendants` (art. 59 LIRPF), así
   que la entrada `entitled_ascendants_count` llega ya depurada: es el número de ascendientes con
   derecho al mínimo, no el número de ascendientes del hogar. La frontera de los 65 años del backlog
   no tiene, por eso, contrapartida en el contrato de este *scope*: se decide una vez, en el módulo
   del art. 59, y aquí solo se cuenta a quien ya la superó (nota 1 del Planner, `W2-M-08`).
2. **El prorrateo del art. 7 bis.2 es una excepción del art. 7 bis.1, no una resta.** «Cuando dos o
   más contribuyentes tengan derecho a la aplicación de la deducción respecto de los mismos
   ascendientes, su importe se prorrateará entre ellos por partes iguales» es un apartado posterior
   que modifica la cuantía del anterior, de modo que se modela con `label` y `exception` y no con una
   condición negativa en la regla base (`AGENTS.md` §1.2 y `docs/CATALA_1X_SPEC.md` §3). La condición
   de la excepción es literal: «dos o más» es `taxpayers_sharing_deduction > 1`.
3. **`taxpayers_sharing_deduction` es una precondición (entero ≥ 1).** La excepción no divide por un
   valor fuera de contrato porque su condición exige `> 1`; con `0` o `1` rige la regla general del
   art. 7 bis.1, que es la deducción íntegra (`zero_divisor` del ticket). Es el mismo blindaje que
   `Minimo_personal` y `Madrid_birth_and_adoption_deductions` hacen con `Integer.max of (…, 1)`,
   aplicado aquí por la vía de la condición de la excepción.
4. **Contadores negativos acotados a cero.** `entitled_ascendants_count` es una precondición (entero
   ≥ 0) y se acota con `Integer.max of (…, 0)`: una cuenta negativa no es un supuesto que la norma
   contemple y, sin la cota, el *scope* publicaría una deducción negativa que el art. 7 bis.1 no
   permite («515,50 euros por cada ascendiente» no admite un número negativo de ascendientes). La
   cota no inventa un recorte legal: deja el importe en `$0`, que es lo que resulta de no tener
   ascendientes con derecho.
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** La cuantía legal, el número de ascendientes y el
   prorrateo se componen en el interno `deduction_amount`, que es `decimal` por la spec congelada, y
   la conversión a `money` es única, en la salida, con el producto `$1.00 * deduction_amount`. No hay
   dos productos ni divisiones encadenados sobre `money`: con un solo ascendiente compartido por tres
   contribuyentes el importe es 171,83 euros (171,8333… exactos antes del único redondeo) y con dos
   ascendientes compartidos por tres, 343,67 euros (343,6666…).
6. **La edad de 35 años del art. 16 se mide con la edad cumplida.**
   «menores de treinta y cinco años» es `taxpayer_age < 35` (ADR 003 §1.1 y §1.3): el contribuyente
   que ha cumplido los 35 años no tiene derecho, aunque sea por un día. El *scope* recibe la edad ya
   calculada, de modo que su contrato es el del ADR 003 §1.3: el llamador la obtiene con
   `Fiscal_types.CompletedAge` a la fecha de devengo del período (`Fiscal_types.TaxPeriod.accrual_date`,
   art. 61.3.ª LIRPF y ADR 003 §2.4). La norma no ancla la edad al alta censal y el módulo no la
   recalcula.
7. **Los cuatro requisitos del art. 16 son acumulativos y se modelan como la excepción de una regla
   general de `$0`.** El precepto concede la deducción «a los contribuyentes menores de treinta y
   cinco años que causen alta por primera vez en el Censo de Empresarios, Profesionales y
   Retenedores» y añade que «serán requisitos necesarios para la aplicación de la misma» la
   actividad desarrollada principalmente en Madrid y la permanencia de al menos un año en el censo.
   No hay aquí apartados que se excluyan entre sí, así que no hay `Conflict` que silenciar: la regla
   base es que no hay deducción y la excepción es el supuesto de hecho completo, con una conjunción
   de los cuatro datos. Sin `not` en ninguna condición.
8. **Los tres datos del art. 16 que la ley no define entran como `input` documentado.** «Censos de
   Empresarios, Profesionales y Retenedores» se remite al Real Decreto 1065/2007, que no está en
   `sources/`; «se desarrolle principalmente en el territorio de la Comunidad de Madrid» y «se
   mantenga en el citado censo durante al menos un año desde el alta» no fijan criterio de prueba en
   el texto fijado. Los tres llegan ya resueltos como `first_census_registration`,
   `activity_mainly_in_madrid` y `registered_for_one_year` (ADR 003 §4.2), y el tercero es
   necesariamente un dato posterior al cierre del ejercicio en que se aplica la deducción.
9. **El período de aplicación no se modela.** «La deducción se practicará en el periodo impositivo
   en que se produzca el alta en el citado censo» no es una condición de este *scope*, que no recibe
   fechas de alta ni período: es el llamador quien solo lo invoca en ese ejercicio. El módulo no
   comprueba ni inventa el período.
10. **El art. 18 no limita las deducciones de los arts. 7 bis y 16.** El art. 18.1 somete a límite de
    base imponible las deducciones de los arts. 4, 6, 7 y 8, de modo que ninguno de los dos *scope* de
    este módulo recibe los booleanos del ticket W2-M-17 (nota 4 del Planner, `W2-M-08`).
11. **Ningún umbral del ticket se compara contra un importe de entrada.** Los 515,50 y 1.031 euros son
    cuantías fijas que el módulo publica, no cotas que se comparen con una base: no hay operador de
    desigualdad que elegir ni frontera de céntimo que desplazar en la tabla del ADR 003 §1.1. El único
    umbral con dos lados es la edad de 35 años, que se prueba en 34, 35 y 36 años.

## Artículo 7 bis. Deducción por cuidado de ascendientes.

```catala-metadata
declaration scope MadridAscendantsCareDeduction:
  # Art. 7 bis.1: 515,50 euros por ascendiente mayor de 65 años o con
  # discapacidad por el que se aplique el mínimo del art. 59 LIRPF.
  input entitled_ascendants_count content integer
  input taxpayers_sharing_deduction content integer
  internal deduction_amount content decimal
  output ascendants_care_deduction content money

declaration scope MadridYoungSelfEmploymentDeduction:
  # Art. 16: 1.031 euros por el alta censal, para menores de treinta y cinco
  # años que se mantengan un año en el censo.
  input taxpayer_age content integer
  input first_census_registration content boolean
  input activity_mainly_in_madrid content boolean
  input registered_for_one_year content boolean
  output young_selfemployment_deduction content money
```

1\. Los contribuyentes podrán aplicar una deducción de 515,50 euros por cada ascendiente mayor de 65 años o con discapacidad, por el que puedan aplicarse el mínimo por ascendientes a que se refiere el artículo 59 de la Ley 35/2006, de 28 noviembre.

2\. Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción respecto de los mismos ascendientes, su importe se prorrateará entre ellos por partes iguales.

El art. 7 bis.1 fija la cuantía por ascendiente —515,50 euros— y el título de derecho («por cada
ascendiente mayor de 65 años o con discapacidad» por el que se aplique el mínimo del art. 59 LIRPF),
que llega ya depurado en `entitled_ascendants_count` (decisión 1). El art. 7 bis.2 reparte el importe
entre los contribuyentes con derecho cuando son «dos o más» (decisión 2). La cadena se lleva en
`decimal` y la conversión a `money` es única (decisión 5).

```catala
scope MadridAscendantsCareDeduction:
  # Art. 7 bis.1: «una deducción de 515,50 euros por cada ascendiente». El número de
  # ascendientes con derecho al mínimo del art. 59 LIRPF llega ya depurado por la
  # Oleada 1 (`Minimo_personal.AllowanceGeneratingAscendants`) y se acota a 0 para que
  # una cuenta negativa —fuera de contrato— no produzca una deducción negativa
  # (decisión 4). La cuantía se arrastra en `decimal`, sin redondear.
  label deduction_amount_art_7_bis_1
  definition deduction_amount equals
    515.50 * (decimal of (Integer.max of (entitled_ascendants_count, 0)))

  # Art. 7 bis.2: «Cuando dos o más contribuyentes tengan derecho a la aplicación de la
  # deducción respecto de los mismos ascendientes, su importe se prorrateará entre ellos
  # por partes iguales». Es una excepción del art. 7 bis.1 (apartado posterior que modifica
  # el importe del anterior), no una condición negativa de la regla base (AGENTS.md §1.2).
  # La condición es literal: «dos o más» es `> 1`, de modo que 0 y 1 contribuyentes se
  # quedan en la regla general y la división nunca tiene denominador cero (decisión 3).
  exception deduction_amount_art_7_bis_1
  definition deduction_amount
  under condition taxpayers_sharing_deduction > 1
  consequence equals
    515.50 * (decimal of (Integer.max of (entitled_ascendants_count, 0)))
      / (decimal of taxpayers_sharing_deduction)

  # Único paso a `money` de toda la cadena (ADR 003 §3.c.1 y §3.d.1): redondea al céntimo
  # una sola vez, sobre el importe ya prorrateado en `decimal`.
  definition ascendants_care_deduction equals $1.00 * deduction_amount
```

## Artículo 16. Deducción para el fomento del autoempleo de jóvenes menores de treinta y cinco años.

Los contribuyentes menores de treinta y cinco años que causen alta por primera vez en el Censo de Empresarios, Profesionales y Retenedores, previsto en el Real Decreto 1065/2007, de 27 de julio, por el que se aprueba el Reglamento General de las actuaciones y los procedimientos de gestión e inspección tributaria y de desarrollo de las normas comunes de los procedimientos de aplicación de los tributos, podrán aplicar una deducción en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas de 1.031 euros.

La deducción se practicará en el periodo impositivo en que se produzca el alta en el citado censo y serán requisitos necesarios para la aplicación de la misma que la actividad se desarrolle principalmente en el territorio de la Comunidad de Madrid y que el contribuyente se mantenga en el citado censo durante al menos un año desde el alta.

El primer párrafo fija la cuantía —1.031 euros— y los dos requisitos del sujeto: la edad («menores de
treinta y cinco años», decisión 6) y el alta por primera vez en el censo. El segundo párrafo añade,
como «requisitos necesarios», la ubicación de la actividad y la permanencia de un año en el censo
(decisión 7) y ancla la aplicación al período del alta, que el *scope* no recibe (decisión 9). Los
tres datos que la ley no define llegan ya resueltos (decisión 8).

```catala
scope MadridYoungSelfEmploymentDeduction:
  # Regla general: fuera del supuesto de hecho del art. 16 no hay deducción. La regla base
  # es la ausencia de derecho, de modo que la excepción es el supuesto completo y no hay
  # ninguna condición negativa que silencie un `Conflict` (AGENTS.md §1.2).
  label young_selfemployment_deduction_art_16
  definition young_selfemployment_deduction equals $0

  # Art. 16: «Los contribuyentes menores de treinta y cinco años que causen alta por primera
  # vez en el Censo de Empresarios, Profesionales y Retenedores … podrán aplicar una deducción
  # … de 1.031 euros», con los dos requisitos necesarios del párrafo segundo: la actividad
  # desarrollada principalmente en Madrid y un año de permanencia en el censo desde el alta.
  # «menores de treinta y cinco años» es `taxpayer_age < 35` con la edad cumplida a la fecha
  # de devengo (ADR 003 §1.1, §1.3 y §2.4): el que ha cumplido los 35 años queda fuera.
  exception young_selfemployment_deduction_art_16
  definition young_selfemployment_deduction
  under condition taxpayer_age < 35
              and first_census_registration
              and activity_mainly_in_madrid
              and registered_for_one_year
  consequence equals $1,031
```
