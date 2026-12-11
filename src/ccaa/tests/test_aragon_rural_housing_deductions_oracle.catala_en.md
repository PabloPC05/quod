> Using Aragon_rural_housing_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AR-06 Deducciones por vivienda habitual de víctimas del terrorismo y en núcleos rurales o análogos

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el
módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículo 110-7 (líneas 274-289: «Artículo 110-7.
Deducción de la cuota íntegra autonómica del impuesto por adquisición de vivienda habitual por
víctimas del terrorismo»), artículo 110-10 (líneas 334-361: «Artículo 110-10. Deducción de la cuota
íntegra autonómica por adquisición o rehabilitación de vivienda habitual en núcleos rurales o
análogos») y artículo 160-2, apartados 5 y 9 (líneas 1833-1876); art. 68.1.1.º LIRPF en la redacción
vigente a 31 de diciembre de 2012, instantánea
`sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md` (líneas 1856-1860). La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/aragon.json`, con
huella `98e2b1365179646d384030b5f407920a84229f99b10be936bf5770f3c9938e58`.

## 0. Texto de los artículos (cita literal)

**Artículo 110-7. Deducción de la cuota íntegra autonómica del impuesto por adquisición de vivienda habitual por víctimas del terrorismo.**

1\. Los contribuyentes que tengan la condición de víctimas del terrorismo o, en su defecto y por este orden, su cónyuge o pareja de hecho o los hijos que vinieran conviviendo con los mismos podrán deducirse el tres por ciento de las cantidades satisfechas durante el período impositivo por la adquisición de una vivienda nueva situada en el territorio de la Comunidad Autónoma de Aragón, siempre que esté acogida a alguna modalidad de protección pública de la vivienda y que constituya o vaya a constituir la primera residencia habitual del contribuyente.

2\. Los conceptos de adquisición, vivienda habitual, base máxima de la deducción y su límite máximo serán los fijados por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual.

3\. Será también aplicable, conforme a la normativa estatal vigente a 31 de diciembre de 2012, el requisito de la comprobación de la situación patrimonial del contribuyente.

**Artículo 110-10. Deducción de la cuota íntegra autonómica por adquisición o rehabilitación de vivienda habitual en núcleos rurales o análogos.**

1\. Los contribuyentes podrán deducirse el 5 por 100 de las cantidades satisfechas en el período de que se trate por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir la vivienda habitual del contribuyente, siempre que cumplan los siguientes requisitos:

a) Que el contribuyente tenga su residencia habitual en la Comunidad Autónoma de Aragón y que a la fecha de devengo del impuesto tenga menos de 36 años.

b) Que se trate de su primera vivienda.

c) Que la vivienda esté situada en un municipio aragonés con una población de derecho inferior a 3.000 habitantes o, alternativamente, en una entidad local menor o en una entidad singular de población, que se encuentren separadas o diferenciadas de la capitalidad del municipio al que pertenecen.

d) Que la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro, menos el mínimo por contribuyente y el mínimo por descendientes, no sea superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual.

2\. Los conceptos de adquisición, rehabilitación, vivienda habitual, base de deducción y su límite máximo, serán los fijados por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual.

4\. Esta deducción será aplicable a las adquisiciones o rehabilitaciones de viviendas en núcleos rurales o análogos efectuadas a partir de 1 de enero de 2012.

Art. 160-2, apartado 5 (`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1853`):

La deducción prevista en el artículo 110-10 de este texto refundido será del 7,5 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

Art. 160-2, apartado 9 (`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1869`):

9\. Las medidas contenidas en este artículo serán de aplicación desde el 1 de enero de 2023.

Art. 68.1.1.º LIRPF, redacción vigente a 31 de diciembre de 2012 (instantánea
`LIRPF_35_2006_PRE2013`, párrafo segundo):

La base máxima de esta deducción será de 9.040 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos derivados de la misma.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo redondeo por magnitud legal** (ADR 003 §3.c.1 y §3.d.1): cada deducción de este ticket
   es un único producto `decimal of base × coeficiente` convertido a `money` una sola vez. Ningún
   caso encadena dos productos ni dos divisiones.
2. **Los dos topes de 9.040,00 € son bases máximas, no importes de deducción.** Los arts. 110-7.2 y
   110-10.2 remiten «la base máxima de la deducción y su límite máximo» / «la base de deducción y su
   límite máximo» a la normativa estatal vigente a 31 de diciembre de 2012, donde el art. 68.1.1.º
   solo fija «la base máxima de esta deducción será de 9.040 euros anuales» y no añade un límite en
   euros distinto de ella. La deducción es, por tanto, `porcentaje × min(cantidades; 9.040,00)`, y su
   tope en euros es el porcentaje sobre 9.040,00: **271,20** en el art. 110-7 (3 %), **452,00** en el
   art. 110-10 con el 5 % y **678,00** con el 7,5 % del art. 160-2.5 (§2, §5 y §6). Es la misma
   lectura que ADR 004 §4 y la duda D-4 de Andalucía congelaron para el art. 9.3 de la Ley 5/2021.
3. **El importe de una deducción en cuota nunca es negativo** (ADR 003 §4.1, regla de la Oleada 2):
   si la cantidad satisfecha es un importe negativo, la salida se acota en `$0.00` (§4.9 y §10.1).
4. **Desigualdades** (ADR 003 §1.1):
   - «no sea superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración
     individual» (art. 110-10.1.d) → `<=`: **21.000,00 cumple** y 21.000,01 no; **35.000,00 cumple**
     y 35.000,01 no (§9).
   - «tenga menos de 36 años» (art. 110-10.1.a) → `completed_age < 36`: **36 años cumplidos no
     cumplen** y 35 sí (§8).
   - «inferior a 3.000 habitantes» (art. 110-10.1.c) no se recalcula: la población del municipio y la
     condición de entidad local menor o entidad singular de población son hechos acreditados del
     llamador (`located_in_rural_nucleus`, ADR 003 §4.2).
5. **Arquitectura de las dos deducciones.** Las dos son «porcentaje × base acotada por la base
   máxima de 2012» con una compuerta de requisitos y sin escala, sin listas y sin ningún divisor:
   - art. 110-7: compuerta = condición de víctima (o cónyuge, pareja de hecho o hijos convivientes,
     «en su defecto y por este orden») **y** vivienda nueva en Aragón acogida a protección pública
     que sea primera residencia habitual; coeficiente 3 %; **sin** límite de renta, **sin** límite
     de edad y **sin** incremento por fiscalidad diferenciada (el art. 160-2 no menciona el
     art. 110-7 en ninguno de sus apartados).
   - art. 110-10: compuerta = menos de 36 años a la fecha de devengo, primera vivienda, vivienda en
     núcleo rural o análogo y límite de renta de la letra d); coeficiente 5 %, o 7,5 % con el
     régimen de fiscalidad diferenciada (art. 160-2.5, aplicable desde el 1 de enero de 2023 por el
     apartado 9, vigente en el ejercicio 2026).
6. **El 7,5 % del art. 160-2.5 sustituye al 5 %, no se suma a él**: el precepto dice «será del 7,5
   por 100», no «se incrementará» como los apartados 1 a 3 y 6 del mismo artículo. La diferencia se
   mide en §6.2 frente a §6.1 (3.000,00 de base: 225,00 frente a 150,00; con el 12,5 % acumulado
   serían 375,00).
7. **Edad a la fecha de devengo** (art. 61.3.ª LIRPF; ADR 001 y ADR 003 §1.3): es la edad cumplida
   en `accrual_date`, con el aniversario recortado al último día del mes cuando el día de nacimiento
   no existe en el año de vencimiento (`Fiscal_types.CompletedAge`; nacidos el 29 de febrero: 28 de
   febrero en años no bisiestos). Quien cumple 36 años el mismo día del devengo ya no es «menor de
   36» ese día (§8.2).
8. **El límite de la letra d) es una cantidad neta**: `general + ahorro − mínimo por contribuyente −
   mínimo por descendientes`, comparada con 21.000,00 (individual) o 35.000,00 (conjunta). No es la
   suma de bases sin depurar: §9.8 prueba una suma bruta de 25.550,00 que cumple porque los mínimos
   la dejan en 20.000,00. El umbral se elige por `filing_mode`, nunca por el importe: 22.000,00
   incumple en individual (§9.7) y cumple en conjunta (§9.8).
9. **Las bases imponibles negativas cumplen la letra d)**: el texto solo exige que la cantidad «no
   sea superior» al umbral, de modo que una cantidad negativa lo cumple (§9.10; ADR 003 §4.1 sobre
   conservación del signo de las bases).
10. **Sin escala autonómica, sin listas y sin divisor en este ticket.** Los dos artículos son
    «porcentaje × base con base máxima»: no hay tramos cuyo límite pertenezca al tramo inferior ni
    columna «Cuota íntegra» que contrastar (esa comprobación es de `W2-AR-01`,
    `src/ccaa/tests/test_aragon_scale_oracle.catala_en.md`). El backlog declara
    `edge_classes: ["negative_money", "boundary_dates"]` y `zero_divisor_fields: []`: ningún *scope*
    recibe listas ni divide, así que `empty_and_singleton_list` y `zero_divisor` no se prueban ni se
    declaran (§11).
11. **La cadena de excepciones de este ticket es vacía.** Ninguno de los dos artículos declara
    incompatibilidades ni supuestos que prevalezcan unos sobre otros: el art. 110-7.1 resuelve su
    propia prelación («o, en su defecto y por este orden, su cónyuge o pareja de hecho o los hijos
    que vinieran conviviendo con los mismos») en un único booleano del llamador y el art. 160-2.5 no
    es una excepción, sino la cuantía de la misma deducción con otro régimen. No hay, por tanto,
    ningún `label` que probar por prevalencia (§11).
12. **Los hechos acreditados del llamador no se recalculan aquí** (ADR 003 §4.2): la condición de
    víctima o de beneficiario preferente del art. 110-7.1, la protección pública y el destino a
    primera residencia de la vivienda, la primera vivienda, la ubicación en núcleo rural y el propio
    régimen de fiscalidad diferenciada llegan como booleanos; lo que se prueba es que **cada uno
    frena o cambia la deducción** (§4.10, §4.11, §4.12, §6 y §7).

## 2. Cálculo a mano de las dos deducciones

**Art. 110-7** — `0,03 × min(cantidades; 9.040,00)`:

| Cantidades satisfechas | 3 % sin acotar | ¿Muerde la base máxima? | Esperado |
| ---: | ---: | :--- | ---: |
| `$0.00` | 0,0000 | no | `$0.00` |
| `$0.01` | 0,0003 | no | `$0.00` |
| `$5,000.00` | 150,0000 | no | `$150.00` |
| `$9,039.99` | 271,1997 | no (u − 0,01) | `$271.20` |
| `$9,040.00` | 271,2000 | no (u) | `$271.20` |
| `$9,040.01` | 271,2003 | sí, pero el céntimo coincide (u + 0,01) | `$271.20` |
| `$9,050.00` | 271,5000 | sí, y sin tope daría 271,50 | `$271.20` |
| `$10,000.00` | 300,0000 | sí | `$271.20` |

**Art. 110-10 con el 5 %** — `0,05 × min(cantidades; 9.040,00)`:

| Cantidades satisfechas | 5 % sin acotar | ¿Muerde la base máxima? | Esperado |
| ---: | ---: | :--- | ---: |
| `$0.00` | 0,0000 | no | `$0.00` |
| `$0.01` | 0,0005 | no | `$0.00` |
| `$5,000.00` | 250,0000 | no | `$250.00` |
| `$9,039.99` | 451,9995 | no (u − 0,01) | `$452.00` |
| `$9,040.00` | 452,0000 | no (u) | `$452.00` |
| `$9,040.01` | 452,0005 | sí, pero el céntimo coincide (u + 0,01) | `$452.00` |
| `$9,050.00` | 452,5000 | sí, y sin tope daría 452,50 | `$452.00` |
| `$20,000.00` | 1.000,0000 | sí | `$452.00` |

**Art. 110-10 con el 7,5 % del art. 160-2.5** — `0,075 × min(cantidades; 9.040,00)`:

| Cantidades satisfechas | 7,5 % sin acotar | ¿Muerde la base máxima? | Esperado |
| ---: | ---: | :--- | ---: |
| `$3,000.00` | 225,0000 | no | `$225.00` |
| `$8,000.00` | 600,0000 | no | `$600.00` |
| `$9,039.99` | 677,99925 | no (u − 0,01) | `$678.00` |
| `$9,040.00` | 678,0000 | no (u) | `$678.00` |
| `$9,040.01` | 678,00075 | sí, pero el céntimo coincide (u + 0,01) | `$678.00` |
| `$9,040.10` | 678,0075 → 678,01 | sí, y sin tope el céntimo cambia | `$678.00` |
| `$9,050.00` | 678,7500 | sí | `$678.00` |

La fila `$9,040.10` es la que discrimina que el tope se aplica a la **base** y no al importe: sin
acotar la base daría 678,01 y el BOE manda 9.040,00 × 7,5 % = 678,00.

## 3. Art. 110-10.1.d) — cálculo a mano del límite de renta

La magnitud que se compara es `general_tax_base + savings_tax_base − taxpayer_personal_allowance −
descendants_allowance`, y cumple si `<= 21.000,00` con `Individual` o `<= 35.000,00` con `Joint`:

| Base general | Base ahorro | Mínimo contribuyente | Mínimo descendientes | Neto | Modo | ¿Cumple? |
| ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| 20.000,00 | 5.000,00 | 5.550,00 | 0,00 | 19.450,00 | Individual | sí |
| 29.999,99 | 0,00 | 5.550,00 | 3.450,00 | 20.999,99 | Individual | sí (u − 0,01) |
| 30.000,00 | 0,00 | 5.550,00 | 3.450,00 | 21.000,00 | Individual | sí (u) |
| 30.000,01 | 0,00 | 5.550,00 | 3.450,00 | 21.000,01 | Individual | no (u + 0,01) |
| 27.550,00 | 0,00 | 5.550,00 | 0,00 | 22.000,00 | Individual | no (> 21.000,00) |
| 27.550,00 | 0,00 | 5.550,00 | 0,00 | 22.000,00 | Joint | sí (<= 35.000,00) |
| 43.999,99 | 0,00 | 5.550,00 | 3.450,00 | 34.999,99 | Joint | sí (u − 0,01) |
| 44.000,00 | 0,00 | 5.550,00 | 3.450,00 | 35.000,00 | Joint | sí (u) |
| 44.000,01 | 0,00 | 5.550,00 | 3.450,00 | 35.000,01 | Joint | no (u + 0,01) |
| 25.550,00 | 0,00 | 5.550,00 | 0,00 | 20.000,00 | Individual | sí (resta de mínimos) |
| −10.000,00 | −5.000,00 | 0,00 | 0,00 | −15.000,00 | Individual | sí (neto negativo) |

## 4. Art. 110-7 — fronteras de la base máxima de 9.040,00 € (3 %)

En todos los casos: 3 % × min(cantidades; 9.040,00), con vivienda nueva protegida destinada a
primera residencia habitual y contribuyente con derecho por el art. 110-7.1.

```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Zero_Base_0_00:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Zero_Base_0_00:
  # Base $0.00: 3 % × 0,00 = 0,0000 → 0,00.
  definition result.eligible_housing_purchase_amount equals $0.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_One_Cent_0_00:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_One_Cent_0_00:
  # $0.01: 3 % × 0,01 = 0,0003 → 0,00 (el céntimo de base no llega al céntimo de deducción).
  definition result.eligible_housing_purchase_amount equals $0.01
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Half_Cap_150_00:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Half_Cap_150_00:
  # $5,000.00: 3 % × 5.000,00 = 150,0000 → 150,00 (la base máxima no muerde).
  definition result.eligible_housing_purchase_amount equals $5,000.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Base_Below_Boundary_271_20:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Base_Below_Boundary_271_20:
  # u − 0,01 de la base máxima: 9.039,99 × 0,03 = 271,1997 → 271,20.
  definition result.eligible_housing_purchase_amount equals $9,039.99
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Base_Exact_271_20:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Base_Exact_271_20:
  # u de la base máxima: 9.040,00 × 0,03 = 271,2000 → 271,20.
  definition result.eligible_housing_purchase_amount equals $9,040.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Base_Above_Boundary_271_20:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Base_Above_Boundary_271_20:
  # u + 0,01: la base se acota en 9.040,00 y el céntimo coincide: 271,20.
  definition result.eligible_housing_purchase_amount equals $9,040.01
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Cap_Bites_271_20:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Cap_Bites_271_20:
  # $9,050.00: sin tope serían 271,50; con la base máxima de 9.040,00, 271,20.
  definition result.eligible_housing_purchase_amount equals $9,050.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Twice_Cap_271_20:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Twice_Cap_271_20:
  # $10,000.00: el tope no son 9.040,00 € de deducción sino 3 % × 9.040,00 = 271,20 (y no 300,00).
  definition result.eligible_housing_purchase_amount equals $10,000.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Negative_Amount_0_00:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Negative_Amount_0_00:
  # Importe negativo literal (negative_money): la deducción en cuota nunca es negativa
  # (ADR 003 §4.1), así que -1.000,00 × 3 % se acota en 0,00 y no da -30,00.
  definition result.eligible_housing_purchase_amount equals -$1,000.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Not_Victim_0_00:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Not_Victim_0_00:
  # Sin la condición del art. 110-7.1 (ni víctima ni cónyuge, pareja de hecho o hijos
  # convivientes) no hay deducción, por mucha base que haya: 0,00.
  definition result.eligible_housing_purchase_amount equals $9,000.00
  definition result.victim_or_preferential_claimant equals false
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_Not_Protected_0_00:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_Not_Protected_0_00:
  # Vivienda no acogida a protección pública o no destinada a primera residencia habitual:
  # falta un requisito del art. 110-7.1 → 0,00 (con todos los requisitos serían 270,00).
  definition result.eligible_housing_purchase_amount equals $9,000.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals false
  assertion result.terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Terrorism_Housing_No_Ground_0_00:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction
scope Test_Oracle_Aragon_Terrorism_Housing_No_Ground_0_00:
  # Las condiciones del art. 110-7.1 son acumulativas (la condición subjetiva «y» la vivienda
  # protegida destinada a primera residencia), no alternativas: sin ninguna, 0,00.
  definition result.eligible_housing_purchase_amount equals $9,000.00
  definition result.victim_or_preferential_claimant equals false
  definition result.protected_new_housing_for_primary_residence equals false
  assertion result.terrorism_victim_housing_deduction = $0.00
```

## 5. Art. 110-10 — fronteras de la base máxima de 9.040,00 € con el 5 %

Entradas comunes de esta sección salvo la cantidad: contribuyente nacido el 15-06-1995 (31 años a
31-12-2026), primera vivienda, vivienda en núcleo rural, base imponible general 20.000,00 y del ahorro
5.000,00, mínimo por contribuyente 5.550,00 y por descendientes 0,00 (neto 19.450,00 <= 21.000,00),
declaración individual, sin fiscalidad diferenciada.

```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Zero_Base_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Zero_Base_0_00:
  # Base $0.00: 5 % × 0,00 = 0,0000 → 0,00.
  definition result.eligible_housing_amount equals $0.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_One_Cent_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_One_Cent_0_00:
  # $0.01: 5 % × 0,01 = 0,0005 → 0,00.
  definition result.eligible_housing_amount equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Base_5000_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Base_5000_250_00:
  # $5,000.00: 5 % × 5.000,00 = 250,0000 → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Base_Below_Boundary_452_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Base_Below_Boundary_452_00:
  # u − 0,01: 9.039,99 × 0,05 = 451,9995 → 452,00.
  definition result.eligible_housing_amount equals $9,039.99
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Base_Exact_452_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Base_Exact_452_00:
  # u: 9.040,00 × 0,05 = 452,0000 → 452,00.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Base_Above_Boundary_452_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Base_Above_Boundary_452_00:
  # u + 0,01: la base se acota en 9.040,00 → 452,00.
  definition result.eligible_housing_amount equals $9,040.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Cap_Bites_452_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Cap_Bites_452_00:
  # $9,050.00: sin tope serían 452,50; con la base máxima, 452,00.
  definition result.eligible_housing_amount equals $9,050.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Far_Above_Cap_452_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Far_Above_Cap_452_00:
  # $20,000.00: el tope es 5 % × 9.040,00 = 452,00 y no 1.000,00.
  definition result.eligible_housing_amount equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00
