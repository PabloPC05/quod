> Using Extremadura_primary_housing_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-EX-05 Deducciones por adquisición de vivienda para jóvenes y víctimas del terrorismo y por arrendamiento de vivienda habitual

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso. No procede de
ninguna ejecución y no se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §5.2): si un caso
falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con el cierre JSON
del ticket sin ajustar el caso.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículos 8 (líneas 263-282), 9 (líneas 293-336),
12 (líneas 693-703), 12 bis (líneas 705-725) y 13.1.f) (línea 737). La interfaz que se prueba es
la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/extremadura.json`, huella
`894da3891f242f3980d26f7bba6f5ef6ab380ee5557d6523d97edff446ead81c`.

## 0. Texto fijado (cita literal de los pasajes que resuelven los casos)

### Artículo 8

```text
###### Artículo 8. Deducción autonómica por adquisición de vivienda para jóvenes y para víctimas del terrorismo con residencia en la Comunidad Autónoma de Extremadura.

1\. Los contribuyentes podrán deducirse el 6 % de las cantidades satisfechas en el período impositivo por la adquisición o rehabilitación de una vivienda calificada como vivienda protegida con precio máximo legal situada en el territorio de la Comunidad Autónoma de Extremadura, que constituya o vaya a constituir su vivienda habitual, con excepción hecha de la parte de las mismas correspondientes a intereses, siempre que cumplan los siguientes requisitos:

a) Que el contribuyente tenga su residencia habitual en la Comunidad Autónoma de Extremadura.

b) Que a la fecha de devengo del impuesto el contribuyente tenga menos de 36 años.

c) Que se trate de su primera vivienda.

d) Que la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros en caso de tributación individual y a 55.000 euros en caso de tributación conjunta.

2\. Los conceptos de adquisición, rehabilitación, vivienda habitual, base de deducción y su límite máximo, serán los fijados por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual.

4\. El porcentaje de deducción será del 10 % en el caso de que la vivienda adquirida o rehabilitada se encuentre situada en alguno de los municipios o entidades locales menores de Extremadura con población inferior a 3.000 habitantes.

En estos casos, no será exigible que la vivienda objeto de adquisición o rehabilitación esté calificada como vivienda protegida con precio máximo legal.

5\. A la misma deducción y con los mismos requisitos establecidos en los párrafos anteriores, sin que ambas puedan simultanearse, tendrán derecho las personas que tengan la condición de víctimas del terrorismo o, en su defecto y por este orden, su cónyuge o pareja de hecho o los hijos que vinieran conviviendo con las mismas, sin que sea de aplicación el límite de edad reflejado en el párrafo segundo del apartado 1 de este artículo.
```

### Artículo 9

```text
###### Artículo 9. Deducción autonómica por arrendamiento de vivienda habitual.

1\. El contribuyente podrá aplicar sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas una deducción del 30 % de las cantidades satisfechas en el período impositivo en concepto de alquiler de su vivienda habitual, con el límite de 1.000 euros anuales, siempre y cuando se cumplan los requisitos siguientes:

a) Que concurra en el contribuyente, alguna de las siguientes circunstancias:

1.ª Que tenga en la fecha del devengo del impuesto menos de treinta y seis años cumplidos.

2.ª Que forme parte de una familia que tenga la consideración legal de numerosa o sea ascendiente separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

3.ª Que padezca una discapacidad con un grado reconocido igual o superior al 65 %, o esté judicialmente incapacitado o se haya establecido la curatela representativa del contribuyente.

b) Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por el mismo y localizada dentro del territorio de la Comunidad Autónoma de Extremadura.

c) Que se haya satisfecho por el arrendamiento y, en su caso, por sus prórrogas el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, o, en su caso, se justifique la exención de dicho impuesto.

d) Que el contribuyente no tenga derecho durante el mismo período impositivo a deducción alguna por inversión en vivienda habitual.

e) Que ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares del pleno dominio o de un derecho real de uso o disfrute de otra vivienda situada a menos de 75 kilómetros de la vivienda arrendada.

f) Que la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.

2\. El porcentaje de deducción será también del 30 % con el límite de 1.500 euros, en caso de alquiler de vivienda habitual en el medio rural.

A efectos de esta ley tendrá la consideración de vivienda en el medio rural aquella que se encuentre en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes.

