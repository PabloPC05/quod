> Using Catalonia_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CT-05 Deducciones por alquiler de la vivienda habitual: regla general y víctimas de violencia machista (arts. 612-3 y 612-11)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículo 612-3 (líneas 274-306) y artículo 612-11
(líneas 386-394). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cataluna.json`, con huella
`bdf7530b0ddcf6d2dc3ea578047258bd99437c55f48a2ffab67608e217b1310b`.

## 0. Texto de los dos artículos (cita literal)

**Artículo 612-3. Deducción por alquiler de la vivienda habitual.**

1\. Los contribuyentes pueden deducir el 10 %, hasta un máximo de 500 euros anuales, de las cantidades satisfechas en el período impositivo en concepto de alquiler de la vivienda habitual, siempre que cumplan los siguientes requisitos:

a) Que se encuentren en alguna de las siguientes situaciones:

– Tener 35 años o menos en la fecha de devengo del impuesto.

– Haber estado en paro 183 días o más durante el ejercicio.

– Tener un grado de discapacidad igual o superior al 65 %.

– Ser viudo o viuda y tener 65 años o más.

b) Que la suma de su base imponible general y del ahorro, menos el mínimo personal y familiar, no sea superior a 30.000 euros anuales.

2\. Los contribuyentes pueden deducir el 10 %, hasta un máximo de 1.000 euros anuales, de las cantidades satisfechas en el período impositivo en concepto de alquiler de la vivienda habitual, siempre que en la fecha de devengo pertenezcan a una familia numerosa o monoparental y cumplan el requisito establecido por la letra b del apartado 1.

3\. En el caso de tributación conjunta, si alguno de los declarantes se encuentra en alguna de las circunstancias especificadas por la letra a del apartado 1 y por el apartado 2, el importe máximo de la deducción es de 1.000 euros y el de la suma de la base imponible general y del ahorro, menos el mínimo personal y familiar, de la unidad familiar es de 45.000 euros.

4\. Esta deducción solo puede aplicarse una vez, con independencia de que en un mismo sujeto pasivo puedan concurrir más de una circunstancia de las establecidas por la letra a del apartado 1.

5\. Una misma vivienda no puede dar lugar a la aplicación de un importe de deducción superior a 1.000 euros. De acuerdo con esto, si en relación con una misma vivienda resulta que más de un contribuyente tiene derecho a la deducción conforme a este precepto, cada uno de ellos podrá aplicar en su declaración una deducción por este concepto por el importe que se obtenga de dividir la cantidad resultante de la aplicación del 10 % del gasto total o el límite máximo de 1.000 euros, si procede, por el número de declarantes con derecho a la deducción.

6\. A efectos de la aplicación de esta deducción, son familias numerosas las que define la Ley 40/2003, de 18 de noviembre, de protección a las familias numerosas.

8\. A efectos de la aplicación de esta deducción, y de conformidad con el artículo 94 de la Ley general tributaria, las entidades gestoras de la Seguridad Social deben facilitar la información relativa a las personas que han estado en paro más de 183 días durante el ejercicio.

**Artículo 612-11. Deducción por alquiler de la vivienda habitual de víctimas de violencia machista.**

1\. La contribuyente que acredite tener la condición de víctima de violencia machista de acuerdo con la Ley 5/2008, de 24 de abril, del derecho de las mujeres a erradicar la violencia machista, puede deducir el 20 %, hasta un máximo de 1.000 euros anuales, de las cantidades satisfechas en el periodo impositivo en concepto de alquiler de la vivienda habitual, siempre que su base imponible total, menos el mínimo personal y familiar no sea superior a 30.000 euros anuales.

El porcentaje y el importe máximo de deducción se elevan hasta el 25 % y los 1.200 euros, si, además, la persona contribuyente tiene una discapacidad igual o superior al 65 % o si tiene algún hijo o hija menor de edad a cargo.

Esta deducción se puede disfrutar como máximo durante tres ejercicios consecutivos.

2\. La condición de víctima de violencia machista se acredita por alguno de los medios de prueba establecidos a la Ley 5/2008, de 24 de abril, del derecho de las mujeres a erradicar la violencia machista.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo redondeo por magnitud legal** (ADR 003 §3.c.1 y §3.d.1, `rounding_notes` del ticket):
   el porcentaje se compone en `decimal` sobre la base, el reparto de la vivienda se arrastra en
   `decimal` y la conversión a `money` se hace una sola vez; el tope se aplica después, ya en
   `money` (ADR 003 §3.b). Los casos llevan la aritmética escrita al lado y el que discrimina una
   cadena con dos redondeos está marcado (§12.6).
2. **La cadena del apartado 5 del art. 612-3 en el orden que fija ADR 005 §4**, que es el único
   punto en el que una lectura laxa del texto cambia el resultado: dividendo
   `min(10 % × gasto total de la vivienda; 1.000)`, después reparto por
   `taxpayers_with_right_for_same_dwelling` y **después** el tope individual del apartado 1 (500) o
   del 2 (1.000). El caso de control obligatorio de ADR 005 §4 está en §12.1: dos declarantes del
   apartado 1 con 6.000,00 € de gasto total dan 300,00 € cada uno y no 250,00 €.
3. **Desigualdades** (ADR 003 §1.1):
   - «no sea superior a 30.000 euros» → `<=`: **30.000,00 € cumple** y 30.000,01 € no (§9 y §18).
   - «es de 45.000 euros» (art. 612-3.3) → `<=`: **45.000,00 € cumple** y 45.000,01 € no (§11).
   - «hasta un máximo de 500 euros» y «hasta un máximo de 1.000 euros» → tope `Money.min`; el
     importe exactamente igual al tope pertenece a la deducción (§8).
   - «Tener 35 años o menos» → `completed_age <= 35`: **35 años cumplidos cumplen** y 36 no (§3).
   - «Haber estado en paro 183 días o más» → `>= 183`: **183 cumple** y 182 no (§4). El apartado 8
     del mismo artículo dice «más de 183 días» al describir la información que suministra la
     Seguridad Social; prevalece la letra a) del apartado 1, que es la que concede el derecho, y la
     discrepancia queda en el cierre JSON como duda documental de severidad baja.
   - «grado de discapacidad igual o superior al 65 %» → `Fiscal_types.DisabilityLevel.AtLeast65`;
     `Between33And65` no llega al 65 % y `None` tampoco (§5 y §16).
   - «como máximo durante tres ejercicios consecutivos» → `years_applying_deduction <= 3` (§19).
4. **Edad a la fecha de devengo** (art. 612-3.1.a), primer guion; ADR 001 y ADR 003 §1.3): es la edad
   cumplida en `accrual_date`, recortando el aniversario al último día del mes cuando el 29 de
   febrero no existe en el año de vencimiento (`Fiscal_types.CompletedAge`). Quien cumple 35 años el
   mismo día del devengo los tiene cumplidos ese día.
5. **La viudedad con 65 años o más no se recalcula aquí**: el *scope* recibe
   `widow_or_widower_aged_65_or_over` ya resuelto por el llamador. La frontera del texto —«65 años o
   más» a la fecha de devengo— se lee así: con devengo el 31 de diciembre de 2026 cumple quien nació
   el **31 de diciembre de 1961 o antes** y no cumple quien nació el 1 de enero de 1962. Los dos
   constructores del booleano se prueban en §6; la frontera del cálculo no se puede sondear a través
   de un `boolean` y queda documentada en el cierre JSON.
6. **El importe de una deducción en cuota nunca es negativo** (ADR 003 §4.1): si la base de la
   deducción es un importe negativo, el resultado se acota en `$0.00` (§13 y §20). La clase de
   entrada `negative_money` del ticket se prueba con literales negativos en las dos bases.
7. **Sin escala autonómica en este ticket.** Los dos artículos son «porcentaje × importe con tope»
   más un reparto: no hay tramos que probar ni columna «Cuota íntegra» que contrastar. Esa
   comprobación es del ticket `W2-CT-01` (`src/ccaa/tests/test_catalonia_scale_oracle.catala_en.md`).
8. **Sin listas en la interfaz.** Ninguno de los dos *scopes* recibe una lista, así que la clase
   `empty_and_singleton_list` no la declara el ticket y no se prueba: no hay recorrido que acotar.
9. **El límite de renta es el único requisito que frena el tope**: ningún importe rescata una base
   imponible por encima del umbral (§9.3, §11.2, §18.3). Es lo que el texto dice («siempre que … no
   sea superior») y por eso los casos de umbral superado esperan `$0.00` y no un importe reducido.

## 2. Fuente del divisor: evidencia `zero_divisor`

`taxpayers_with_right_for_same_dwelling` es el divisor del reparto del art. 612-3.5 y la
`catala-metadata` congelada declara la precondición «>= 1, porque es el divisor del reparto». Se fija
el literal del cero una sola vez, para que se vea exactamente qué valor recibe el módulo, y no se
escribe ningún `#[test]` sobre él: con cero declarantes con derecho no existe reparto que hacer y el
supuesto queda fuera del dominio del *scope* (ADR 003 §4.4), no es un resultado legal que se pueda
afirmar.