```

## 6. Art. 160-2.5 — el 7,5 % de la fiscalidad diferenciada

```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_General_3000_150_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_General_3000_150_00:
  # Régimen general: 5 % × 3.000,00 = 150,00 (la pareja del caso siguiente).
  definition result.eligible_housing_amount equals $3,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Differentiated_3000_225_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Differentiated_3000_225_00:
  # Fiscalidad diferenciada (art. 160-2.5): el porcentaje «será del 7,5 por 100», luego
  # 7,5 % × 3.000,00 = 225,00 (no 150,00 y no el 12,5 % acumulado de 375,00).
  definition result.eligible_housing_amount equals $3,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $225.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Differentiated_8000_600_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Differentiated_8000_600_00:
  # 7,5 % × 8.000,00 = 600,0000 → 600,00 (la base máxima aún no muerde).
  definition result.eligible_housing_amount equals $8,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Below_Boundary_678_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Below_Boundary_678_00:
  # u − 0,01: 9.039,99 × 0,075 = 677,99925 → 678,00.
  definition result.eligible_housing_amount equals $9,039.99
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $678.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Base_Exact_678_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Base_Exact_678_00:
  # u: 9.040,00 × 0,075 = 678,0000 → 678,00.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $678.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Base_Above_678_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Base_Above_678_00:
  # u + 0,01: 9.040,01 × 0,075 = 678,00075; la base se acota en 9.040,00 → 678,00.
  definition result.eligible_housing_amount equals $9,040.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $678.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Cap_Cent_678_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Cap_Cent_678_00:
  # Caso que discrimina el tope sobre la base frente al tope sobre el resultado:
  # 9.040,10 × 0,075 = 678,0075 → 678,01 sin acotar la base; acotada, 678,00.
  definition result.eligible_housing_amount equals $9,040.10
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $678.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Cap_Bites_678_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Differentiated_Cap_Bites_678_00:
  # $9,050.00: sin tope serían 678,75; con la base máxima, 678,00.
  definition result.eligible_housing_amount equals $9,050.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $678.00