3\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos bienes para un mismo período impositivo, su importe se prorrateará entre ellos por partes iguales.
```

### Artículo 12 bis y artículo 13.1.f)

```text
###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.
```

```text
f) Se considera que el contribuyente adquiere una primera vivienda cuando no dispusiera, ni hubiera dispuesto, de ningún derecho de plena propiedad igual o superior al 50 % sobre otra vivienda.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **Dos vías independientes, sin escala.** El art. 8 es «tipo × base con base máxima» y el art. 9
   es «30 % × base con límite en euros». Ninguno de los dos *scopes* recibe una escala ni una
   lista, así que no hay tramos ni columna «Cuota íntegra» que contrastar (esa comprobación
   corresponde al ticket de escala autonómica). `zero_divisor_fields` está vacío, pero el art. 9.3
   introduce un divisor real, `taxpayers_sharing_deduction`, que se prueba en §9.
2. **Un solo redondeo** (ADR 003 §3.d.1): el producto se calcula en `decimal` y se convierte a
   `money` una sola vez, al céntimo más próximo y mitad al alza. El art. 9.3 se modela como
   `prorated_maximum_deduction`, es decir, se prorratea **el límite** y no el producto (Manual
   práctico de Renta 2025 y nota D-5 del Planner): `min(30 % × alquiler; límite ÷ n.º de
   contribuyentes)`.
3. **Desigualdades** (ADR 003 §1.1):
   - «no sea superior a 30.000 / 55.000 euros» → `<=`: el umbral exacto cumple y un céntimo más no
     (§5 y §6).
   - «menos de 36 años» → `completed_age <= 35`: 35 años cumplidos cumple y 36 no (§4 y §7).
   - «grado reconocido igual o superior al 65 %» → `AtLeast65` cumple; `Between33And65` no (§7).
   - «población inferior a 3.000 habitantes» → `population < 3000`: 2.999 cumple, 3.000 no (§3,
     §7 y §10).
   - «a menos de 75 kilómetros» es un hecho acreditado booleano del llamador
     (`no_other_dwelling_within_75_km`): se prueba que `false` frena la deducción (§7).
4. **El tope del art. 8.2 es una base máxima de 9.040,00 euros** (remisión a la normativa estatal
   de 2012, Manual de Renta 2025 y nota D-4 del Planner). Se aplica **antes** del producto:
   `tipo × min(cantidades; 9.040,00)`. No hay un segundo tope en euros sobre el resultado.
5. **El art. 8.4 no solo cambia el tipo al 10 %: también exime de la calificación de vivienda
   protegida** («no será exigible que la vivienda … esté calificada como vivienda protegida»). Por
   eso los casos rurales usan `protected_housing_with_maximum_legal_price = false` y aun así
   deducen. Los demás requisitos del art. 8.1 (residencia, edad o víctima, primera vivienda y
   renta, con la excepción del art. 12 bis) siguen siendo exigibles.
6. **Art. 8.5: la víctima del terrorismo no cumple la edad, pero sí todo lo demás.** El texto dice
   «con los mismos requisitos … sin que sea de aplicación el límite de edad», de modo que se prueba
   que la condición de víctima rescata la edad (§4) y que no rescata la residencia (§4).
7. **Art. 12 bis: excepción de renta solo si concurren población y familia.** No hay límite de
   bases cuando la población es inferior a 3.000 habitantes **y** además hay familia numerosa o
   ascendiente con dos hijos. Basta que falle uno de los dos para que el límite vuelva a morder
   (§6 y §10). La población es un único dato del contrato: el Planner lo documenta como población
   del municipio de residencia (art. 12 bis) y, en el art. 8.4 y el art. 9.2, del municipio de la
   vivienda; esta simplificación del contrato se registra como decisión en el cierre JSON.
8. **Topes del art. 9 posteriormente al producto**: 1.000 euros anuales (art. 9.1) o 1.500 euros en
   medio rural (art. 9.2), aplicados con `Money.min` sobre el importe ya calculado. Acotar la base
   del alquiler daría resultados distintos y no es lo que dice el texto (§8).
9. **Hechos acreditados del llamador** (ADR 003 §4.2): la calificación de vivienda protegida, la
   condición de víctima, la primera vivienda, el pago o exención del ITP/AJD, la ausencia de
   derecho a la deducción por inversión en vivienda y la ausencia de otra vivienda a menos de
   75 km llegan como booleanos. Lo que se prueba es que cada uno **frena** la deducción.

## 2. Cálculo a mano del art. 8 (6 % y 10 % con base máxima de 9.040,00)