```catala
declaration scope Catalonia_Divisor_De_Reparto_Cero:
  output taxpayers_with_right_for_same_dwelling content integer
```
```catala
scope Catalonia_Divisor_De_Reparto_Cero:
  # Art. 612-3.5: el divisor es «el número de declarantes con derecho a la deducción».
  # Cero está fuera de la precondición del scope (>= 1): sin declarantes con derecho no
  # hay reparto que practicar y el texto no regula el caso.
  definition taxpayers_with_right_for_same_dwelling equals 0
```

## 3. Art. 612-3.1.a), primer guion — frontera de 35 años

Gasto total de la vivienda `$5,000.00` en los cuatro casos: 10 % × 5.000,00 = 500,00, que es
exactamente el tope del apartado 1, de modo que el resultado aísla la edad.

| Nacimiento | Devengo | Edad cumplida | ¿≤ 35? | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| `\|1992-01-01\|` | `\|2026-12-31\|` | 34 | sí (u − 1) | `$500.00` |
| `\|1991-01-01\|` | `\|2026-12-31\|` | 35 | sí (u) | `$500.00` |
| `\|1991-12-31\|` | `\|2026-12-31\|` | 35 (el mismo día) | sí | `$500.00` |
| `\|1990-01-01\|` | `\|2026-12-31\|` | 36 | no (u + 1) | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Age_34:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Age_34:
  # u − 1 de los 35 años: 34 cumplidos el 31-12-2026 → la letra a) se cumple.
  # 10 % × 5.000,00 = 500,00, justo el tope del apartado 1.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Age_35:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Age_35:
  # u de los 35 años: «35 años o menos» incluye el valor exacto (ADR 003 §1.1).
  # Nacido el 01-01-1991, 35 cumplidos el 31-12-2026.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Age_35_On_Accrual_Day:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Age_35_On_Accrual_Day:
  # El aniversario cae en la fecha de devengo: los 35 años están cumplidos ese
  # mismo día, así que la circunstancia se cumple.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Age_36:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Age_36:
  # u + 1 de los 35 años: 36 cumplidos y ninguna otra circunstancia de la letra a)
  # → no hay deducción aunque el gasto sea el mismo.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 4. Art. 612-3.1.a), segundo guion — frontera de 183 días en paro

Nacido el `|1985-01-01|` (41 años el 31-12-2026), de modo que la única circunstancia que puede
cumplirse es la del paro. Gasto total `$5,000.00` → el tope de 500,00 € coincide con el producto.

| Días en paro | ¿≥ 183? | Esperado |
| ---: | :--- | ---: |
| 182 | no (u − 1) | `$0.00` |
| 183 | sí (u) | `$500.00` |
| 184 | sí | `$500.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Unemployed_182_Days:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Unemployed_182_Days:
  # u − 1 del umbral de 183 días: un día menos no da derecho a la deducción.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 182
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Unemployed_183_Days:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Unemployed_183_Days:
  # u del umbral: «183 días o más» incluye el valor exacto. El apartado 8 habla de
  # «más de 183 días» al describir la información de la Seguridad Social, pero el
  # derecho lo concede la letra a) del apartado 1, que dice «o más».
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 183
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Unemployed_184_Days:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Unemployed_184_Days:
  # u + 1 del umbral: por encima del mínimo la circunstancia se sigue cumpliendo.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 184
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```

## 5. Art. 612-3.1.a), tercer guion — frontera del 65 % de discapacidad