```

## 7. Arts. 110-10.1.b) y c) — las compuertas de primera vivienda y núcleo rural

```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Not_First_Home_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Not_First_Home_0_00:
  # Letra b) incumplida: no es su primera vivienda → 0,00 (con todos los requisitos serían 250,00).
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals false
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Not_Rural_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Not_Rural_0_00:
  # Letra c) incumplida: la vivienda no está en municipio de menos de 3.000 habitantes ni en
  # entidad local menor o entidad singular de población → 0,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_No_Gates_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_No_Gates_0_00:
  # Las compuertas del art. 110-10.1 son acumulativas: sin primera vivienda ni núcleo rural
  # (y con el resto de requisitos cumplidos) la deducción es 0,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals false
  definition result.located_in_rural_nucleus equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```

## 8. Art. 110-10.1.a) — frontera de los 36 años a la fecha de devengo

```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Age_Day_Before_36_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Age_Day_Before_36_250_00:
  # Nacido el 15-06-1990 y devengo el 14-06-2026: 35 años cumplidos → «menos de 36» sí → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-06-14|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Age_Exact_36_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Age_Exact_36_0_00:
  # Nacido el 15-06-1990 y devengo el 15-06-2026: cumple 36 ese mismo día → ya no es «menor de
  # 36» → 0,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Age_Day_After_36_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Age_Day_After_36_0_00:
  # Nacido el 15-06-1990 y devengo el 16-06-2026: 36 años → 0,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-06-16|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Age_Year_End_36_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Age_Year_End_36_0_00:
  # Nacido el 31-12-1990 y devengo el 31-12-2026 (fin de año y aniversario el mismo día):
  # cumple 36 → 0,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Age_35_Year_End_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Age_35_Year_End_250_00:
  # Nacido el 01-01-1991 y devengo el 31-12-2026: cumplió 35 el 01-01-2026, todavía menor de
  # 36 → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Age_Month_End_Before_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Age_Month_End_Before_250_00:
  # Nacido el último día de un mes de 30 días (30-06-1995) y devengo el 29-06-2026: el
  # 31.º aniversario es al día siguiente, así que tiene 30 años → «menos de 36» sí → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-30|
  definition result.accrual_date equals |2026-06-29|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Age_Month_End_Exact_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Age_Month_End_Exact_250_00:
  # Nacido el 30-06-1995 y devengo el 30-06-2026: cumple 31 años ese día → sigue siendo menor
  # de 36 → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Leap_Birth_Day_Before_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Leap_Birth_Day_Before_250_00:
  # Nacido el 29-02-1992 y devengo el 28-02-2028: el 36.º aniversario es el 29-02-2028 (2028 es
  # bisiesto), así que ese día aún tiene 35 años → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-28|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Leap_Birth_Exact_36_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Leap_Birth_Exact_36_0_00:
  # Nacido el 29-02-1992 y devengo el 29-02-2028: cumple 36 años en el devengo → 0,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```

