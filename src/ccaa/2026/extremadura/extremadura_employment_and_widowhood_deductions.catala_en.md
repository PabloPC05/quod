> Module Extremadura_employment_and_widowhood_deductions
> Using Fiscal_types

# W2-EX-02 — Deducciones por trabajo dependiente y para contribuyentes viudos

Dos deducciones de cuantía fija de la cuota íntegra autonómica extremeña: 75 euros para quienes
perciben rendimientos del trabajo dentro del doble límite de renta del art. 2 de la Ley 6/2018, y
100 o 200 euros para los contribuyentes viudos del art. 7, con los límites de bases imponibles del
apartado 1 y la exclusión del art. 12 bis para los residentes en municipios de menos de 3.000
habitantes que sean familia numerosa o ascendientes separados con dos hijos.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`): líneas 159 a 161 para el art. 2, 247 a 261 para el
art. 7 y 705 a 721 para el art. 12 bis. Las notas de consolidación `<small>` de los arts. 7 y 12 bis
se excluyen citándolas: la del art. 7.1 (disposición final 2.6 de la Ley 2/2026, con efectos desde
el 1 de enero de 2026) y las del art. 12 bis (disposición final 2.15 de la Ley 2/2026, también con
efectos desde el 1 de enero de 2026, y las anteriores de las Leyes 1/2024 y 3/2022). La redacción
transcrita es la vigente en el ejercicio 2026.

## Artículo 2. Deducción autonómica por trabajo dependiente

###### Artículo 2. Deducción autonómica por trabajo dependiente.

Los contribuyentes que perciban rendimientos del trabajo cuyo importe íntegro no supere la cantidad de 12.000 euros anuales tendrán derecho a una deducción de 75 euros sobre la cuota íntegra autonómica, siempre que la suma del resto de los rendimientos netos, ganancias y pérdidas patrimoniales e imputaciones de renta no exceda de 300 euros.

## Artículo 7. Deducción autonómica para los contribuyentes viudos

###### Artículo 7. Deducción autonómica para los contribuyentes viudos.

1\. Los contribuyentes viudos tendrán derecho a aplicar una deducción de 100 euros en la cuota íntegra autonómica, siempre que la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros en caso de tributación individual y a 55.000 euros en caso de tributación conjunta.

2\. El importe de la deducción se eleva a 200 euros si el contribuyente viudo tiene a su cargo uno o más descendientes que, de conformidad con el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, computan a efectos de aplicar el mínimo por descendientes.

La deducción de 200 euros podrá aplicarse siempre y cuando los descendientes mantengan los requisitos para computar a efectos de aplicar dicho mínimo y siempre que estos no perciban ningún tipo de renta.

3\. No tendrán derecho a la aplicación de esta deducción los contribuyentes que hubieren sido condenados, en virtud de sentencia firme, por delitos de violencia de género contra el cónyuge fallecido.

4\. La deducción prevista en este artículo será incompatible para el contribuyente en estado de viudedad con la aplicación de la deducción por trabajo dependiente regulada en el artículo 2 de esta Ley.

## Artículo 12 bis. Exclusión de los límites de renta en municipios de menos de 3.000 habitantes

###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

## Decisiones de modelado

1. **Art. 2: dos límites acumulativos y una cuantía fija.** El derecho exige que el importe íntegro
   del trabajo «no supere» 12.000 euros y que la suma del resto de rentas e imputaciones «no
   exceda» de 300 euros. Las dos comparaciones son `<=` (ADR 003 §1.1): 12.000,00 y 300,00 euros
   exactos dan derecho. Son acumulativas (`and`) y el módulo no interpreta qué componentes entran
   en la suma: `other_net_income_and_imputed_income` llega ya agregada por el llamador.
2. **Art. 2: la cuantía no se prorratea en tributación conjunta.** El Manual práctico de Renta
   2025 precisa que, en conjunta, la deducción corresponde a cada contribuyente que cumpla
   individualmente los requisitos. El módulo calcula la deducción de un contribuyente y no divide
   ni reparte nada: el llamador lo invoca una vez por cada uno con derecho.
3. **Art. 7.1: límite según la modalidad, con «no superior» como `<=`.** La suma de las bases
   imponibles general y del ahorro no puede pasar de 30.000 euros en individual ni de 55.000 en
   conjunta; los dos importes exactos dan derecho (ADR 003 §1.1). No se recortan las bases
   negativas: se suman con su signo y el límite se cumple igual (ADR 003 §4.1).
4. **Art. 7.2: 100 o 200 euros, sin tramo adicional.** El importe se eleva a 200 euros cuando el
   contribuyente tiene a su cargo descendientes que computan a efectos del mínimo por
   descendientes; el hecho entra en `dependent_descendants_computing_for_allowance`, que ya
   incorpora los dos requisitos del párrafo segundo —que mantengan los requisitos para computar y
   que no perciban ningún tipo de renta—. No hay una tercera cuantía.
5. **Art. 7.3: exclusión por condena firme como excepción encadenada.** «No tendrán derecho» los
   condenados por sentencia firme por violencia de género contra el cónyuge fallecido. Se modela
   como `exception` de la regla que reconoce el derecho, con condición positiva
   `convicted_of_gender_violence_against_deceased_spouse`, y no como una negación dentro de la
   condición del derecho: la excepción legal queda a la vista y no silencia ningún `Conflict`
   (`AGENTS.md` §1.2).
6. **Art. 7.4: incompatibilidad con el art. 2 fuera del `scope`.** La `catala-metadata` congelada
   no recibe ningún hecho de opción ni publica un selector, así que este módulo devuelve la
   deducción de viudedad que corresponde por el art. 7 sin condicionarla a la del art. 2. La
   incompatibilidad es una elección del contribuyente entre dos deducciones ya calculadas —el
   Manual práctico de Renta 2025 precisa que puede optar por la de mayor cuantía— y se resuelve en
   la capa de integración, no aquí.
7. **Art. 12 bis: exclusión del límite solo con los dos requisitos.** No hay límite en las bases
   imponibles cuando el contribuyente reside en un municipio o entidad local menor de menos de
   3.000 habitantes **y** además es familia numerosa **o** ascendiente separado, o sin vínculo
   matrimonial, con dos hijos en las condiciones de la letra b). «Población inferior a 3.000
   habitantes» es `municipality_population < 3000` (ADR 003 §1.1): 3.000 habitantes exactos no
   entran. La exclusión alcanza al art. 7, que está en la enumeración del precepto.
8. **Suelo en cero y sin redondeos (ADR 003 §3.d y §4.1).** Las dos deducciones son cuantías fijas
   ya en `money`: no hay productos ni prorrateos que arrastrar en `decimal` y la única operación es
   `Money.max of ($0, …)`, que impide una deducción negativa ante un dato fuera de dominio.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/extremadura.json` (ticket
`W2-EX-02`, huella `6eb94dc5cca06cdaa099fd4d9dae7bd2fc7d9a0d1fc7e38dc7a1c642d7eb9d46`) se
reproduce completa y sin cambios:

```catala-metadata
declaration scope ExtremaduraEmploymentIncomeDeduction:
  # Art. 2: 75 euros para los contribuyentes que perciban rendimientos del trabajo cuyo importe
  # íntegro no supere 12.000 euros anuales, siempre que la suma del resto de los rendimientos
  # netos, ganancias y pérdidas patrimoniales e imputaciones de renta no exceda de 300 euros.
  input gross_employment_income content money
  input other_net_income_and_imputed_income content money
  internal requirements_met content boolean
  internal amount content money
  output employment_income_deduction content money

declaration scope ExtremaduraWidowhoodDeduction:
  # Art. 7.1: 100 euros para los contribuyentes viudos. Art. 7.2: 200 euros si el contribuyente
  # viudo tiene a su cargo uno o más descendientes que computan a efectos de aplicar el mínimo
  # por descendientes y que no perciben ningún tipo de renta.
  input widowed_taxpayer content boolean
  input dependent_descendants_computing_for_allowance content boolean
  # Art. 7.3: condena firme por delitos de violencia de género contra el cónyuge fallecido.
  input convicted_of_gender_violence_against_deceased_spouse content boolean
  # Art. 7.1 y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12 bis: exclusión de los límites de renta para los contribuyentes con residencia
  # habitual en municipios y entidades locales menores de menos de 3.000 habitantes que formen
  # parte de una familia numerosa o sean ascendientes separados con dos hijos.
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal income_limit_met content boolean
  internal base_amount content money
  output widowhood_deduction content money
```