Nacido el `|1985-01-01|`, sin días de paro y sin viudedad: sólo puede cumplirse por discapacidad.

| `disability_level` | Grado | ¿≥ 65 %? | Esperado |
| :--- | :--- | :--- | ---: |
| `None` | sin grado | no | `$0.00` |
| `Between33And65` | 33 % a 64 % | no (por debajo del 65 %) | `$0.00` |
| `AtLeast65` | 65 % o más | sí (u) | `$500.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Disability_None:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Disability_None:
  # Sin grado de discapacidad no hay circunstancia de la letra a).
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Disability_Between33And65:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Disability_Between33And65:
  # u − 1 del umbral del 65 %: un grado del 33 % al 64 % no llega al 65 % que pide
  # el tercer guion.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals Between33And65
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Disability_AtLeast65:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Disability_AtLeast65:
  # u del umbral del 65 %: «igual o superior al 65 %» se cumple con AtLeast65.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals AtLeast65
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```

## 6. Art. 612-3.1.a), cuarto guion — viudedad con 65 años o más

El *scope* recibe la circunstancia ya resuelta (`widow_or_widower_aged_65_or_over`). Con nacimiento
el `|1985-01-01|` no hay edad ni paro ni discapacidad que interfiera.

| Booleano | Esperado |
| :--- | ---: |
| `true` (viudo con 65 años o más al devengo) | `$500.00` |
| `false` (no viudo, o viudo menor de 65) | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Widow_Over_65:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Widow_Over_65:
  # Viudo con 65 años o más a la fecha de devengo: la circunstancia se cumple.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals true
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Not_Widow_Over_65:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Not_Widow_Over_65:
  # Ni viudo con 65 años ni ninguna otra circunstancia de la letra a).
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 7. Art. 612-3.4 — la deducción se aplica una sola vez

Con las cuatro circunstancias de la letra a) cumplidas a la vez, la deducción es **una**: el
resultado es el de un único cálculo, no la suma de cuatro.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_4_Applied_Once_Only:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_4_Applied_Once_Only:
  # Las cuatro circunstancias concurren (35 años, 200 días de paro, grado >= 65 % y
  # viudedad con 65 años o más). «Esta deducción solo puede aplicarse una vez»: el
  # resultado es 10 % x 5.000,00 = 500,00, no 4 x 500,00.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 200
  definition result.disability_level equals AtLeast65
  definition result.widow_or_widower_aged_65_or_over equals true
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```

## 8. Topes de 500 y 1.000 euros del art. 612-3 (apartados 1 y 2)

Con un único declarante el reparto del apartado 5 divide por 1 y no altera nada. La base que agota
el tope de 500 es `500 ÷ 0,10 = 5.000,00` € y la que agota el de 1.000 es `10.000,00` €.

| Caso | Gasto total | Producto 10 % | Tope | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| apartado 1, u − 0,01 | `$4,999.90` | 499,99 | 500 | `$499.99` |
| apartado 1, u | `$5,000.00` | 500,00 | 500 | `$500.00` |
| apartado 1, u + 0,01 | `$5,000.10` | 500,01 | 500 | `$500.00` |
| apartado 1, tope recortando | `$5,010.00` | 501,00 | 500 | `$500.00` |
| apartado 1, lejos del tope | `$12,000.00` | 1.200,00 | 500 | `$500.00` |
| apartado 2, u − 0,01 | `$9,999.90` | 999,99 | 1.000 | `$999.99` |
| apartado 2, u | `$10,000.00` | 1.000,00 | 1.000 | `$1,000.00` |
| apartado 2, u + 0,01 | `$10,000.10` | 1.000,01 | 1.000 | `$1,000.00` |
| apartado 2, tope recortando | `$10,010.00` | 1.001,00 | 1.000 | `$1,000.00` |

Los puntos bajos del importe (`$0.00`, `$0.01` y `$0.05`) fijan además el suelo y el redondeo al
céntimo: 10 % × 0,01 = 0,001 → `$0.00`; 10 % × 0,05 = 0,005 → `$0.01` (mitad alejándose de cero).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1_Cap_Under:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1_Cap_Under:
  # u − 0,01 del tope de 500: 10 % x 4.999,90 = 499,99, que no llega al tope.
  definition result.total_dwelling_rent_expenditure equals $4,999.90
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $499.99
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1_Cap_At:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1_Cap_At:
  # u del tope de 500: 10 % x 5.000,00 = 500,00 exactos, el propio tope.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1_Cap_Over:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1_Cap_Over:
  # u + 0,01 del tope: 10 % x 5.000,10 = 500,01 y el tope lo deja en 500,00.
  definition result.total_dwelling_rent_expenditure equals $5,000.10
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1_Cap_Biting:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1_Cap_Biting:
  # 10 % x 5.010,00 = 501,00: el tope recorta 1,00 euro.
  definition result.total_dwelling_rent_expenditure equals $5,010.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1_Cap_Far_Above:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1_Cap_Far_Above:
  # 10 % x 12.000,00 = 1.200,00 con el tope del apartado 1: la deducción es 500,00
  # y no 1.200,00 ni 1.000,00, porque la familia no es numerosa ni monoparental.
  definition result.total_dwelling_rent_expenditure equals $12,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_2_Cap_Under:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_2_Cap_Under:
  # u − 0,01 del tope de 1.000 del apartado 2 (familia numerosa):
  # 10 % x 9.999,90 = 999,99.
  definition result.total_dwelling_rent_expenditure equals $9,999.90
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_2_Cap_At:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_2_Cap_At:
  # u del tope de 1.000: 10 % x 10.000,00 = 1.000,00 exactos.
  definition result.total_dwelling_rent_expenditure equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_2_Cap_Over:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_2_Cap_Over:
  # u + 0,01 del tope: 10 % x 10.000,10 = 1.000,01 y el tope lo deja en 1.000,00.
  definition result.total_dwelling_rent_expenditure equals $10,000.10
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_2_Cap_Biting:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_2_Cap_Biting:
  # 10 % x 10.010,00 = 1.001,00: el tope del apartado 2 recorta 1,00 euro.
  definition result.total_dwelling_rent_expenditure equals $10,010.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Zero_Expenditure:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Zero_Expenditure:
  # Gasto total cero: 10 % x 0,00 = 0,00 aunque la letra a) se cumpla.
  definition result.total_dwelling_rent_expenditure equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_One_Cent_Expenditure:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_One_Cent_Expenditure:
  # Punto bajo del importe: 10 % x 0,01 = 0,001, que redondeado al céntimo es 0,00.
  definition result.total_dwelling_rent_expenditure equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Five_Cents_Expenditure:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Five_Cents_Expenditure:
  # 10 % x 0,05 = 0,005: el redondeo de money al céntimo más próximo, mitad
  # alejándose de cero, da 0,01 (ADR 003 §3.d).
  definition result.total_dwelling_rent_expenditure equals $0.05
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.01
```