Con población igual o superior a 3.000 y vivienda protegida, tipo 6 %:
`0,06 × min(cantidades; 9.040,00)`.

| Cantidades | 6 % sin tope | ¿Muerde la base máxima? | Esperado |
| ---: | ---: | :--- | ---: |
| `$5,000.00` | 300,0000 | no | `$300.00` |
| `$9,039.99` | 542,3994 | no (u − 0,01) | `$542.40` |
| `$9,040.00` | 542,4000 | no (u) | `$542.40` |
| `$9,040.01` | 542,4006 | sí, pero el céntimo coincide (u + 0,01) | `$542.40` |
| `$9,040.10` | 542,4060 → 542,41 | sí, y el céntimo cambia | `$542.40` |
| `$10,000.00` | 600,0000 | sí | `$542.40` |

La fila `$9,040.10` discrimina que el tope se aplica sobre la base y no sobre el resultado: sin
tope daría 542,41.

Con población inferior a 3.000 y vivienda no protegida, tipo 10 %:
`0,10 × min(cantidades; 9.040,00)`.

| Cantidades | 10 % | Esperado |
| ---: | ---: | ---: |
| `$5,000.00` | 500,0000 | `$500.00` |
| `$9,040.00` | 904,0000 | `$904.00` |

## 3. Cálculo a mano del art. 9 (30 % con límites de 1.000 y 1.500 euros)

`min(0,30 × alquiler; límite)`, con límite `$1,000.00` general o `$1,500.00` rural
(población inferior a 3.000).

| Alquiler | 30 % | Límite 1.000 | Límite 1.500 |
| ---: | ---: | ---: | ---: |
| `$2,000.00` | 600,0000 | `$600.00` | `$600.00` |
| `$3,333.30` | 999,9900 | `$999.99` | `$999.99` |
| `$3,333.33` | 999,9990 → 1.000,00 | `$1,000.00` | `$1,000.00` |
| `$4,000.00` | 1.200,0000 | `$1,000.00` | `$1,200.00` |
| `$4,999.90` | 1.499,9700 | `$1,000.00` | `$1,499.97` |
| `$5,000.00` | 1.500,0000 | `$1,000.00` | `$1,500.00` |
| `$5,000.04` | 1.500,0120 → 1.500,01 | `$1,000.00` | `$1,500.00` |
| `$6,000.00` | 1.800,0000 | `$1,000.00` | `$1,500.00` |

La fila `$5,000.04` es la que discrimina que el límite rural se aplica sobre el importe de la
deducción y no sobre la base del alquiler: sin límite daría 1.500,01 y acotando la base en
5.000,00 daría 1.500,00, pero por una razón distinta.

## 4. Art. 8.1.b) y 8.5 — frontera de 36 años y exención de edad de las víctimas

| Nacimiento | Devengo | Edad | Vía | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| `\|1991-01-01\|` | `\|2026-12-31\|` | 35 | menor de 36 (35 < 36) | `$300.00` |
| `\|1990-12-31\|` | `\|2026-12-31\|` | 36 | ni menor de 36 ni víctima | `$0.00` |
| `\|1966-01-01\|` | `\|2026-12-31\|` | 60 | víctima del terrorismo, edad exenta | `$300.00` |