## 9. Art. 110-10.1.d) — fronteras del límite de renta

```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_Individual_Below_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_Individual_Below_250_00:
  # u − 0,01 del umbral individual: 29.999,99 − 5.550,00 − 3.450,00 = 20.999,99 <= 21.000,00
  # → cumple → 5.000,00 × 5 % = 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $3,450.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_Individual_Exact_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_Individual_Exact_250_00:
  # u del umbral individual: 30.000,00 − 5.550,00 − 3.450,00 = 21.000,00, que «no sea
  # superior» admite → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $3,450.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_Individual_Above_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_Individual_Above_0_00:
  # u + 0,01: 30.000,01 − 5.550,00 − 3.450,00 = 21.000,01 supera el umbral → 0,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $3,450.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_Joint_Below_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_Joint_Below_250_00:
  # u − 0,01 del umbral conjunto: 43.999,99 − 5.550,00 − 3.450,00 = 34.999,99 <= 35.000,00
  # → cumple → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $43,999.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $3,450.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_Joint_Exact_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_Joint_Exact_250_00:
  # u del umbral conjunto: 44.000,00 − 5.550,00 − 3.450,00 = 35.000,00 → cumple → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $44,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $3,450.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_Joint_Above_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_Joint_Above_0_00:
  # u + 0,01: 44.000,01 − 5.550,00 − 3.450,00 = 35.000,01 supera el umbral conjunto → 0,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $44,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $3,450.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_22000_Individual_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_22000_Individual_0_00:
  # 27.550,00 − 5.550,00 = 22.000,00: por encima del umbral individual (21.000,00) → 0,00,
  # aunque esté muy por debajo del conjunto. El umbral lo elige el modo, no el importe.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $27,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_22000_Joint_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_22000_Joint_250_00:
  # El mismo neto de 22.000,00 en declaración conjunta está por debajo de 35.000,00 → 250,00.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $27,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_After_Allowances_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_After_Allowances_250_00:
  # La letra d) resta los mínimos: 25.550,00 de base imponible general, menos 5.550,00 de mínimo
  # por contribuyente, deja 20.000,00 <= 21.000,00 → cumple → 250,00. Sin la resta, la suma
  # bruta (25.550,00) incumpliría.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $25,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Income_Negative_Bases_250_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Income_Negative_Bases_250_00:
  # Bases imponibles negativas literales (negative_money): −10.000,00 − 5.000,00 = −15.000,00
  # «no es superior» a 21.000,00 → cumple la letra d) → 250,00. La base de la deducción es
  # independiente y positiva.
  definition result.eligible_housing_amount equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $250.00
```