## 9. Art. 612-3.1.b) — frontera de 30.000 euros en tributación individual

Gasto total `$5,000.00` y 34 años en todos los casos: 10 % × 5.000,00 = 500,00.

| `taxpayer_income_minus_allowance` | ¿≤ 30.000? | Esperado |
| ---: | :--- | ---: |
| `$29,999.99` | sí (u − 0,01) | `$500.00` |
| `$30,000.00` | sí (u, «no sea superior a») | `$500.00` |
| `$30,000.01` | no (u + 0,01) | `$0.00` |
| `$40,000.00` | no: el umbral de 45.000 es sólo de la conjunta | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1b_Individual_Under:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1b_Individual_Under:
  # u − 0,01 del umbral de 30.000 en individual: 29.999,99 no es superior.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $29,999.99
  definition result.family_unit_income_minus_allowance equals $29,999.99
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1b_Individual_At:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1b_Individual_At:
  # u del umbral: «no sea superior a 30.000» es <= (ADR 003 §1.1), así que
  # 30.000,00 cumple.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  definition result.family_unit_income_minus_allowance equals $30,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1b_Individual_Over:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1b_Individual_Over:
  # u + 0,01 del umbral: 30.000,01 supera el límite y no hay deducción.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  definition result.family_unit_income_minus_allowance equals $30,000.01
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1b_Joint_Limit_Not_Individual:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1b_Joint_Limit_Not_Individual:
  # 40.000,00 en tributación individual: el umbral de 45.000 es del apartado 3 y
  # se mide sobre la unidad familiar de la conjunta, así que no rescata esta
  # declaración individual y el resultado es cero.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $40,000.00
  definition result.family_unit_income_minus_allowance equals $40,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_1b_Individual_Ignores_Family_Unit:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_1b_Individual_Ignores_Family_Unit:
  # La letra b) del apartado 1 mide «su» base imponible, la del contribuyente: en
  # individual el dato de la unidad familiar no interviene, aunque aquí sea de
  # 60.000,00. 10 % x 5.000,00 = 500,00.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $60,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```

## 10. Art. 612-3.2 — familia numerosa o monoparental: el tope pasa a 1.000 euros

El apartado 2 exige pertenecer a la familia numerosa o monoparental **a la fecha de devengo** y
cumplir la letra b) del apartado 1; **no** exige ninguna circunstancia de la letra a). Gasto total
`$5,010.00` en los tres primeros casos: 10 % × 5.010,00 = 501,00, importe que el tope del apartado 1
recortaría a 500,00 y el del apartado 2 deja pasar. Esa es la prueba de que el apartado 2 prevalece.

| Caso | Gasto | Edad | Renta | ¿Familia numerosa? | Esperado |
| :--- | ---: | ---: | ---: | :--- | ---: |
| tope del apartado 2 sobre el del 1 | `$5,010.00` | 34 | 20.000 | sí | `$501.00` |
| sin circunstancia de la letra a) | `$5,010.00` | 41 | 20.000 | sí | `$501.00` |
| familia numerosa pero renta 30.000,01 | `$5,010.00` | 34 | 30.000,01 | sí | `$0.00` |
| no es familia numerosa ni monoparental | `$5,010.00` | 41 | 20.000 | no | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_2_Prevails_Over_Cap_500:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_2_Prevails_Over_Cap_500:
  # Familia numerosa: el tope es el del apartado 2 (1.000), así que
  # 10 % x 5.010,00 = 501,00 se aplica entero; con el tope del apartado 1
  # habría sido 500,00.
  definition result.total_dwelling_rent_expenditure equals $5,010.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $501.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_2_Without_Letter_A:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_2_Without_Letter_A:
  # 41 años, sin paro, sin discapacidad y sin viudedad: el apartado 2 no pide la
  # letra a), sólo pertenecer a la familia numerosa y cumplir la letra b).
  definition result.total_dwelling_rent_expenditure equals $5,010.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $501.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_2_Requires_Letter_B:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_2_Requires_Letter_B:
  # El apartado 2 exige «cumplan el requisito establecido por la letra b del
  # apartado 1»: con 30.000,01 de renta no hay deducción aunque la familia sea
  # numerosa y la edad cumpla.
  definition result.total_dwelling_rent_expenditure equals $5,010.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  definition result.family_unit_income_minus_allowance equals $30,000.01
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_2_Not_A_Large_Family:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_2_Not_A_Large_Family:
  # 41 años y sin familia numerosa ni monoparental: no hay supuesto de hecho al
  # que aplicar el 10 %.
  definition result.total_dwelling_rent_expenditure equals $5,010.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 11. Art. 612-3.3 — tributación conjunta: tope de 1.000 y límite de 45.000 euros

En la conjunta el tope es de 1.000 euros para toda la declaración (un solo tope, ADR 005 §5) y el
límite de renta se mide sobre la suma de la unidad familiar con 45.000 euros. En todos los casos de
esta sección se fija `taxpayers_with_right_for_same_dwelling` a 1: una declaración conjunta es una
sola declaración y no hay reparto que hacer (ADR 005 §5). El gasto total de 6.000,00 € da
10 % × 6.000,00 = 600,00, importe que en individual recortaría el tope de 500,00 y que aquí pasa
entero: es la prueba de que el apartado 3 prevalece.