Base `$5,000.00`, vivienda protegida, población 5.000.

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Age_35_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Age_35_300_00:
  # Nacido el 01-01-1991: el 31-12-2026 tiene 35 años cumplidos y «menos de 36» se cumple.
  # 5.000,00 × 0,06 = 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Age_36_Exact_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Age_36_Exact_0_00:
  # Nacido el 31-12-1990: el 31-12-2026 cumple 36 años y deja de ser «menor de 36» ese mismo
  # día (ADR 003 §1.3). Sin condición de víctima → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Victim_Age_Exempt_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Victim_Age_Exempt_300_00:
  # Art. 8.5: 60 años cumplidos, pero víctima del terrorismo; el límite de edad no se aplica y se
  # exige todo lo demás. 5.000,00 × 0,06 = 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1966-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals true
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Victim_No_Residence_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Victim_No_Residence_0_00:
  # Art. 8.5 no exime del requisito de residencia habitual en Extremadura (art. 8.1.a): víctima y
  # menor de edad, pero sin residencia → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals true
  definition result.residence_in_extremadura equals false
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```

## 5. Art. 8.1.c), 8.1.d) y 8.2 — primera vivienda, base máxima y límites de renta

Base `$5,000.00`: 5.000,00 × 0,06 = 300,00.

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_First_Housing_False_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_First_Housing_False_0_00:
  # Art. 8.1.c) y 13.1.f): no es primera vivienda → 0,00 aunque todo lo demás concurra.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Residence_False_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Residence_False_0_00:
  # Art. 8.1.a): sin residencia habitual en Extremadura → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals false
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Base_9039_99_542_40:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Base_9039_99_542_40:
  # u − 0,01 de la base máxima: 9.039,99 × 0,06 = 542,3994 → 542,40.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,039.99
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Base_9040_00_542_40:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Base_9040_00_542_40:
  # u de la base máxima: 9.040,00 × 0,06 = 542,40 exactos.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Base_9040_01_542_40:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Base_9040_01_542_40:
  # u + 0,01: 9.040,01 × 0,06 = 542,4006 → 542,40; la base se acota en 9.040,00 y el céntimo
  # coincide.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.01
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Base_Maximum_Bites_542_40:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Base_Maximum_Bites_542_40:
  # 9.040,10 × 0,06 = 542,406 → 542,41 sin tope; con la base acotada en 9.040,00 → 542,40.
  # Es el caso que discrimina si el tope es una base máxima (art. 8.2) o un tope del resultado.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.10
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Amount_10000_542_40:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Amount_10000_542_40:
  # 10.000,00 × 0,06 = 600,00 sin tope; acotada la base → 542,40.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $10,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Income_Individual_29999_99_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Income_Individual_29999_99_300_00:
  # u − 0,01 del límite individual: 20.000,00 + 9.999,99 = 29.999,99 «no es superior» a 30.000 →
  # cumple. 5.000,00 × 0,06 = 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Income_Individual_30000_00_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Income_Individual_30000_00_300_00:
  # u del límite individual: 20.000,00 + 10.000,00 = 30.000,00, exactamente el umbral del
  # art. 8.1.d); «no sea superior» → cumple → 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Income_Individual_30000_01_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Income_Individual_30000_01_0_00:
  # u + 0,01 del límite individual: 20.000,00 + 10.000,01 = 30.000,01 supera el umbral → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Income_Joint_54999_99_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Income_Joint_54999_99_300_00:
  # u − 0,01 del límite conjunto: 50.000,00 + 4.999,99 = 54.999,99 ≤ 55.000 → cumple → 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Income_Joint_55000_00_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Income_Joint_55000_00_300_00:
  # u del límite conjunto: 50.000,00 + 5.000,00 = 55.000,00 exactos → cumple → 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Income_Joint_55000_01_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Income_Joint_55000_01_0_00:
  # u + 0,01 del límite conjunto: 50.000,00 + 5.000,01 = 55.000,01 supera el umbral → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Income_Joint_Band_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Income_Joint_Band_300_00:
  # 25.000,00 + 5.000,01 = 30.000,01: supera el umbral individual pero cabe en el conjunto
  # (55.000,00); el umbral se elige por filing_mode → 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```

## 6. Art. 8.4 y art. 12 bis — 3.000 habitantes y exclusión del límite de renta

La población se prueba en 2.999 (u − 1), 3.000 (u) y 3.001 (u + 1). El art. 8.4 exige
«población inferior a 3.000» y el art. 12 bis, la misma condición más familia numerosa o
ascendiente con dos hijos.