## 10. `negative_money` — la deducción nunca es negativa

```catala
#[test]
declaration scope Test_Oracle_Aragon_Rural_Housing_Negative_Amount_0_00:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction
scope Test_Oracle_Aragon_Rural_Housing_Negative_Amount_0_00:
  # Cantidad satisfecha negativa literal: −2.000,00 × 5 % daría −100,00, pero una deducción en
  # cuota se acota en 0,00 (ADR 003 §4.1). Con fiscalidad diferenciada tampoco daría −150,00.
  definition result.eligible_housing_amount equals -$2,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```

## 11. Cobertura declarada y cobertura no aplicable

- **Umbrales del backlog probados**: `$9,040.00` (§4.4 a §4.8 en el 3 %, §5.4 a §5.8 en el 5 % y
  §6.4 a §6.8 en el 7,5 %), `$21,000.00` (§9.1, §9.2 y §9.3) y `$35,000.00` (§9.4, §9.5 y §9.6),
  **36 años** (§8.1, §8.2, §8.3, §8.4, §8.8 y §8.9). Cada umbral en dinero se prueba en `u − 0,01`,
  `u` y `u + 0,01`, y cada compuerta en su pareja de casos vecinos.
- **`$0`**: `$0.00` y `$0.01` de base en §4.1, §4.2, §5.1 y §5.2.
- **`negative_money`**: importe negativo literal en las dos deducciones (§4.9 y §10.1) y bases
  imponibles y del ahorro negativas (§9.10).