| Caso | Renta de la unidad familiar | Gasto | Esperado |
| :--- | ---: | ---: | ---: |
| tope de la conjunta sobre el del apartado 1 | `$45,000.00` | `$6,000.00` | `$600.00` |
| u + 0,01 del límite de la conjunta | `$45,000.01` | `$6,000.00` | `$0.00` |
| u − 0,01 del límite de la conjunta | `$44,999.99` | `$6,000.00` | `$600.00` |
| 40.000 en conjunta: el límite de 30.000 no se aplica | `$40,000.00` | `$6,000.00` | `$600.00` |
| tope de la conjunta recortando | `$20,000.00` | `$15,000.00` | `$1,000.00` |
| conjunta con familia numerosa: un solo tope | `$20,000.00` | `$6,000.00` | `$600.00` |
| conjunta sin circunstancias: el tope no crea derecho | `$20,000.00` | `$6,000.00` | `$0.00` |
| contraste en individual con el mismo gasto | `$20,000.00` | `$6,000.00` | `$500.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_3_Joint_Cap_Prevails:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_3_Joint_Cap_Prevails:
  # Conjunta con 34 años y 45.000,00 de renta de la unidad familiar:
  # 10 % x 6.000,00 = 600,00 y el tope de la conjunta (1.000) no lo recorta.
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $45,000.00
  definition result.family_unit_income_minus_allowance equals $45,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_3_Joint_Income_Over:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_3_Joint_Income_Over:
  # u + 0,01 del límite de 45.000 de la unidad familiar: 45.000,01 no da derecho.
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $45,000.01
  definition result.family_unit_income_minus_allowance equals $45,000.01
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_3_Joint_Income_Under:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_3_Joint_Income_Under:
  # u − 0,01 del límite de 45.000: 44.999,99 cumple.
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $44,999.99
  definition result.family_unit_income_minus_allowance equals $44,999.99
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_3_Joint_Ignores_Individual_Limit:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_3_Joint_Ignores_Individual_Limit:
  # 40.000,00 en conjunta: el apartado 3 sustituye el límite de 30.000 por el de
  # 45.000 de la unidad familiar, así que la deducción existe y vale 600,00.
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $40,000.00
  definition result.family_unit_income_minus_allowance equals $40,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_3_Joint_Cap_Biting:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_3_Joint_Cap_Biting:
  # 10 % x 15.000,00 = 1.500,00 y el tope de la conjunta lo deja en 1.000,00.
  definition result.total_dwelling_rent_expenditure equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_3_Joint_Large_Family_One_Cap:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_3_Joint_Large_Family_One_Cap:
  # Conjunta y familia numerosa a la vez: los dos apartados llevan al mismo tope
  # de 1.000 euros, que no se acumula. 10 % x 6.000,00 = 600,00.
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_3_Joint_No_Circumstances:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_3_Joint_No_Circumstances:
  # La conjunta no concede el derecho por sí sola: con 41 años, sin paro, sin
  # discapacidad, sin viudedad y sin familia numerosa el resultado es cero.
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_3_Individual_Keeps_Cap_500:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_3_Individual_Keeps_Cap_500:
  # El mismo gasto de 6.000,00 en individual: 10 % = 600,00 pero el tope del
  # apartado 1 lo deja en 500,00. Contrasta con el caso de la conjunta.
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```

## 12. Art. 612-3.5 — reparto entre los declarantes con derecho a la misma vivienda

La cadena es `min(10 % × gasto total; 1.000) ÷ n` y **después** el tope individual. Los valores
esperados se calculan con esa cadena, no con `min(10 % × gasto total; tope) ÷ n`, que es la lectura
que ADR 005 §4 descarta.

| Caso | Gasto total | n | Dividendo `min(10 %; 1.000)` | Parte | Tope | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| caso de control ADR 005 §4 | `$6,000.00` | 2 | 600,00 | 300,00 | 500 | `$300.00` |
| dos declarantes | `$8,000.00` | 2 | 800,00 | 400,00 | 500 | `$400.00` |
| tres declarantes | `$8,000.00` | 3 | 800,00 | 266,6666… | 500 | `$266.67` |
| dividendo con el tope de 1.000 | `$12,000.00` | 2 | 1.000,00 | 500,00 | 500 | `$500.00` |
| dividendo con el tope de 1.000 | `$12,000.00` | 4 | 1.000,00 | 250,00 | 500 | `$250.00` |
| redondeo único de la cadena | `$1,000.05` | 2 | 100,005 | 50,0025 | 500 | `$50.00` |
| familia numerosa | `$6,000.00` | 2 | 600,00 | 300,00 | 1.000 | `$300.00` |
| familia numerosa, dividendo topado | `$20,000.00` | 2 | 1.000,00 | 500,00 | 1.000 | `$500.00` |
| dividendo de 1.000 con dos partes iguales | `$10,000.00` | 2 | 1.000,00 | 500,00 | 500 | `$500.00` |