| Población | Protegida | Familia (12 bis) | Renta individual | Tipo | Esperado |
| ---: | :--- | :--- | ---: | ---: | ---: |
| 2.999 | no | no aplica | 25.000,00 | 10 % | `$500.00` (base 5.000) |
| 2.999 | no | no aplica | 25.000,00 | 10 % | `$904.00` (base 9.040) |
| 3.000 | no | no aplica | 25.000,00 | — | `$0.00` (no protegida) |
| 3.001 | no | no aplica | 25.000,00 | — | `$0.00` (no protegida) |
| 2.999 | no | numerosa | 60.000,00 | 10 % | `$500.00` (sin límite de renta) |
| 2.999 | sí | ascendiente | 60.000,00 | 10 % | `$500.00` (sin límite de renta) |
| 3.000 | sí | numerosa | 60.000,00 | 6 % | `$0.00` (vuelve el límite de renta) |
| 2.999 | sí | ninguna | 60.000,00 | — | `$0.00` (vuelve el límite de renta) |

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Population_2999_Protected_False_500_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Population_2999_Protected_False_500_00:
  # 2.999 < 3.000: art. 8.4, tipo 10 % y no se exige vivienda protegida. 5.000,00 × 0,10 = 500,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Population_2999_Base_9040_904_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Population_2999_Base_9040_904_00:
  # 2.999: tipo 10 % sobre la base máxima. 9.040,00 × 0,10 = 904,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $904.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Population_3000_Protected_False_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Population_3000_Protected_False_0_00:
  # u de población: 3.000 exactos no son «inferior a 3.000» → no hay tipo del 10 % ni exención de
  # la calificación; sin vivienda protegida → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Population_3001_Protected_False_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Population_3001_Protected_False_0_00:
  # u + 1 de población: 3.001 habitantes, fuera del medio rural y sin vivienda protegida → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Twelve_Bis_Large_Family_500_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Twelve_Bis_Large_Family_500_00:
  # Art. 12 bis: población 2.999 y familia numerosa → no hay límite de bases (renta 60.000,00).
  # Art. 8.4: tipo 10 % y sin exigir vivienda protegida. 5.000,00 × 0,10 = 500,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Twelve_Bis_Single_Parent_500_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Twelve_Bis_Single_Parent_500_00:
  # Art. 12 bis.b): población 2.999 y ascendiente con dos hijos → sin límite de renta. Tipo 10 %
  # (art. 8.4) sobre 5.000,00 = 500,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.young_or_terrorism_victim_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Twelve_Bis_Population_3000_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Twelve_Bis_Population_3000_0_00:
  # Con 3.000 habitantes no hay exclusión del art. 12 bis (exige «inferior a 3.000»), así que el
  # límite individual de 30.000,00 vuelve a morder con renta 60.000,00 → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Twelve_Bis_No_Family_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Twelve_Bis_No_Family_0_00:
  # Población 2.999 pero sin familia numerosa ni ascendiente con dos hijos: el art. 12 bis exige
  # las dos cosas, vuelve el límite de renta y con 60.000,00 → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```

## 7. Art. 8 — clases de borde y fechas límite

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Negative_Amount_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Negative_Amount_0_00:
  # negative_money: importe negativo literal fuera de dominio. −1.000,00 × 0,06 = −60,00 y una
  # deducción en cuota nunca es negativa (ADR 003 §4.1) → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals -$1,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Amount_Zero_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Amount_Zero_0_00:
  # $0 de base: 0,00 × 0,06 = 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Amount_One_Cent_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Amount_One_Cent_0_00:
  # $0,01 × 0,06 = 0,0006 → 0,00 al céntimo.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.01
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Leap_Birth_36_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Leap_Birth_36_0_00:
  # Boundary_dates: nacido el 29-02-1992 y devengo el 29-02-2028 (bisiesto): cumple 36 años justo
  # el día del devengo → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Leap_Birth_35_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Leap_Birth_35_300_00:
  # Nacido el 29-02-1992; devengo el 28-02-2027 (año no bisiesto, aniversario recortado al último
  # día del mes): 35 años cumplidos ese día y «menos de 36» se cumple → 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2027-02-28|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Investment_Month_End_35_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_Oracle_W2EX05_Investment_Month_End_35_300_00:
  # Fin de mes: nacido el 31-03-1991, devengo el 31-03-2026; cumple 35 años ese mismo día y sigue
  # siendo menor de 36 → 300,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1991-03-31|
  definition result.accrual_date equals |2026-03-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```

## 8. Art. 9.1 y 9.2 — regla del 30 %, tope de 1.000 y tope rural de 1.500

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Below_Cap_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Below_Cap_600_00:
  # 2.000,00 × 0,30 = 600,00, por debajo del tope general de 1.000,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Cap_Lower_Boundary_999_99:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Cap_Lower_Boundary_999_99:
  # u − 0,01 del tope de 1.000,00: 3.333,30 × 0,30 = 999,99 y no muerde el límite.
  definition result.rent_amounts_paid equals $3,333.30
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Cap_Exact_1000_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Cap_Exact_1000_00:
  # u del tope: 3.333,33 × 0,30 = 999,999 → 1.000,00. El importe igual al límite pertenece a la
  # deducción.
  definition result.rent_amounts_paid equals $3,333.33
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Cap_Bites_1000_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Cap_Bites_1000_00:
  # 4.000,00 × 0,30 = 1.200,00 sin tope → 1.000,00 con el límite del art. 9.1.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Rural_1499_97:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Rural_1499_97:
  # Medio rural (2.999): 4.999,90 × 0,30 = 1.499,97, por debajo del límite rural de 1.500,00.
  definition result.rent_amounts_paid equals $4,999.90
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,499.97
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Rural_Exact_1500_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Rural_Exact_1500_00:
  # 5.000,00 × 0,30 = 1.500,00, exactamente el límite del art. 9.2 → 1.500,00.
  definition result.rent_amounts_paid equals $5,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Rural_Cap_Bites_1500_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Rural_Cap_Bites_1500_00:
  # 5.000,04 × 0,30 = 1.500,012 → 1.500,01 sin tope; con el límite del art. 9.2 → 1.500,00.
  # Discrimina que el tope se aplica al importe de la deducción y no a la base.
  definition result.rent_amounts_paid equals $5,000.04
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Rural_Bites_1500_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Rural_Bites_1500_00:
  # 6.000,00 × 0,30 = 1.800,00 sin tope → 1.500,00 con el límite rural.
  definition result.rent_amounts_paid equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Population_3000_Cap_1000_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Population_3000_Cap_1000_00:
  # u de población: 3.000 exactos no son medio rural («inferior a 3.000»), así que el límite es
  # el general. 6.000,00 × 0,30 = 1.800,00 → 1.000,00.
  definition result.rent_amounts_paid equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Population_3001_Cap_1000_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Population_3001_Cap_1000_00:
  # u + 1 de población: 3.001 habitantes, límite general → 1.000,00.
  definition result.rent_amounts_paid equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,000.00
```