- **`boundary_dates`**: fin de año con aniversario el mismo día (§8.4), fin de año con 35 años
  (§8.5), fin de mes de 30 días y su día anterior (§8.6 y §8.7) y 29 de febrero bisiesto, como
  nacimiento y como devengo (§8.8 y §8.9). Ningún caso usa una fecha imposible como `|2026-02-30|`:
  una fecha fuera de calendario no es válida en Catala y no es una frontera legal.
- **`empty_and_singleton_list`**: no se prueba. Ninguno de los dos *scopes* recibe una lista
  (importes, fechas, booleanos y un `FilingMode`), así que la clase no está en las `edge_classes`
  del ticket (`edge_classes_strict: true`) y no hay recorrido que acotar.
- **`zero_divisor`**: no se prueba. `zero_divisor_fields` está vacío en el backlog y los dos *scopes*
  solo multiplican por un coeficiente fijo (0,03, 0,05 y 0,075): no hay cociente con denominador
  variable que blindar con `Integer.max of (n, 1)`.
- **Cadena de excepciones**: no hay ninguna que probar (§1.11). El art. 110-7.1 resuelve su
  prelación en un booleano del llamador y el art. 160-2.5 cambia el porcentaje, no la preferencia
  entre supuestos.
- **Escala autonómica y columna «Cuota íntegra»**: no aplica a este ticket. Ninguno de los dos
  artículos contiene tramos; la comprobación límite a límite de la escala aragonesa es de `W2-AR-01`
  (`src/ccaa/tests/test_aragon_scale_oracle.catala_en.md`). La deducción de este ticket se resta en
  la cuota íntegra autonómica, magnitud que publica `Aragon_scale` y que no se recalcula aquí.