El caso de control da 300,00 y no 250,00: 250,00 saldría de aplicar el tope de 500 antes de repartir
(500 ÷ 2), que es justo lo que ADR 005 §4 descarta. El caso del redondeo único discrimina la cadena
en `decimal` de una cadena en `money`: si se redondeara el dividendo a céntimos antes de dividir,
100,005 → 100,01 y la mitad sería 50,005 → 50,01; con un solo redondeo al final el importe es
`$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Control_Case_Two_Taxpayers:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Control_Case_Two_Taxpayers:
  # Caso de control obligatorio de ADR 005 §4: dos declarantes del apartado 1 con
  # 6.000,00 de gasto total. Dividendo min(10 % x 6.000,00; 1.000) = 600,00;
  # reparto 600,00 / 2 = 300,00; tope individual de 500 no muerde. Esperado
  # 300,00 y NO 250,00 (que saldría de topar antes de repartir).
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Two_Taxpayers:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Two_Taxpayers:
  # 8.000,00 de gasto total: dividendo 800,00; 800,00 / 2 = 400,00.
  definition result.total_dwelling_rent_expenditure equals $8,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  assertion result.primary_residence_rent_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Three_Taxpayers:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Three_Taxpayers:
  # 8.000,00 de gasto total y tres declarantes con derecho: 800,00 / 3 =
  # 266,6666... → 266,67 con un solo redondeo al céntimo.
  definition result.total_dwelling_rent_expenditure equals $8,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 3
  assertion result.primary_residence_rent_deduction = $266.67
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Dividend_Cap_Two_Taxpayers:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Dividend_Cap_Two_Taxpayers:
  # 10 % x 12.000,00 = 1.200,00, pero el dividendo está topado en 1.000,00
  # («una misma vivienda no puede dar lugar a ... más de 1.000 euros»):
  # 1.000,00 / 2 = 500,00, que es además el tope individual del apartado 1.
  definition result.total_dwelling_rent_expenditure equals $12,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Dividend_Cap_Four_Taxpayers:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Dividend_Cap_Four_Taxpayers:
  # Mismo gasto de 12.000,00 con cuatro declarantes con derecho:
  # 1.000,00 / 4 = 250,00.
  definition result.total_dwelling_rent_expenditure equals $12,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 4
  assertion result.primary_residence_rent_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Single_Rounding:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Single_Rounding:
  # Redondeo único de toda la cadena (ADR 003 §3.c.1 y rounding_notes del
  # ticket): dividendo 10 % x 1.000,05 = 100,005; 100,005 / 2 = 50,0025; un solo
  # redondeo al céntimo → 50,00. Con dos redondeos daría 50,01.
  definition result.total_dwelling_rent_expenditure equals $1,000.05
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  assertion result.primary_residence_rent_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Large_Family_Two_Taxpayers:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Large_Family_Two_Taxpayers:
  # Familia numerosa con 6.000,00 de gasto y dos declarantes: dividendo 600,00,
  # 600,00 / 2 = 300,00 y el tope del apartado 2 (1.000) no muerde.
  definition result.total_dwelling_rent_expenditure equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Large_Family_Dividend_Cap:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Large_Family_Dividend_Cap:
  # 10 % x 20.000,00 = 2.000,00, dividendo topado en 1.000,00: 1.000,00 / 2 =
  # 500,00, por debajo del tope del apartado 2.
  definition result.total_dwelling_rent_expenditure equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_5_Cap_And_Share_Coincide:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_5_Cap_And_Share_Coincide:
  # 10 % x 10.000,00 = 1.000,00, que es a la vez el tope del dividendo y el del
  # apartado 2; con dos declarantes del apartado 1 la parte es 500,00 y el tope
  # individual de 500 no recorta nada más.
  definition result.total_dwelling_rent_expenditure equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  assertion result.primary_residence_rent_deduction = $500.00
```

## 13. Clase `negative_money` — importe negativo en el gasto total