## 9. Art. 9.1.a) — frontera de 36 años, 65 % y vías alternativas

Base de alquiler `$2,000.00`: 30 % = 600,00, por debajo de los dos topes, de modo que el
resultado aísla el requisito subjetivo.

| Nacimiento | Edad | Vía | Esperado |
| :--- | ---: | :--- | ---: |
| `\|1991-01-01\|` | 35 | menor de 36 | `$600.00` |
| `\|1990-12-31\|` | 36 | ninguna | `$0.00` |
| `\|1986-01-01\|` | 40 | familia numerosa (hecho del llamador) | `$600.00` |
| `\|1986-01-01\|` | 40 | ascendiente con dos hijos (hecho) | `$600.00` |
| `\|1986-01-01\|` | 40 | discapacidad `AtLeast65` | `$600.00` |
| `\|1986-01-01\|` | 40 | discapacidad `Between33And65` (no llega al 65 %) | `$0.00` |
| `\|1986-01-01\|` | 40 | sin discapacidad ni otra vía | `$0.00` |
| `\|1986-01-01\|` | 40 | incapacitación o curatela representativa | `$600.00` |

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Age_35_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Age_35_600_00:
  # 35 años cumplidos: «menos de treinta y seis» se cumple. 2.000,00 × 0,30 = 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Age_36_Exact_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Age_36_Exact_0_00:
  # Nacido el 31-12-1990: 36 años cumplidos el día del devengo y sin otra vía del art. 9.1.a)
  # → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Large_Family_Ground_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Large_Family_Ground_600_00:
  # Art. 9.1.a) 2.ª: familia numerosa, con 40 años → 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals true
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Single_Parent_Ground_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Single_Parent_Ground_600_00:
  # Art. 9.1.a) 2.ª: ascendiente separado sin vínculo con dos hijos, con 40 años → 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals true
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Disability_65_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Disability_65_600_00:
  # Art. 9.1.a) 3.ª: grado reconocido «igual o superior al 65 %» → AtLeast65 cumple, 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Disability_Below_65_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Disability_Below_65_0_00:
  # Frontera del 65 %: Between33And65 no alcanza el grado exigido y no hay otra vía → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals Between33And65
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_No_Subjective_Ground_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_No_Subjective_Ground_0_00:
  # 40 años, sin familia, sin discapacidad y sin incapacitación: no concurre ninguna circunstancia
  # del art. 9.1.a) → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Incapacitation_Ground_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Incapacitation_Ground_600_00:
  # Art. 9.1.a) 3.ª: incapacitación judicial o curatela representativa, con 40 años → 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals true
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```

## 10. Art. 9.1.b) a f) — requisitos acumulativos, renta y 75 kilómetros

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Rental_Not_Justified_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Rental_Not_Justified_0_00:
  # Art. 9.1.b) y c): sin arrendamiento en Extremadura con ITP/AJD satisfecho o exento → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals false
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Housing_Deduction_Right_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Housing_Deduction_Right_0_00:
  # Art. 9.1.d): si tiene derecho a deducción por inversión en vivienda habitual en el mismo
  # período, no hay deducción por alquiler → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals false
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Other_Dwelling_75km_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Other_Dwelling_75km_0_00:
  # Art. 9.1.e): la unidad familiar es titular de otra vivienda a menos de 75 km (hecho acreditado
  # falso) → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Income_Individual_29999_99_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Income_Individual_29999_99_600_00:
  # u − 0,01 del límite individual: 20.000,00 + 9.999,99 = 29.999,99 → cumple. 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Income_Individual_30000_00_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Income_Individual_30000_00_600_00:
  # u del límite individual: 20.000,00 + 10.000,00 = 30.000,00 exactos → «no superior» cumple.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Income_Individual_30000_01_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Income_Individual_30000_01_0_00:
  # u + 0,01 del límite individual: 20.000,00 + 10.000,01 = 30.000,01 → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Income_Joint_54999_99_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Income_Joint_54999_99_600_00:
  # u − 0,01 del límite conjunto: 50.000,00 + 4.999,99 = 54.999,99 → cumple. 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Income_Joint_55000_00_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Income_Joint_55000_00_600_00:
  # u del límite conjunto: 50.000,00 + 5.000,00 = 55.000,00 exactos → cumple. 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Income_Joint_55000_01_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Income_Joint_55000_01_0_00:
  # u + 0,01 del límite conjunto: 50.000,00 + 5.000,01 = 55.000,01 → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Income_Joint_Band_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Income_Joint_Band_600_00:
  # 25.000,00 + 5.000,01 = 30.000,01: supera el umbral individual pero cabe en el conjunto
  # (55.000,00) → 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```

