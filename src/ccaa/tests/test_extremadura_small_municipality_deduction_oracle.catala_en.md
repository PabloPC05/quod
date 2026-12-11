> Using Extremadura_small_municipality_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-EX-10 Deducción por residir en municipios de menos de 3.000 habitantes (art. 11 ter y art. 12 bis)

Oracle ciego del ticket `W2-EX-10` (art. 11 ter de la Ley 5/2010 de Extremadura —texto fijado como
`BOE-A-2018-8159`— y art. 12 bis, que excluye el límite de renta para los residentes en municipios
pequeños). Todos los valores esperados están **deducidos a mano del texto legal fijado y de la
`catala-metadata` congelada**; ninguno procede de una ejecución del módulo (`AGENTS.md` §5.2). El
módulo se entrega en paralelo sobre su esqueleto, así que la puerta de este fichero es
`clerk typecheck` —que prueba que los casos encajan con la spec congelada— y el cruce contra la
implementación lo hace la auditoría *streaming*. Si un caso falla, el hallazgo es que el módulo o
la spec no reproducen el BOE y se escala con el cierre JSON: **no se ajusta el caso**.

Norma fijada: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`). Spec congelada por el Planner en
`docs/wave2_backlog/extremadura.json`, huella
`93445f641bd28e98bb4a86b5c7833734629bdc38782ffb5eb3e0763a427b44c6`.

## 0. Texto de partida (cita literal, con su línea)

```text
###### Artículo 11 ter. Deducción en la cuota íntegra autonómica para los contribuyentes con residencia habitual en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes.

1\. Los contribuyentes con residencia habitual en Extremadura podrán deducirse de la cuota íntegra autonómica el 15% de su importe si residen en municipios y entidades locales menores con población inferior a 3.000 habitantes.

2\. Tendrán derecho a la aplicación de esta deducción los contribuyentes cuyas sumas de la base imponible general y del ahorro no superen los 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.

<small>Se modifica el apartado 2 por la disposición final 2.10 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