El gasto es una cantidad satisfecha: un importe negativo es un dato fuera de dominio (ADR 003
§4.4), pero el importe de una deducción en cuota no puede restar de la cuota, así que el resultado
se acota en `$0.00` (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Negative_Expenditure:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Negative_Expenditure:
  # Gasto total negativo: 10 % x (-1.000,00) = -100,00, que como deducción en
  # cuota no puede restar y se acota en 0,00 (ADR 003 §4.1).
  definition result.total_dwelling_rent_expenditure equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Negative_Cent_Expenditure:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Negative_Cent_Expenditure:
  # Un céntimo negativo: 10 % x (-0,01) = -0,001 → 0,00, nunca un importe que
  # reste de la cuota.
  definition result.total_dwelling_rent_expenditure equals -$0.01
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 14. Clase `boundary_dates` — fin de mes, 29 de febrero y aniversario

Todos los casos llevan gasto total `$5,000.00` (10 % = 500,00, exactamente el tope) y ninguna otra
circunstancia que la edad, de modo que el resultado aísla el cómputo de la edad a la fecha de
devengo (ADR 001 y ADR 003 §2.2).

| Nacimiento | Devengo | Edad | Esperado |
| :--- | :--- | ---: | ---: |
| `\|1990-12-31\|` | `\|2026-12-30\|` (víspera del aniversario) | 35 | `$500.00` |
| `\|1990-12-31\|` | `\|2026-12-31\|` (aniversario, fin de año) | 36 | `$0.00` |
| `\|1990-06-30\|` | `\|2026-06-29\|` (víspera, fin de mes) | 35 | `$500.00` |
| `\|1990-06-30\|` | `\|2026-06-30\|` (fin de mes) | 36 | `$0.00` |
| `\|1992-02-29\|` | `\|2026-02-28\|` (aniversario recortado al 28) | 34 | `$500.00` |
| `\|1988-02-29\|` | `\|2024-02-29\|` (devengo en 29 de febrero bisiesto) | 36 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_Day_Before_Anniversary:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_Day_Before_Anniversary:
  # Nacido el 31-12-1990 y devengo el 30-12-2026: el aniversario no ha llegado,
  # 35 años cumplidos → la letra a) se cumple.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_Year_End_Anniversary:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_Year_End_Anniversary:
  # El mismo contribuyente con devengo el 31-12-2026 (fin de año): cumple 36 años
  # ese día y ya no tiene derecho por la letra a).
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_End_Of_Month_Before:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_End_Of_Month_Before:
  # Nacido el 30-06-1990 y devengo el 29-06-2026: 35 años, porque el aniversario
  # cae al día siguiente.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-06-30|
  definition result.accrual_date equals |2026-06-29|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_End_Of_Month_On:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_End_Of_Month_On:
  # Devengo el 30-06-2026, que es el propio aniversario: 36 años cumplidos.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_Leap_Day_Birth:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_Leap_Day_Birth:
  # Nacido el 29-02-1992 y devengo el 28-02-2026: el aniversario de 2026 no
  # tiene 29 de febrero, así que se recorta al último día del mes (ADR 003 §2.2)
  # y tiene 34 años → la letra a) se cumple.
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_Leap_Accrual:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_Oracle_Catalonia_Art612_3_Boundary_Date_Leap_Accrual:
  # Nacido el 29-02-1988 con devengo el 29-02-2024 (año bisiesto): 36 años
  # cumplidos, fuera del límite de la letra a).
  definition result.total_dwelling_rent_expenditure equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.family_unit_income_minus_allowance equals $20,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 15. Art. 612-11.1, párrafo primero — 20 % con el máximo de 1.000 euros

Víctima acreditada, sin discapacidad del 65 % ni hijo menor a cargo, renta de 25.000,00 € y primer
ejercicio de disfrute en todos los casos. La base que agota el tope es `1.000 ÷ 0,20 = 5.000,00` €.

| Cantidades satisfechas | Producto 20 % | Tope | Esperado |
| ---: | ---: | ---: | ---: |
| `$4,999.95` (u − 0,01) | 999,99 | 1.000 | `$999.99` |
| `$5,000.00` (u) | 1.000,00 | 1.000 | `$1,000.00` |
| `$5,000.05` (u + 0,01) | 1.000,01 | 1.000 | `$1,000.00` |
| `$8,000.00` (tope recortando) | 1.600,00 | 1.000 | `$1,000.00` |
| `$4,000.00` | 800,00 | 1.000 | `$800.00` |
| `$0.00` | 0,00 | 1.000 | `$0.00` |
| `$0.02` | 0,004 → redondeo | 1.000 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Cap_Under:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Cap_Under:
  # u − 0,01 del tope de 1.000: 20 % x 4.999,95 = 999,99.
  definition result.rent_amounts_paid equals $4,999.95
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Cap_At:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Cap_At:
  # u del tope: 20 % x 5.000,00 = 1.000,00 exactos.
  definition result.rent_amounts_paid equals $5,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Cap_Over:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Cap_Over:
  # u + 0,01 del tope: 20 % x 5.000,05 = 1.000,01 y el tope lo deja en 1.000,00.
  definition result.rent_amounts_paid equals $5,000.05
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Cap_Biting:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Cap_Biting:
  # 20 % x 8.000,00 = 1.600,00: el tope de 1.000 recorta 600,00.
  definition result.rent_amounts_paid equals $8,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Base_Percentage:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Base_Percentage:
  # 20 % x 4.000,00 = 800,00, por debajo del tope: fija el 20 % del párrafo
  # primero frente al 25 % del segundo.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Zero_Rent:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Zero_Rent:
  # Cantidades satisfechas cero: 20 % x 0,00 = 0,00.
  definition result.rent_amounts_paid equals $0.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Two_Cents_Rent:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Two_Cents_Rent:
  # 20 % x 0,02 = 0,004, que redondeado al céntimo es 0,00.
  definition result.rent_amounts_paid equals $0.02
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $0.00
```

## 16. Art. 612-11.1, párrafo segundo — 25 % con el máximo de 1.200 euros

La elevación exige «una discapacidad igual o superior al 65 % **o** … algún hijo o hija menor de
edad a cargo». La base que agota el tope es `1.200 ÷ 0,25 = 4.800,00` €.

| Caso | Satisfechas | Producto | Tope | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| hijo menor, u − 0,01 | `$4,799.96` | 1.199,99 | 1.200 | `$1,199.99` |
| hijo menor, u | `$4,800.00` | 1.200,00 | 1.200 | `$1,200.00` |
| hijo menor, u + 0,01 | `$4,800.04` | 1.200,01 | 1.200 | `$1,200.00` |
| hijo menor, tope recortando | `$6,000.00` | 1.500,00 | 1.200 | `$1,200.00` |
| hijo menor frente al 1.000 del párrafo primero | `$5,000.00` | 1.250,00 | 1.200 | `$1,200.00` |
| discapacidad ≥ 65 %, sin hijo | `$4,800.00` | 1.200,00 | 1.200 | `$1,200.00` |
| discapacidad ≥ 65 %, sin tope | `$4,000.00` | 1.000,00 | 1.200 | `$1,000.00` |
| discapacidad 33 %-64 %, sin hijo: no eleva | `$4,800.00` | 960,00 | 1.000 | `$960.00` |
| las dos circunstancias a la vez: no se suman | `$4,800.00` | 1.200,00 | 1.200 | `$1,200.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Enhanced_Cap_Under:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Enhanced_Cap_Under:
  # Hijo menor a cargo, u − 0,01 del tope de la cuantía elevada:
  # 25 % x 4.799,96 = 1.199,99.
  definition result.rent_amounts_paid equals $4,799.96
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,199.99
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Enhanced_Cap_At:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Enhanced_Cap_At:
  # u del tope elevado: 25 % x 4.800,00 = 1.200,00 exactos.
  definition result.rent_amounts_paid equals $4,800.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Enhanced_Cap_Over:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Enhanced_Cap_Over:
  # u + 0,01 del tope elevado: 25 % x 4.800,04 = 1.200,01 → 1.200,00.
  definition result.rent_amounts_paid equals $4,800.04
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Enhanced_Cap_Biting:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Enhanced_Cap_Biting:
  # 25 % x 6.000,00 = 1.500,00: el tope elevado recorta 300,00.
  definition result.rent_amounts_paid equals $6,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Enhanced_Prevails_Over_Base_Cap:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Enhanced_Prevails_Over_Base_Cap:
  # 25 % x 5.000,00 = 1.250,00 con el tope elevado de 1.200: la misma base sin
  # hijo menor a cargo ni discapacidad habría dado 1.000,00. Es la prueba de que
  # el párrafo segundo prevalece sobre el primero.
  definition result.rent_amounts_paid equals $5,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Enhanced_By_Disability:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Enhanced_By_Disability:
  # Discapacidad igual o superior al 65 % sin hijo menor a cargo:
  # 25 % x 4.800,00 = 1.200,00, el tope elevado exacto.
  definition result.rent_amounts_paid equals $4,800.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals AtLeast65
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Enhanced_By_Disability_Below_Cap:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Enhanced_By_Disability_Below_Cap:
  # 25 % x 4.000,00 = 1.000,00 con el tope elevado: el porcentaje elevado
  # también actúa por debajo del tope.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals AtLeast65
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Disability_Between33And65_No_Enhancement:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Disability_Between33And65_No_Enhancement:
  # Un grado del 33 % al 64 % no llega al 65 % que pide el párrafo segundo, así
  # que se aplica el 20 % con el tope de 1.000: 20 % x 4.800,00 = 960,00.
  definition result.rent_amounts_paid equals $4,800.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals Between33And65
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $960.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Both_Enhancements_Not_Cumulative:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Both_Enhancements_Not_Cumulative:
  # Discapacidad >= 65 % e hijo menor a cargo a la vez: la elevación es una sola
  # (25 % y 1.200), no se duplica. 25 % x 4.800,00 = 1.200,00.
  definition result.rent_amounts_paid equals $4,800.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals AtLeast65
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $1,200.00
```

## 17. Art. 612-11.1 y 2 — la condición de víctima tiene que estar acreditada

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Not_Accredited:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Not_Accredited:
  # Sin acreditación por los medios de la Ley 5/2008 no hay derecho, aunque la
  # renta y el alquiler cumplan el resto de los requisitos.
  definition result.rent_amounts_paid equals $5,000.00
  definition result.gender_violence_victim_accredited equals false
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Not_Accredited_Enhanced:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Not_Accredited_Enhanced:
  # La falta de acreditación frena también la cuantía elevada: el párrafo
  # segundo eleva «el porcentaje y el importe máximo» de la deducción del
  # párrafo primero, no crea una deducción distinta.
  definition result.rent_amounts_paid equals $5,000.00
  definition result.gender_violence_victim_accredited equals false
  definition result.disability_level equals AtLeast65
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $0.00
```

## 18. Art. 612-11.1 — frontera de 30.000 euros

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Income_Under:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Income_Under:
  # u − 0,01 del umbral de 30.000: 29.999,99 cumple. 20 % x 4.000,00 = 800,00.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $29,999.99
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Income_At:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Income_At:
  # u del umbral: «no sea superior a 30.000 euros anuales» es <= (ADR 003 §1.1),
  # así que 30.000,00 cumple.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Income_Over:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Income_Over:
  # u + 0,01 del umbral: 30.000,01 no da derecho a la deducción.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Income_Over_Enhanced:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Income_Over_Enhanced:
  # El límite de renta del párrafo primero se aplica también a la cuantía
  # elevada: 30.000,01 con hijo menor a cargo deja la deducción en 0,00.
  definition result.rent_amounts_paid equals $4,800.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $0.00
```

## 19. Art. 612-11.1, párrafo tercero — máximo tres ejercicios consecutivos

`years_applying_deduction` cuenta el ejercicio que se está declarando (1 es el primero en que se
disfruta). «Como máximo durante tres ejercicios consecutivos» → 1, 2 y 3 dan derecho; el cuarto, no.

| Ejercicio | ¿≤ 3? | Esperado (20 % × 4.000,00 = 800,00) |
| ---: | :--- | ---: |
| 1 | sí | `$800.00` |
| 2 | sí | `$800.00` |
| 3 | sí (u) | `$800.00` |
| 4 | no (u + 1) | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_First_Year:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_First_Year:
  # Primer ejercicio de disfrute: cabe dentro de los tres consecutivos.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Second_Year:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Second_Year:
  # Segundo ejercicio consecutivo.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 2
  assertion result.gender_violence_rent_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Third_Year_At_Limit:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Third_Year_At_Limit:
  # u de la frontera: el tercer ejercicio es el último que cabe («como máximo
  # durante tres ejercicios consecutivos»).
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 3
  assertion result.gender_violence_rent_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Fourth_Year_Over_Limit:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Fourth_Year_Over_Limit:
  # u + 1 de la frontera: el cuarto ejercicio consecutivo queda fuera.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 4
  assertion result.gender_violence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Fourth_Year_Enhanced:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Fourth_Year_Enhanced:
  # El límite de los tres ejercicios no se salta por tener la cuantía elevada.
  definition result.rent_amounts_paid equals $4,800.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals AtLeast65
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 4
  assertion result.gender_violence_rent_deduction = $0.00
```

## 20. Art. 612-11 — clase `negative_money` y redondeo al céntimo

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Negative_Rent:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Negative_Rent:
  # Cantidades satisfechas negativas: 20 % x (-500,00) = -100,00, que como
  # deducción en cuota no puede restar de la cuota y se acota en 0,00
  # (ADR 003 §4.1).
  definition result.rent_amounts_paid equals -$500.00
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Negative_Cent_Rent:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Negative_Cent_Rent:
  # Un céntimo negativo: 20 % x (-0,01) = -0,002 → 0,00.
  definition result.rent_amounts_paid equals -$0.01
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Rounding_Base:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Rounding_Base:
  # 20 % x 1.000,02 = 200,004 → 200,00 con un solo redondeo al céntimo.
  definition result.rent_amounts_paid equals $1,000.02
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_11_Rounding_Enhanced_Half_Up:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_Oracle_Catalonia_Art612_11_Rounding_Enhanced_Half_Up:
  # 25 % x 1.000,02 = 250,005: la mitad exacta se redondea alejándose de cero y
  # da 250,01 (ADR 003 §3.d).
  definition result.rent_amounts_paid equals $1,000.02
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $25,000.00
  definition result.years_applying_deduction equals 1
  assertion result.gender_violence_rent_deduction = $250.01
```

## 21. Recapitulación de los escenarios

| Sección | Artículo | Escenarios |
| :--- | :--- | ---: |
| §3 | 612-3.1.a) 35 años | 4 |
| §4 | 612-3.1.a) 183 días | 3 |
| §5 | 612-3.1.a) 65 % de discapacidad | 3 |
| §6 | 612-3.1.a) viudedad con 65 años | 2 |
| §7 | 612-3.4 una sola vez | 1 |
| §8 | 612-3.1 y 2, topes de 500 y 1.000 | 12 |
| §9 | 612-3.1.b) 30.000 en individual | 5 |
| §10 | 612-3.2 familia numerosa o monoparental | 4 |
| §11 | 612-3.3 conjunta: 1.000 y 45.000 | 8 |
| §12 | 612-3.5 reparto entre declarantes | 9 |
| §13 | 612-3, `negative_money` | 2 |
| §14 | 612-3, `boundary_dates` | 6 |
| §15 | 612-11.1 primer párrafo: 20 % y 1.000 | 7 |
| §16 | 612-11.1 segundo párrafo: 25 % y 1.200 | 9 |
| §17 | 612-11.1 y 2 acreditación | 2 |
| §18 | 612-11.1 límite de 30.000 | 4 |
| §19 | 612-11.1 tres ejercicios | 5 |
| §20 | 612-11 `negative_money` y redondeo | 4 |
| **Total** | | **90** |

Cada frontera de dinero lleva los puntos `u − 0,01`, `u` y `u + 0,01` escritos en el nombre del caso
o en su comentario, para que `scripts/check_boundaries.py` pueda cruzarlos con los umbrales del
backlog: los topes de 500 (§8.1-§8.3) y de 1.000 (§8.6-§8.8 y §15.1-§15.3) y los dos umbrales de
renta (§9.1-§9.3 y §11.1-§11.3, más §18.1-§18.3). Los tres umbrales de porcentaje (10 %, 20 % y
25 %) no se prueban como «u ± 0,01» porque no son importes: se prueban cambiando de rama con la
misma base (§15.5 frente a §16.5) y con el tope que cada uno agota (§8 y §16.1-§16.4). Los umbrales
de edad y de días se prueban en sus valores enteros contiguos (34/35/36 y 182/183/184).