## 11. Art. 12 bis en el art. 9 — población y familia

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Twelve_Bis_Large_Family_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Twelve_Bis_Large_Family_600_00:
  # Población 2.999 y familia numerosa: art. 12 bis elimina el límite de renta (60.000,00). La
  # base del art. 9.1 sigue siendo 2.000,00 × 0,30 = 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Twelve_Bis_Single_Parent_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Twelve_Bis_Single_Parent_600_00:
  # Población 2.999 y ascendiente con dos hijos: sin límite de renta → 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Twelve_Bis_Population_3000_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Twelve_Bis_Population_3000_0_00:
  # 3.000 habitantes no son «inferior a 3.000»: el art. 12 bis no excluye el límite y con renta
  # 60.000,00 la deducción es 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Twelve_Bis_No_Family_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Twelve_Bis_No_Family_0_00:
  # Población 2.999 pero sin familia numerosa ni ascendiente con dos hijos: no hay exclusión del
  # art. 12 bis y con renta 60.000,00 → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 12. Art. 9.3 — prorrateo del límite entre contribuyentes

El art. 9.3 prorratea el importe entre los contribuyentes con derecho respecto de los mismos
bienes. El Manual de Renta 2025 precisa que el prorrateo se refiere **únicamente al límite
máximo**, de modo que cada declarante calcula `min(30 % × su alquiler; límite ÷ n.º)` y no se
vuelve a dividir el resultado. La fila `sharing = 2` con alquiler 1.000,00 discrimina las dos
lecturas: 300,00 (límite prorrateado) frente a 150,00 (importe prorrateado).