<small>Se añade por la disposición final 2.2 de la Ley 3/2022, de 17 de marzo. [Ref. BOE-A-2022-5853#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-5853)</small>

<small>Este artículo será de aplicación a los hechos imponibles que se devengen a partir del 1 de enero de 2022, según establece la disposición final 5 de la citada Ley.</small>
```

```text
###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

<small>Se modifica por la disposición final 2.15 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

<small>Se modifica por la disposición final 1.3 de la Ley 1/2024, de 5 de febrero. [Ref. BOE-A-2024-3213](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-3213)</small>

<small>Se añade por la disposición final 2.3 de la Ley 3/2022, de 17 de marzo. [Ref. BOE-A-2022-5853#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-5853)</small>

<small>Este artículo será de aplicación a los hechos imponibles que se devengen a partir del 1 de enero de 2022, según establece la disposición final 5 de la citada Ley.</small>
```

Las nueve líneas que en el fichero de `sources/` empiezan por `>` son notas de consolidación del
BOE (`<small>…</small>`) y no directivas de módulo: aquí se copian sin el `>` inicial. Ninguna línea
de este fichero empieza por `>` fuera de las dos directivas `> Using` de la cabecera.

## 1. Contrato congelado: qué entrada sostiene cada magnitud

| Magnitud legal | Texto | Entrada / salida de `ExtremaduraSmallMunicipalityResidenceDeduction` | Operador (ADR 003 §1.1) |
| :--- | :--- | :--- | :--- |
| «el 15% de su importe» | art. 11 ter.1 (`:513`) | `internal coefficient` (`0.15`) | producto en `decimal` |
| «de la cuota íntegra autonómica» | art. 11 ter.1 (`:513`) | `input regional_gross_tax` (money) | — |
| «si residen en municipios y entidades locales menores con población inferior a 3.000 habitantes» | art. 11 ter.1 (`:513`) | `input municipality_population` (integer) | `< 3000` |
| «cuyas sumas de la base imponible general y del ahorro» | art. 11 ter.2 (`:515`) | `input general_tax_base` + `input savings_tax_base` (money) | suma algebraica |
| «no superen los 30.000 euros en tributación individual y 55.000 euros en tributación conjunta» | art. 11 ter.2 (`:515`) | `input filing_mode` + `internal income_limit_met` | `<=` por modalidad |
| «no existirá ningún límite en las bases imponibles general y del ahorro siempre que … una población inferior a 3.000 habitantes y además: a) … numerosa, o b) sean ascendientes …» | art. 12 bis (`:709`) | `input large_family_title`, `input single_parent_with_two_children` + `internal article_12_bis_applies` | `< 3000 and (a or b)` |
| «la parte de la cuota íntegra autonómica que corresponda al contribuyente, proporcional a su base liquidable total» (Manual de Renta 2025, que la spec congela) | spec congelada | `input contributor_total_taxable_base`, `input family_unit_total_taxable_bases` + `internal attribution_share` | fracción en `[0, 1]` |
| deducción resultante | art. 11 ter.1 | `output small_municipality_residence_deduction` (money) | suelo `$0`, un solo redondeo |

## 2. Cómo se deducen los valores esperados

La única superficie que el scope publica es su deducción
(`small_municipality_residence_deduction`); las magnitudes `internal` de la spec congelada
(`article_12_bis_applies`, `attribution_share`, `income_limit_met`, `coefficient`) no son
afirmables desde un subscope, así que se comprueban **a través de la salida**, que es la única que
el consumidor ve. Cada bloque de este fichero aísla una de ellas.

De la letra del precepto salen cuatro operaciones y una puerta:

1. **El 15 % de la cuota íntegra autonómica** (art. 11 ter.1). El tipo es la fracción exacta `0.15`
   (`docs/CATALA_1X_SPEC.md` §2). El producto se compone en `decimal` y se convierte a `money` **una
   sola vez** (ADR 003 §3.c.1 y §3.d.1): la AEAT arrastra la cadena exacta y redondea al céntimo más
   próximo, mitad al alza. Es la regla que discriminan los casos 20 a 24 y el 30.
2. **La puerta de residencia** (art. 11 ter.1): «población **inferior** a 3.000 habitantes» es `<`.
   El valor exacto 3.000 queda fuera (ADR 003 §1.1, fila «inferior a U»).
3. **La puerta de renta** (art. 11 ter.2): «cuyas sumas … **no superen** los 30.000 euros en
   tributación individual y 55.000 euros en tributación conjunta» es `<=`, con el umbral elegido por
   `filing_mode`. El importe que se compara es la **suma algebraica** de las dos bases imponibles,
   tal como las publican los tickets de la Oleada 1 (que conservan el signo de una base negativa,
   ADR 003 §4.1): no es la suma de valores absolutos ni la base general sola.
4. **La excepción del art. 12 bis**: para el art. 11.ter «no existirá ningún límite en las bases
   imponibles general y del ahorro» cuando concurra residencia en municipio de población inferior a
   3.000 habitantes `and` (`large_family_title` `or` `single_parent_with_two_children`). La excepción
   **solo alcanza al límite de renta**: no sustituye la puerta de residencia del art. 11 ter.1 (caso
   17) ni duplica el importe (caso 19).
5. **El reparto en tributación conjunta** (fórmula del Manual que la spec congela): la fracción es
   `contributor_total_taxable_base ÷ family_unit_total_taxable_bases`, acotada en `[0, 1]`
   (ADR 003 §3.e.2), y se arrastra exacta hasta el producto final. En tributación individual la
   fracción no interviene: la cuota es toda del contribuyente (`attribution_share = 1`).

El suelo `$0` de la deducción (ADR 003 §4.1) hace que una cuota íntegra negativa —entrada fuera de
dominio— devuelva `$0.00` y no una minoración negativa (caso 35).

Las fronteras del ticket son tres: `$30,000.00`, `$55,000.00` y `3.000 habitantes`. Las dos primeras
se prueban en `u − 0,01`, `u` y `u + 0,01`; la tercera, que es un entero, en `2.999`, `3.000` y
`3.001` (no existe `2.999,99` habitantes). El punto `0` se prueba en `$0`, `$0.01` y en la cuota
íntegra `$0` (casos 25 a 27).

## 3. Cuentas a mano, caso por caso

Entradas comunes que no se mencionan en la fila: `filing_mode = Individual`,
`contributor_total_taxable_base = $0.00`, `family_unit_total_taxable_bases = $0.00`,
`large_family_title = false`, `single_parent_with_two_children = false`. En tributación individual
ninguna de las dos bases de la unidad familiar interviene en el cálculo, así que se dejan a `$0.00`:
si el módulo repartiera la cuota por ellas fuera de la conjunta, el caso lo delata.

| # | Caso | Cuota (`regional_gross_tax`) | Bases general / ahorro | Población | Modalidad | Cuenta a mano | Esperado |
| ---: | :--- | ---: | :--- | ---: | :--- | :--- | ---: |
| 01 | `Population_Below_By_One` | $2,000.00 | $20,000.00 / $0.00 | 2.999 | Individual | 2.999 < 3.000; suma 20.000 ≤ 30.000; 0,15 × 2.000,00 = 300,00 | $300.00 |
| 02 | `Population_Exact_Three_Thousand` | $2,000.00 | $20,000.00 / $0.00 | 3.000 | Individual | 3.000 no es «inferior a 3.000»: sin derecho | $0.00 |
| 03 | `Population_Above_By_One` | $2,000.00 | $20,000.00 / $0.00 | 3.001 | Individual | 3.001 > 3.000: sin derecho | $0.00 |
| 04 | `Individual_Below_By_One_Cent` | $2,000.00 | $29,999.99 / $0.00 | 2.999 | Individual | 29.999,99 ≤ 30.000; 0,15 × 2.000,00 | $300.00 |
| 05 | `Individual_Exact` | $2,000.00 | $30,000.00 / $0.00 | 2.999 | Individual | 30.000,00 = u, «no superen» lo incluye | $300.00 |
| 06 | `Individual_Above_By_One_Cent` | $2,000.00 | $30,000.01 / $0.00 | 2.999 | Individual | 30.000,01 > 30.000: sin derecho | $0.00 |
| 07 | `Individual_Limit_Sums_Both_Bases` | $2,000.00 | $25,000.00 / $5,000.00 | 2.999 | Individual | 25.000,00 + 5.000,00 = 30.000,00 = u | $300.00 |
| 08 | `Joint_Below_By_One_Cent` | $2,000.00 | $54,999.99 / $0.00 | 2.999 | Joint | 54.999,99 ≤ 55.000; reparto 50.000/100.000 = 0,5; 0,15 × 0,5 × 2.000,00 = 150,00 | $150.00 |
| 09 | `Joint_Exact` | $2,000.00 | $50,000.00 / $5,000.00 | 2.999 | Joint | 50.000,00 + 5.000,00 = 55.000,00 = u; 0,15 × 0,5 × 2.000,00 | $150.00 |
| 10 | `Joint_Above_By_One_Cent` | $2,000.00 | $55,000.01 / $0.00 | 2.999 | Joint | 55.000,01 > 55.000: sin derecho | $0.00 |
| 11 | `Joint_Ignores_Individual_Limit` | $2,000.00 | $40,000.00 / $0.00 | 2.999 | Joint | 40.000,00 ≤ 55.000 aunque exceda los 30.000 individuales | $150.00 |
| 12 | `Individual_Rejects_Joint_Threshold` | $2,000.00 | $55,000.00 / $0.00 | 2.999 | Individual | 55.000,00 > 30.000: el umbral de la conjunta no sirve aquí | $0.00 |
| 13 | `Large_Family_Excludes_Income_Limit` | $2,000.00 | $40,000.00 / $20,000.00 | 2.999 | Individual | suma 60.000 > 30.000, pero art. 12 bis a): 0,15 × 2.000,00 | $300.00 |
| 14 | `Single_Parent_Excludes_Income_Limit` | $2,000.00 | $40,000.00 / $20,000.00 | 2.999 | Individual | suma 60.000 > 30.000, pero art. 12 bis b) | $300.00 |
| 15 | `No_Title_Keeps_Income_Limit` | $2,000.00 | $40,000.00 / $20,000.00 | 2.999 | Individual | suma 60.000 > 30.000 y ninguna letra del art. 12 bis | $0.00 |
| 16 | `Both_Titles_No_Conflict` | $2,000.00 | $40,000.00 / $20,000.00 | 2.999 | Individual | a) y b) a la vez: son alternativas («o»), no dos supuestos en conflicto | $300.00 |
| 17 | `Large_Family_In_Town_Of_Three_Thousand` | $2,000.00 | $40,000.00 / $20,000.00 | 3.000 | Individual | 12 bis exige población < 3.000: el título no rescata el 3.000 | $0.00 |
| 18 | `Large_Family_Joint_Over_Joint_Limit` | $2,000.00 | $60,000.00 / $0.00 | 2.999 | Joint | 60.000 > 55.000, pero art. 12 bis a); 0,15 × 0,5 × 2.000,00 | $150.00 |
| 19 | `Large_Family_Under_Limit` | $2,000.00 | $10,000.00 / $0.00 | 2.999 | Individual | derecho por el art. 11 ter.2 y además 12 bis: un solo 15 % | $300.00 |
| 20 | `Rounding_Half_Up` | $1,234.57 | $0.00 / $0.00 | 2.999 | Individual | 0,15 × 1.234,57 = 185,1855 → 185,19 | $185.19 |
| 21 | `Rounding_Down` | $1,000.03 | $0.00 / $0.00 | 2.999 | Individual | 0,15 × 1.000,03 = 150,0045 → 150,00 | $150.00 |
| 22 | `Rounding_Up` | $2,000.07 | $0.00 / $0.00 | 2.999 | Individual | 0,15 × 2.000,07 = 300,0105 → 300,01 | $300.01 |
| 23 | `Rounding_Half_Cent_Ten_Cents` | $0.10 | $0.00 / $0.00 | 2.999 | Individual | 0,15 × 0,10 = 0,015 → mitad al alza → 0,02 | $0.02 |
| 24 | `Rounding_Half_Cent_Thirty_Cents` | $0.30 | $0.00 / $0.00 | 2.999 | Individual | 0,15 × 0,30 = 0,045 → 0,05 | $0.05 |
| 25 | `Zero_Gross_Tax` | $0.00 | $0.00 / $0.00 | 2.999 | Individual | derecho, pero 0,15 × 0,00 = 0,00 | $0.00 |
| 26 | `One_Cent_General_Base` | $2,000.00 | $0.01 / $0.00 | 2.999 | Individual | 0,01 ≤ 30.000; 0,15 × 2.000,00 | $300.00 |
| 27 | `One_Cent_Gross_Tax` | $0.01 | $0.00 / $0.00 | 2.999 | Individual | 0,15 × 0,01 = 0,0015 → 0,00 | $0.00 |
| 28 | `Joint_Two_Thirds_Share` | $2,000.00 | $20,000.00 / $0.00 | 2.999 | Joint | 66.666,67 ÷ 100.000,00 = 0,6666667; × 0,15 × 2.000,00 = 200,00001 → 200,00 | $200.00 |
| 29 | `Joint_Quarter_Share` | $2,000.00 | $20,000.00 / $0.00 | 2.999 | Joint | 25.000,00 ÷ 100.000,00 = 0,25; 0,15 × 0,25 × 2.000,00 = 75,00 | $75.00 |
| 30 | `Joint_Single_Conversion` | $1,234.57 | $20,000.00 / $0.00 | 2.999 | Joint | 0,15 × 0,5 × 1.234,57 = 92,59275 → 92,59 (dos redondeos darían 92,60) | $92.59 |
| 31 | `Joint_Zero_Contributor` | $2,000.00 | $20,000.00 / $0.00 | 2.999 | Joint | contribuyente con base 0,00: fracción 0; 0,15 × 0 × 2.000,00 | $0.00 |
| 32 | `Joint_Full_Attribution` | $2,000.00 | $20,000.00 / $0.00 | 2.999 | Joint | 100.000 ÷ 100.000 = 1; 0,15 × 1 × 2.000,00 | $300.00 |
| 33 | `Joint_Share_Clamped_Above_One` | $2,000.00 | $20,000.00 / $0.00 | 2.999 | Joint | 150.000 ÷ 100.000 = 1,5, acotada en 1 (ADR 003 §3.e.2) | $300.00 |
| 34 | `Joint_Negative_Contributor_Clamped` | $2,000.00 | $20,000.00 / $0.00 | 2.999 | Joint | −5.000 ÷ 100.000 = −0,05, acotada en 0 | $0.00 |
| 35 | `Negative_Gross_Tax_Floor` | −$1,234.56 | $20,000.00 / $0.00 | 2.999 | Individual | 0,15 × (−1.234,56) = −185,184 → suelo `$0` (ADR 003 §4.1) | $0.00 |
| 36 | `Negative_General_Base` | $2,000.00 | −$1,234.56 / $0.00 | 2.999 | Individual | suma −1.234,56 ≤ 30.000; 0,15 × 2.000,00 | $300.00 |
| 37 | `Negative_Savings_Base` | $2,000.00 | $0.00 / −$1,234.56 | 2.999 | Individual | suma −1.234,56 ≤ 30.000 | $300.00 |
| 38 | `Negative_General_Offsets_Savings_Below_Limit` | $2,000.00 | −$20,000.00 / $49,999.99 | 2.999 | Individual | −20.000,00 + 49.999,99 = 29.999,99 ≤ 30.000 | $300.00 |
| 39 | `Negative_General_Offsets_Savings_Above_Limit` | $2,000.00 | −$20,000.00 / $50,000.01 | 2.999 | Individual | −20.000,00 + 50.000,01 = 30.000,01 > 30.000 | $0.00 |
| 40 | `Zero_Family_Bases_Individual` | $2,000.00 | $20,000.00 / $0.00 | 2.999 | Individual | divisor de la unidad familiar a 0,00: en individual no interviene | $300.00 |

Las filas 28, 29, 30, 31, 32, 33 y 34 llevan `contributor_total_taxable_base` y
`family_unit_total_taxable_bases` propios; el resto de filas en conjunta usan
`contributor_total_taxable_base = $50,000.00` y `family_unit_total_taxable_bases = $100,000.00`
(fracción 0,5), salvo donde la fila dice otra cosa.

## 4. Fronteras de los umbrales

| Umbral `u` | Dónde | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $30,000.00 (suma de bases, individual) | art. 11 ter.2 (`:515`) | $29,999.99 cumple | $30,000.00 cumple | $30,000.01 no cumple | 04, 05, 06 |
| $55,000.00 (suma de bases, conjunta) | art. 11 ter.2 (`:515`) | $54,999.99 cumple | $55,000.00 cumple | $55,000.01 no cumple | 08, 09, 10 |
| 3.000 habitantes | art. 11 ter.1 (`:513`) y art. 12 bis (`:709`) | 2.999 cumple | 3.000 no cumple | 3.001 no cumple | 01, 02, 03 |

«No superen» es `<=` (ADR 003 §1.1) y «población inferior a 3.000» es `<`: el umbral de renta
pertenece al lado que cumple y el de población al que no. En población la frontera no tiene céntimos
—es un entero— y por eso el punto inferior es `2.999`.

## 5. Clases de borde declaradas por el ticket

- `negative_money`: casos 35 a 39, con importes negativos literales (−$1,234.56, −$20,000.00).
- `zero_divisor`: caso 40, con `family_unit_total_taxable_bases` a `$0` en una modalidad en la que
  el divisor no interviene; en tributación conjunta un denominador a `$0` es un error del llamador,
  no un supuesto regulado (ADR 003 §4.5 y notas del backlog), y por eso no se le asigna importe.

El ticket no declara listas ni fechas: `empty_and_singleton_list` y `boundary_dates` no aplican.

## 6. Puerta de residencia — «población inferior a 3.000 habitantes» (art. 11 ter.1, `:513`)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Population_Below_By_One:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Population_Below_By_One:
  # 2.999 habitantes es «inferior a 3.000»: 0,15 × 2.000,00 = 300,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Population_Exact_Three_Thousand:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Population_Exact_Three_Thousand:
  # El umbral exacto no cumple: «población inferior a 3.000» es `<` (ADR 003 §1.1), y el art. 12 bis
  # repite «inferior a 3.000». Sin derecho, aunque la renta esté muy por debajo del límite.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 3000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Population_Above_By_One:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Population_Above_By_One:
  # 3.001 habitantes: el punto superior de la frontera de población.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 3001
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 7. Límite de renta en tributación individual — 30.000,00 euros (art. 11 ter.2, `:515`)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Individual_Below_By_One_Cent:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Individual_Below_By_One_Cent:
  # 29.999,99 = u − 0,01 ≤ 30.000; 0,15 × 2.000,00 = 300,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Individual_Exact:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Individual_Exact:
  # 30.000,00 = u exacto: «no superen los 30.000 euros» incluye el importe exacto.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Individual_Above_By_One_Cent:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Individual_Above_By_One_Cent:
  # 30.000,01 = u + 0,01 supera el límite: la deducción no se aplica.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Individual_Limit_Sums_Both_Bases:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Individual_Limit_Sums_Both_Bases:
  # «las sumas de la base imponible general y del ahorro»: 25.000,00 + 5.000,00 = 30.000,00 = u.
  # Ninguna de las dos bases llega sola al umbral y la suma sí lo agota: se cumple por el `<=` y la
  # deducción es el 15 % íntegro de la cuota.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

## 8. Límite de renta en tributación conjunta — 55.000,00 euros (art. 11 ter.2, `:515`)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Below_By_One_Cent:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Below_By_One_Cent:
  # 54.999,99 ≤ 55.000; reparto 50.000,00 ÷ 100.000,00 = 0,5; 0,15 × 0,5 × 2.000,00 = 150,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $50,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Exact:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Exact:
  # 50.000,00 + 5.000,00 = 55.000,00 = u exacto de la conjunta; 0,15 × 0,5 × 2.000,00 = 150,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $50,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Above_By_One_Cent:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Above_By_One_Cent:
  # 55.000,01 = u + 0,01 supera el límite de la declaración conjunta.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $50,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Ignores_Individual_Limit:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Ignores_Individual_Limit:
  # 40.000,00 excede los 30.000 individuales pero no los 55.000 de la conjunta: el umbral se elige
  # por `filing_mode`. 0,15 × 0,5 × 2.000,00 = 150,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $50,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Individual_Rejects_Joint_Threshold:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Individual_Rejects_Joint_Threshold:
  # El umbral de la conjunta no sirve en individual: 55.000,00 > 30.000 y no hay título del
  # art. 12 bis, así que la deducción es 0.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 9. Art. 12 bis — exclusión del límite de renta y su cadena de excepciones (`:709`)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Large_Family_Excludes_Income_Limit:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Large_Family_Excludes_Income_Limit:
  # Suma 60.000,00 > 30.000, pero «no existirá ningún límite» (art. 12 bis a): 0,15 × 2.000,00.
  # Es el caso que prueba que el art. 12 bis prevalece sobre el apartado 2 del art. 11 ter.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Single_Parent_Excludes_Income_Limit:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Single_Parent_Excludes_Income_Limit:
  # La letra b) del art. 12 bis produce el mismo efecto que la a), por separado.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_No_Title_Keeps_Income_Limit:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_No_Title_Keeps_Income_Limit:
  # Sin ninguna de las dos letras, el límite del art. 11 ter.2 sigue en pie: 60.000 > 30.000.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Both_Titles_No_Conflict:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Both_Titles_No_Conflict:
  # Las dos letras del art. 12 bis se unen con «o»: son alternativas, no dos supuestos que se
  # excluyan. Un módulo que las modelara como dos `exception` hermanas del mismo `label` haría
  # saltar un Conflict con las dos a la vez (AGENTS.md §1.2); aquí deben encadenarse y dar 300,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals true
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Large_Family_In_Town_Of_Three_Thousand:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Large_Family_In_Town_Of_Three_Thousand:
  # El art. 12 bis exige también «una población inferior a 3.000 habitantes»: el título de familia
  # numerosa no rescata un municipio de 3.000 habitantes ni crea un derecho que el art. 11 ter.1 no
  # reconoce. 0,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Large_Family_Joint_Over_Joint_Limit:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Large_Family_Joint_Over_Joint_Limit:
  # El art. 12 bis quita los dos límites, también el de la conjunta: 60.000 > 55.000 y aun así
  # 0,15 × 0,5 × 2.000,00 = 150,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $50,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Large_Family_Under_Limit:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Large_Family_Under_Limit:
  # Derecho por el art. 11 ter.2 y además por el art. 12 bis: sigue habiendo una sola deducción del
  # 15 %, no dos acumuladas. 0,15 × 2.000,00 = 300,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

## 10. Redondeo único del 15 % (ADR 003 §3.c.1 y §3.d.1)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Rounding_Half_Up:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Rounding_Half_Up:
  # 0,15 × 1.234,57 = 185,1855 → una sola conversión a `money`, al céntimo más próximo: 185,19.
  definition result.regional_gross_tax equals $1,234.57
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $185.19
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Rounding_Down:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Rounding_Down:
  # 0,15 × 1.000,03 = 150,0045 → 150,00: la fracción por debajo del medio céntimo no sube.
  definition result.regional_gross_tax equals $1,000.03
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Rounding_Up:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Rounding_Up:
  # 0,15 × 2.000,07 = 300,0105 → 300,01: el céntimo de más aparece solo si no se trunca.
  definition result.regional_gross_tax equals $2,000.07
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Rounding_Half_Cent_Ten_Cents:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Rounding_Half_Cent_Ten_Cents:
  # Medio céntimo exacto: 0,15 × 0,10 = 0,015 → mitad al alza → 0,02 (ADR 003 §3.d.1: no se trunca).
  definition result.regional_gross_tax equals $0.10
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Rounding_Half_Cent_Thirty_Cents:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Rounding_Half_Cent_Thirty_Cents:
  # Segundo medio céntimo exacto: 0,15 × 0,30 = 0,045 → 0,05. Con truncamiento daría 0,04 en los dos
  # casos de medio céntimo, y con el redondeo por operación variaría según el orden.
  definition result.regional_gross_tax equals $0.30
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.05
```

## 11. Punto cero y el céntimo siguiente

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Zero_Gross_Tax:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Zero_Gross_Tax:
  # Cuota íntegra autonómica de 0,00 y las dos bases a 0,00: hay derecho (0 ≤ 30.000) pero el 15 %
  # de 0,00 es 0,00.
  definition result.regional_gross_tax equals $0.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_One_Cent_General_Base:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_One_Cent_General_Base:
  # El céntimo siguiente del suelo de la base: 0,01 ≤ 30.000 y la deducción es el 15 % íntegro.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_One_Cent_Gross_Tax:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_One_Cent_Gross_Tax:
  # 0,15 × 0,01 = 0,0015 → 0,00: el céntimo de cuota no llega ni al medio céntimo de deducción.
  definition result.regional_gross_tax equals $0.01
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 12. Reparto en tributación conjunta — fracción en `[0, 1]`

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Two_Thirds_Share:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Two_Thirds_Share:
  # Fracción no exacta: 66.666,67 ÷ 100.000,00 = 0,6666667; 0,15 × 0,6666667 × 2.000,00 =
  # 200,00001 → 200,00. La fracción se arrastra exacta, sin redondearla antes de multiplicar.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $66,666.67
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Quarter_Share:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Quarter_Share:
  # 25.000,00 ÷ 100.000,00 = 0,25; 0,15 × 0,25 × 2.000,00 = 75,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $25,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Single_Conversion:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Single_Conversion:
  # El caso que separa el redondeo único del redondeo por operación: 0,15 × 1.234,57 = 185,1855 y
  # × 0,5 = 92,59275 → 92,59 en una sola conversión. Redondear primero la cuota (185,19) y luego
  # multiplicar daría 92,595 → 92,60 (ADR 003 §3.c.1 y §3.d.1).
  definition result.regional_gross_tax equals $1,234.57
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $50,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $92.59
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Zero_Contributor:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Zero_Contributor:
  # El contribuyente no aporta base liquidable a la unidad (0,00 ÷ 100.000,00 = 0): no le corresponde
  # parte de la cuota y su deducción es 0,00, aunque la unidad tenga derecho.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Full_Attribution:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Full_Attribution:
  # Un solo contribuyente con base en la unidad: 100.000 ÷ 100.000 = 1; 0,15 × 1 × 2.000,00 = 300,00,
  # el mismo importe que en tributación individual.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $100,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Share_Clamped_Above_One:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Share_Clamped_Above_One:
  # Entrada fuera de la precondición del llamador (la base del contribuyente no puede superar la de
  # la unidad). La fracción que prorratea se acota en [0, 1] (ADR 003 §3.e.2): 1,5 → 1 y la
  # deducción es 300,00, no 450,00, que sería más que el 15 % de la cuota.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $150,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Joint_Negative_Contributor_Clamped:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Joint_Negative_Contributor_Clamped:
  # Una base liquidable negativa (art. 48.a LIRPF: el signo se conserva) daría una fracción de −0,05;
  # acotada en 0 (ADR 003 §3.e.2) la deducción es 0,00, nunca negativa.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals -$5,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 13. Clase `negative_money`: importes negativos y el suelo `$0` (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Negative_Gross_Tax_Floor:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Negative_Gross_Tax_Floor:
  # Cuota íntegra negativa (entrada fuera de dominio): 0,15 × (−1.234,56) = −185,184. Una deducción
  # en cuota es una minoración y nunca es negativa: se acota en $0 (ADR 003 §4.1).
  definition result.regional_gross_tax equals -$1,234.56
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Negative_General_Base:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Negative_General_Base:
  # Base imponible general negativa: −1.234,56 ≤ 30.000, el límite se cumple y la deducción es el
  # 15 % de la cuota.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals -$1,234.56
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Negative_Savings_Base:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Negative_Savings_Base:
  # El mismo importe negativo en la base del ahorro: −1.234,56 ≤ 30.000 y 0,15 × 2.000,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals -$1,234.56
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Negative_General_Offsets_Savings_Below_Limit:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Negative_General_Offsets_Savings_Below_Limit:
  # La suma es algebraica: −20.000,00 + 49.999,99 = 29.999,99 ≤ 30.000 y hay deducción. Con el valor
  # absoluto de la base general (20.000,00 + 49.999,99 = 69.999,99) el caso fallaría.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $49,999.99
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Negative_General_Offsets_Savings_Above_Limit:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Negative_General_Offsets_Savings_Above_Limit:
  # El mismo juego con un céntimo más de ahorro: −20.000,00 + 50.000,01 = 30.000,01 > 30.000, así
  # que la frontera del límite se mide sobre la suma algebraica también con bases negativas.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $50,000.01
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 14. Clase `zero_divisor`: divisor de la unidad familiar a `$0`

```catala
#[test]
declaration scope Test_Oracle_Extremadura_Small_Mun_Zero_Family_Bases_Individual:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_Oracle_Extremadura_Small_Mun_Zero_Family_Bases_Individual:
  # En tributación individual el reparto del Manual no se aplica y `family_unit_total_taxable_bases`
  # no es divisor de nada: con las dos bases de la unidad a 0,00 la deducción es el 15 % íntegro de la
  # cuota, 300,00. En tributación conjunta un denominador a 0,00 es un error del llamador y no un
  # supuesto regulado (ADR 003 §4.5; notas del backlog), así que no se le asigna importe.
  definition result.regional_gross_tax equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

## 15. Nota sobre la escala autonómica

Este ticket no contiene ninguna escala: la cuota íntegra autonómica entra como `money` desde
`W2-EX-01` (art. 73 LIRPF), de modo que los límites de tramo y la coherencia de la columna «cuota
íntegra» del cuadro del BOE (ADR 003 §1.2) se prueban en el oracle del ticket de la escala, no aquí.
Lo que sí se fija aquí es que el 15 % se aplica sobre la **cuota íntegra autonómica**, no sobre la
cuota líquida ni sobre la parte estatal: por eso ningún caso de este fichero recibe la cuota líquida
y el importe esperado es siempre `0,15 × regional_gross_tax` (ponderado por la fracción de reparto).

## 16. Resumen de cobertura

- Fronteras de los tres umbrales del backlog: $30,000.00 (casos 04–06, más 07 con la suma de las dos
  bases), $55,000.00 (08–10) y 3.000 habitantes (01–03).
- Punto `0`: `$0` (25), `$0.01` (26) y la cuota `$0.01` (27).
- Art. 12 bis: prevalencia sobre el art. 11 ter.2 (13, 14, 18), no prevalencia cuando falta la
  residencia (17), no duplicación del importe (19) y convivencia de las dos letras sin `Conflict`
  (16).
- Redondeo único con fracción de céntimo: 20, 21, 22, 23, 24 y 30.
- Reparto en conjunta: fracción en `[0, 1]` (28, 29, 30, 31, 32, 33, 34).
- Clases de borde: `negative_money` (35–39) y `zero_divisor` (40).