## Reglas de los `scope`

```catala
scope ExtremaduraEmploymentIncomeDeduction:
  # Art. 2: «cuyo importe íntegro no supere la cantidad de 12.000 euros anuales» y «la suma del
  # resto de los rendimientos netos, ganancias y pérdidas patrimoniales e imputaciones de renta no
  # exceda de 300 euros». «No supere» y «no exceda» son `<=` (ADR 003 §1.1) y los dos requisitos
  # son acumulativos.
  definition requirements_met equals
    gross_employment_income <= $12,000.00
    and other_net_income_and_imputed_income <= $300.00

  # Art. 2: cuantía fija de 75 euros cuando concurren los dos límites; sin ellos no hay deducción.
  definition amount equals
    if requirements_met then $75.00 else $0

  # Art. 2 y ADR 003 §4.1: una deducción en cuota es una minoración y su importe nunca es negativo.
  label employment_income_deduction_art_2
  definition employment_income_deduction equals
    Money.max of ($0, amount)
```

```catala
scope ExtremaduraWidowhoodDeduction:
  # Art. 7.2: 200 euros si el contribuyente viudo tiene a su cargo descendientes que computan a
  # efectos del mínimo por descendientes y no perciben ningún tipo de renta; 100 euros en el resto
  # de los casos (art. 7.1). Los dos hechos llegan resueltos en
  # `dependent_descendants_computing_for_allowance`.
  definition base_amount equals
    if dependent_descendants_computing_for_allowance then $200.00 else $100.00

  # Art. 12 bis: «población inferior a 3.000 habitantes» es `< 3000` (ADR 003 §1.1) y la exclusión
  # exige además ser familia numerosa (letra a) o ascendiente separado, o sin vínculo matrimonial,
  # con dos hijos en las condiciones de la letra b).
  definition article_12_bis_applies equals
    municipality_population < 3000
    and (large_family_title or single_parent_with_two_children)

  # Art. 7.1: «la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros
  # en caso de tributación individual y a 55.000 euros en caso de tributación conjunta». «No sea
  # superior» es `<=` (ADR 003 §1.1). Las bases negativas se suman con su signo (ADR 003 §4.1).
  # Art. 12 bis: cuando procede la exclusión, no hay ningún límite en las bases imponibles.
  definition income_limit_met equals
    if article_12_bis_applies then true
    else
      (if filing_mode = Individual
       then (general_tax_base + savings_tax_base) <= $30,000.00
       else (general_tax_base + savings_tax_base) <= $55,000.00)

  # Art. 7.1: sin contribuyente viudo o sin las bases dentro del límite no hay deducción. Es la
  # regla general del `scope`; el derecho es su única `exception` y lleva condición positiva
  # (AGENTS.md §1.2).
  label no_widowhood_deduction_art_7
  definition widowhood_deduction equals $0

  # Arts. 7.1 y 7.2: 100 euros, o 200 si hay descendientes computables sin renta, cuando el
  # contribuyente es viudo y las bases no superan el límite. El suelo en cero cubre un dato fuera
  # de dominio (ADR 003 §4.1).
  label widowhood_deduction_art_7_1_and_7_2
  exception no_widowhood_deduction_art_7
  definition widowhood_deduction
  under condition widowed_taxpayer and income_limit_met
  consequence equals
    Money.max of ($0, base_amount)

  # Art. 7.3: «No tendrán derecho a la aplicación de esta deducción los contribuyentes que hubieren
  # sido condenados, en virtud de sentencia firme, por delitos de violencia de género contra el
  # cónyuge fallecido». Excepción encadenada sobre la regla que reconoce el derecho, con condición
  # positiva: no se usa una negación para silenciar ningún conflicto (AGENTS.md §1.2).
  label exclusion_convicted_art_7_3
  exception widowhood_deduction_art_7_1_and_7_2
  definition widowhood_deduction
  under condition convicted_of_gender_violence_against_deceased_spouse
  consequence equals $0
```