| Contribuyentes | Alquiler | 30 % | Límite | Límite prorrateado | Esperado |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | `$3,000.00` | 900,00 | 1.000,00 | 500,00 | `$500.00` |
| 2 | `$1,000.00` | 300,00 | 1.000,00 | 500,00 | `$300.00` |
| 3 | `$6,000.00` | 1.800,00 | 1.000,00 | 333,33 | `$333.33` |
| 0 | `$6,000.00` | 1.800,00 | 1.000,00 | 1.000,00 (divisor blindado) | `$1,000.00` |
| 2 (rural) | `$8,000.00` | 2.400,00 | 1.500,00 | 750,00 | `$750.00` |
| 4 (rural) | `$8,000.00` | 2.400,00 | 1.500,00 | 375,00 | `$375.00` |

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Sharing_Two_500_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Sharing_Two_500_00:
  # Dos contribuyentes: 3.000,00 × 0,30 = 900,00; límite prorrateado 1.000,00 ÷ 2 = 500,00 →
  # 500,00. Si se prorrateara el importe saldría 450,00.
  definition result.rent_amounts_paid equals $3,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Sharing_Two_Below_Cap_300_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Sharing_Two_Below_Cap_300_00:
  # Dos contribuyentes, alquiler 1.000,00: 30 % = 300,00 y el límite prorrateado es 500,00. La
  # deducción no se vuelve a dividir → 300,00 (no 150,00).
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Sharing_Three_333_33:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Sharing_Three_333_33:
  # Tres contribuyentes: 6.000,00 × 0,30 = 1.800,00; límite 1.000,00 ÷ 3 = 333,333… → 333,33 con
  # un solo redondeo → 333,33.
  definition result.rent_amounts_paid equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.primary_residence_rent_deduction = $333.33
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Sharing_Zero_Divisor_1000_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Sharing_Zero_Divisor_1000_00:
  # zero_divisor: 0 contribuyentes está fuera de dominio (art. 9.3 exige dos o más). El divisor se
  # blinda con Integer.max of (n, 1) y el importe es el del límite íntegro → 1.000,00.
  definition result.rent_amounts_paid equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Sharing_Two_Rural_750_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Sharing_Two_Rural_750_00:
  # Dos contribuyentes en medio rural: 8.000,00 × 0,30 = 2.400,00; límite rural 1.500,00 ÷ 2 =
  # 750,00 → 750,00.
  definition result.rent_amounts_paid equals $8,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Sharing_Four_Rural_375_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Sharing_Four_Rural_375_00:
  # Cuatro contribuyentes en medio rural: límite rural 1.500,00 ÷ 4 = 375,00 y el 30 % (2.400,00)
  # lo supera → 375,00. Si se prorrateara el importe saldría 600,00.
  definition result.rent_amounts_paid equals $8,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.primary_residence_rent_deduction = $375.00
```

## 13. Art. 9 — clases de borde y fechas límite

```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Negative_Amount_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Negative_Amount_0_00:
  # negative_money: −1.000,00 × 0,30 = −300,00 y una deducción en cuota nunca es negativa
  # (ADR 003 §4.1) → 0,00.
  definition result.rent_amounts_paid equals -$1,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Amount_Zero_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Amount_Zero_0_00:
  # $0 de alquiler: 0,00 × 0,30 = 0,00.
  definition result.rent_amounts_paid equals $0.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Amount_One_Cent_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Amount_One_Cent_0_00:
  # $0,01 × 0,30 = 0,003 → 0,00 al céntimo.
  definition result.rent_amounts_paid equals $0.01
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Leap_Birth_36_0_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Leap_Birth_36_0_00:
  # Boundary_dates: nacido el 29-02-1992 y devengo el 29-02-2028 (bisiesto): 36 años cumplidos
  # justo ese día y sin otra vía → 0,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Leap_Birth_35_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Leap_Birth_35_600_00:
  # Nacido el 29-02-1992; devengo el 28-02-2027 (aniversario recortado al último día del mes):
  # 35 años y «menos de 36» se cumple → 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2027-02-28|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX05_Rent_Month_End_35_600_00:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_Oracle_W2EX05_Rent_Month_End_35_600_00:
  # Fin de mes: nacido el 31-03-1991 y devengo el 31-03-2026; 35 años cumplidos ese día y menor
  # de 36 → 600,00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1991-03-31|
  definition result.accrual_date equals |2026-03-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```

## 14. Lo que este ticket no prueba, y por qué

1. **No hay escala autonómica ni columna «Cuota íntegra»** en los arts. 8 y 9, así que los
   límites de tramo del ADR 003 §1.2 no tienen objeto aquí; la comprobación de la escala es del
   ticket `W2-EX-01` (`test_extremadura_scale_oracle.catala_en.md`).
2. **No hay `empty_and_singleton_list`**: ningún *scope* de la `catala-metadata` recibe una lista.
   El backlog declara `edge_classes` con `negative_money`, `zero_divisor` y `boundary_dates`, que
   son las tres que se cubren en §7, §12 y §13.
3. **El art. 12.1 (incompatibilidad con el art. 11 bis) y el art. 12.2 (cuota líquida autonómica
   no negativa) no se prueban aquí**: la `catala-metadata` congelada de estos dos *scopes* no
   recibe ningún hecho de incompatibilidad ni la cuota líquida. Son condiciones de la agregación
   de deducciones (el backlog las sitúa en `Extremadura_deduction_limits` y
   `Extremadura_tax_liability`), no de estos dos cálculos.
