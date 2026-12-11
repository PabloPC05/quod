> Using Andalucia_housing_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AN-03 Deducciones por vivienda habitual: inversión (protegida y jóvenes) y alquiler

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el
módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículo 9 (líneas 243-266) y artículo 10 (líneas
267-288); art. 68.1 LIRPF en la redacción vigente a 31 de diciembre de 2012, instantánea
`LIRPF_35_2006_PRE2013` de `sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md` (líneas
1856-1860). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/andalucia.json`, con huella
`9a42a0f14067f8b3914c6cc4b78860a68becdd825a5220539b06dc8f013eb32f`.

## 0. Texto de los dos artículos (cita literal)

**Artículo 9. Deducción autonómica por inversión en vivienda habitual que tenga la consideración de protegida y por las personas jóvenes.**

1\. Sin perjuicio de la aplicación del tramo autonómico de la deducción por inversión en vivienda habitual establecida en la normativa estatal del impuesto sobre la renta de las personas físicas, en los casos que proceda, se establece una deducción del 6 % por las cantidades satisfechas en el período impositivo por la adquisición o rehabilitación del inmueble que constituya o vaya a constituir la vivienda habitual del contribuyente, siempre que concurra alguna de las siguientes condiciones en la fecha del devengo del impuesto:

a) Que la vivienda tenga la calificación de protegida, de conformidad con la normativa de la Comunidad Autónoma de Andalucía.

b) Que el adquirente sea menor de 35 años. En caso de tributación conjunta, el requisito de la edad deberá cumplirlo, al menos, uno de los cónyuges o, en su caso, el padre o la madre en el supuesto de familias monoparentales.

2\. Para la aplicación de la deducción es requisito que la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros, en tributación individual, o a 30.000 euros, en caso de tributación conjunta.

3\. La base y el límite máximo de la deducción prevista en el apartado 1 se determinarán de acuerdo con los requisitos y circunstancias previstos en la normativa estatal del impuesto sobre la renta de las personas físicas vigente a 31 de diciembre de 2012. La base máxima de esta deducción será de 9.040 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

**Artículo 10. Deducción autonómica por cantidades invertidas en el alquiler de vivienda habitual.**

1\. Tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción del 15%, con un límite máximo de 1.200 euros anuales, de las cantidades satisfechas en el período impositivo por alquiler de la que constituya su vivienda habitual, los contribuyentes que a la fecha de devengo del impuesto sean menores de 35 años o mayores de 65 años o que tengan la consideración de víctima de violencia doméstica, víctima del terrorismo o de personas afectadas, siempre que concurran los siguientes requisitos:

a) Que la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros en tributación individual o a 30.000 euros en caso de tributación conjunta.

b) Que el contribuyente identifique al arrendador o arrendadora de la vivienda haciendo constar su número de identificación fiscal (NIF) en la correspondiente autoliquidación.

2\. No obstante, cuando a la fecha del devengo del impuesto el contribuyente tenga la consideración de persona con discapacidad, siempre que concurran los requisitos de los párrafos a) y b) del apartado anterior, la deducción prevista en este artículo será del 15%, con el límite de 1.500 euros anuales, de las cantidades satisfechas en el período impositivo por alquiler de la que constituya su vivienda habitual.

3\. En caso de tributación conjunta, el requisito que origine el derecho a aplicar esta deducción deberá cumplirlo, al menos, uno de los cónyuges o, en su caso, el padre o la madre en el supuesto de familias monoparentales.

4\. Cuando haya más de un contribuyente con derecho a la aplicación de la deducción, la misma se aplicará sobre la base de las cantidades que cada declarante hubiera satisfecho, con los límites máximos de deducción previstos en los apartados 1 y 2, para cada caso.

Art. 68.1 LIRPF, redacción vigente a 31 de diciembre de 2012 (instantánea `LIRPF_35_2006_PRE2013`):

Texto literal del art. 68.1, número 1.º (la cita del cuerpo consolidado de la Ley 5/2021 y la de la
instantánea de 2012 coinciden): «La base máxima de esta deducción será de 9.040 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos derivados de la misma.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo redondeo por magnitud legal** (ADR 003 §3.c.1 y §3.d.1): la deducción es un único
   producto `decimal of base × coeficiente` convertido a `money` una sola vez. Ningún caso de este
   fichero encadena dos productos ni dos divisiones. Los dos tipos de tope del ticket son distintos
   y no se confunden:
   - **Art. 9.3: el tope es una base** («La base máxima de esta deducción será de 9.040 euros»),
     así que se aplica **antes** del producto: `6 % × min(cantidades; 9.040,00)` (§2 y §3).
   - **Arts. 10.1 y 10.2: el tope es un importe de deducción** («con un límite máximo de 1.200
     euros» / «con el límite de 1.500 euros»), así que se aplica **después**, con `Money.min` sobre
     el producto ya en `money` (ADR 003 §3.b): `min(15 % × base; 1.200)` (§2 y §8). Acotar la base
     del alquiler en 1.200 euros daría 180,00 €, que no es lo que dice el texto.
2. **El importe de una deducción en cuota nunca es negativo** (ADR 003 §4.1, regla de la Oleada 2):
   si la base es un importe negativo, el resultado se acota en `$0.00` (§7.1 y §12.1).
3. **Desigualdades** (ADR 003 §1.1):
   - «no sea superior a 25.000 euros» / «no sea superior a 30.000 euros» → `<=`: **25.000,00 € cumple**
     y 25.000,01 € no; **30.000,00 € cumple** y 30.000,01 € no (§6 y §11).
   - «menor de 35 años» → `completed_age < 35`: **35 años cumplidos no cumplen** y 34 sí (§5 y §10).
   - «mayores de 65 años» → `completed_age >= 65` (ADR 002 y ADR 003 §1.3): **65 años cumplidos
     cumplen** y 64 no (§10.3 y §10.4).
   - «La base máxima de esta deducción será de 9.040 euros anuales» art. 9.3 y «con un límite máximo
     de 1.200 euros» / «con el límite de 1.500 euros» arts. 10.1 y 10.2 → topes `Money.min`; el
     importe exactamente igual al tope pertenece a la deducción (§3, §8 y §9).
4. **Art. 9.3 y art. 68.1 de 2012: la base máxima y el límite máximo son la misma magnitud.** La
   redacción estatal de 2012 fija la base máxima en 9.040 euros y **no** añade un límite en euros
   distinto de ella, así que la deducción es `6 % × min(cantidades; 9.040,00)` y su tope en euros es
   **542,40** (§2). Leerlo como un tope de 9.040 euros sobre el resultado haría que el tope no
   mordiera nunca; es la duda D-4 del Planner y este fichero la fija con §3.4 y §3.5.
5. **Edad a la fecha de devengo** (art. 61.3.ª LIRPF; ADR 001 y ADR 003 §1.3): es la edad cumplida en
   `accrual_date`, con el aniversario recortado al último día del mes cuando el 29 de febrero no
   existe en el año de vencimiento. Quien cumple 35 años el mismo día del devengo ya no es «menor de
   35» ese día.
6. **Las dos condiciones del art. 9.1 son alternativas, no acumulativas** («siempre que concurra
   alguna de las siguientes condiciones»): la vivienda protegida **o** la edad. La cadena de
   excepciones del artículo es la del apartado 2: el límite de renta prevalece sobre cualquiera de
   las dos y no hay importe que lo rescate (§6.7). En el art. 10 la cadena es la del apartado 1: el
   requisito subjetivo **no** basta sin los requisitos `a)` (renta) y `b)` (NIF) (§11), y el apartado
   2 no exime de `a)` ni de `b)` (§9.5 y §9.6).
7. **Sin escala autonómica, sin listas y sin divisor en este ticket.** Los dos artículos son
   «porcentaje × base con tope»: no hay tramos que probar ni columna «Cuota íntegra» que contrastar
   (esa comprobación es de `W2-AN-01`, `src/ccaa/tests/test_andalucia_scale_oracle.catala_en.md`).
   El backlog del ticket declara `edge_classes: ["negative_money", "boundary_dates"]` y
   `zero_divisor_fields: []`: ningún *scope* recibe listas ni divide, así que
   `empty_and_singleton_list` y `zero_divisor` no se prueban ni se declaran (§14).
8. **Los hechos acreditados del llamador no se recalculan aquí**: `protected_housing` (art. 9.1.a),
   la condición de víctima (arts. 6 y 7) y la identificación del arrendador con su NIF (art. 10.1.b)
   llegan como booleanos (ADR 003 §4.2). Lo que sí se prueba es que **cada uno frena la deducción**.
9. **El reparto del art. 10.4 no se modela**: la base y el tope son por declarante y el prorrateo es
   del llamador (duda D-3 del Planner), así que todos los casos tienen un solo declarante.

## 2. Cálculo a mano de los dos topes

**Art. 9** — `0,06 × min(cantidades; 9.040,00)`:

| Cantidades satisfechas | 6 % sin tope | ¿Muerde la base máxima? | Esperado |
| ---: | ---: | :--- | ---: |
| `$5,000.00` | 300,0000 | no | `$300.00` |
| `$9,039.99` | 542,3994 | no (u − 0,01) | `$542.40` |
| `$9,040.00` | 542,4000 | no (u) | `$542.40` |
| `$9,040.01` | 542,4006 | sí, pero el céntimo coincide (u + 0,01) | `$542.40` |
| `$9,040.10` | 542,4060 → 542,41 | sí, y el céntimo cambia | `$542.40` |
| `$10,000.00` | 600,0000 | sí | `$542.40` |

La fila `$9,040.10` es la que discrimina el tope sobre la base: sin tope daría `542,41` y con tope
`542,40`. El tope del apartado 3 es, por tanto, **542,40 €** y no 9.040 €.

**Art. 10** — `0,15 × min(base; tope)`, con tope `$1,200.00` (apartado 1) o `$1,500.00` (apartado 2):

| Base (alquiler) | 15 % sin tope | Tope 1.200 | Tope 1.500 |
| ---: | ---: | ---: | ---: |
| `$4,000.00` | 600,0000 | `$600.00` | `$600.00` |
| `$6,000.00` | 900,0000 | `$900.00` | `$900.00` |
| `$7,999.99` | 1.199,9985 (u − 0,01) | `$1,200.00` | `$1,200.00` |
| `$8,000.00` | 1.200,0000 (u) | `$1,200.00` | `$1,200.00` |
| `$8,000.04` | 1.200,0060 → 1.200,01 (u + 0,04) | `$1,200.00` | `$1,200.00` |
| `$9,000.00` | 1.350,0000 | `$1,200.00` | `$1,350.00` |
| `$10,000.00` | 1.500,0000 (u del segundo tope) | `$1,200.00` | `$1,500.00` |
| `$10,000.04` | 1.500,0060 → 1.500,01 | `$1,200.00` | `$1,500.00` |
| `$12,000.00` | 1.800,0000 | `$1,200.00` | `$1,500.00` |

La fila `$9,000.00` con discapacidad (1.350,00 frente a 1.200,00) es la que prueba que el apartado 2
cambia el tope y no solo el redondeo. La fila `$8,000.04` es la que discrimina que el tope se aplica
al **importe de la deducción** y no a la base del alquiler: acotar la base en 1.200,00 daría 180,00,
y sin tope el producto daría `1.200,01`.

## 3. Art. 9.3 y art. 68.1 de 2012 — frontera de la base máxima de 9.040,00 €

En los cinco casos: vivienda protegida, 40 años cumplidos (el 9.1.b no interviene), bases imponibles
20.000,00 + 5.000,00 = 25.000,00 en tributación individual, que es exactamente el límite del art. 9.2.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Base_Lower_Boundary_542_40:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Base_Lower_Boundary_542_40:
  # u − 0,01 de la base máxima: 9.039,99 × 0,06 = 542,3994 → 542,40.
  definition result.housing_investment_amounts equals $9,039.99
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Base_Exact_542_40:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Base_Exact_542_40:
  # u de la base máxima: 9.040,00 × 0,06 = 542,40 exactos.
  definition result.housing_investment_amounts equals $9,040.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Base_Upper_Boundary_542_40:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Base_Upper_Boundary_542_40:
  # u + 0,01: 9.040,01 × 0,06 = 542,4006 → 542,40. Cae en el tope y el céntimo coincide.
  definition result.housing_investment_amounts equals $9,040.01
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Base_Maximum_Bites_542_40:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Base_Maximum_Bites_542_40:
  # 9.040,10 × 0,06 = 542,406 → 542,41 sin tope; con la base acotada en 9.040,00 → 542,40.
  # Es el caso que discrimina si el tope se aplica sobre la base (art. 9.3) o sobre el resultado.
  definition result.housing_investment_amounts equals $9,040.10
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Well_Above_Maximum_542_40:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Well_Above_Maximum_542_40:
  # 10.000,00 × 0,06 = 600,00 sin tope; acotada la base → 542,40.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40
```

## 4. Art. 9.1 y 9.2 — regla general del 6 % y requisitos subjetivos

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Protected_Housing_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Protected_Housing_300_00:
  # 5.000,00 × 0,06 = 300,00 con vivienda protegida (art. 9.1.a) y sin cumplir la edad.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_No_Subjective_Ground_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_No_Subjective_Ground_0_00:
  # Ni vivienda protegida ni menor de 35 años (40 cumplidos): no concurre ninguna de las
  # condiciones del art. 9.1, luego no hay deducción por muchas cantidades satisfechas que haya.
  definition result.housing_investment_amounts equals $9,040.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Young_Adquirer_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Young_Adquirer_300_00:
  # La letra b) del art. 9.1 basta por sí sola: 34 años cumplidos el 31-12-2026 (nacido el
  # 1992-01-01) con vivienda no protegida → 5.000,00 × 0,06 = 300,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```

## 5. Art. 9.1.b) — frontera de 35 años («menor de 35 años»)

| Nacimiento | Devengo | Edad cumplida | ¿< 35? | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| `\|1991-12-31\|` | `\|2026-12-30\|` | 34 | sí (el día antes del 35.º cumpleaños) | `$300.00` |
| `\|1992-01-01\|` | `\|2026-12-31\|` | 34 | sí (u − 1) | `$300.00` |
| `\|1991-12-31\|` | `\|2026-12-31\|` | 35 | no (u) | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Age_35_Day_Before_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Age_35_Day_Before_300_00:
  # Nacido el 31-12-1991: el 30-12-2026 todavía tiene 34 años cumplidos → art. 9.1.b se cumple.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Age_35_Exact_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Age_35_Exact_0_00:
  # Nacido el 31-12-1991: el 31-12-2026 cumple 35 años y el mismo día del devengo deja de ser
  # «menor de 35» (ADR 003 §1.3) → 0,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```

## 6. Art. 9.2 — frontera de 25.000,00 € (individual) y 30.000,00 € (conjunta)

La suma es de las dos bases imponibles. Los casos 6.1 y 6.2 aíslan el umbral individual en el céntimo;
los 6.3 y 6.4 el de la conjunta; el 6.5 y el 6.6 son el mismo importe de suma con las dos formas de
tributación, que es la única forma de probar que el umbral depende de la forma y no del importe.

| Forma | Base general | Base del ahorro | Suma | ¿Cumple? | Esperado |
| :--- | ---: | ---: | ---: | :--- | ---: |
| Individual | 20.000,00 | 5.000,00 | 25.000,00 | sí (u) | `$300.00` |
| Individual | 20.000,00 | 5.000,01 | 25.000,01 | no (u + 0,01) | `$0.00` |
| Conjunta | 25.000,00 | 5.000,00 | 30.000,00 | sí (u) | `$300.00` |
| Conjunta | 25.000,00 | 5.000,01 | 30.000,01 | no (u + 0,01) | `$0.00` |
| Conjunta | 20.000,00 | 5.000,01 | 25.000,01 | sí (por debajo de 30.000,00) | `$300.00` |
| Individual | 25.000,00 | 5.000,00 | 30.000,00 | no (supera 25.000,00) | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Income_Individual_Exact_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Income_Individual_Exact_300_00:
  # 20.000,00 + 5.000,00 = 25.000,00, exactamente el umbral individual del art. 9.2, que es
  # «no sea superior a» → <= y por tanto cumple.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Income_Individual_Above_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Income_Individual_Above_0_00:
  # 20.000,00 + 5.000,01 = 25.000,01 supera el umbral individual en un céntimo → 0,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Income_Joint_Exact_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Income_Joint_Exact_300_00:
  # 25.000,00 + 5.000,00 = 30.000,00 en tributación conjunta: exactamente el umbral → cumple.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Income_Joint_Above_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Income_Joint_Above_0_00:
  # 25.000,00 + 5.000,01 = 30.000,01 supera el umbral de la conjunta en un céntimo → 0,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Income_Joint_Band_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Income_Joint_Band_300_00:
  # 20.000,00 + 5.000,01 = 25.000,01: supera el umbral individual pero cabe en el de la
  # conjunta (30.000,00) → cumple. Prueba que el umbral se elige por filing_mode.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Income_Joint_Limit_Individual_Filer_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Income_Joint_Limit_Individual_Filer_0_00:
  # El mismo importe del caso 6.3 (30.000,00) en tributación individual supera el umbral de
  # 25.000,00 → 0,00. El umbral es de la forma de tributación, no del importe.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Income_Limit_Prevails_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Income_Limit_Prevails_0_00:
  # Cadena de excepciones del artículo: el requisito del apartado 2 prevalece sobre las dos
  # condiciones del apartado 1. Vivienda protegida y 40 años, pero suma 25.000,01 → 0,00.
  definition result.housing_investment_amounts equals $9,040.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```

## 7. Clases de entrada del art. 9: `negative_money` y `boundary_dates`

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Negative_Amount_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Negative_Amount_0_00:
  # Importe negativo literal en las cantidades satisfechas (dato fuera de dominio): −1.000,00 ×
  # 0,06 = −60,00, y una deducción en cuota nunca es negativa (ADR 003 §4.1) → 0,00.
  definition result.housing_investment_amounts equals -$1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Negative_Bases_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Negative_Bases_300_00:
  # Bases imponibles negativas (arts. 48.a y 50.3 LIRPF): −10.000,00 + −5.000,00 = −15.000,00.
  # El art. 9.2 solo exige que la suma «no sea superior a» el umbral, así que cumple → 300,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Boundary_Leap_Birth_34_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Boundary_Leap_Birth_34_300_00:
  # Nacido el 29-02-1992; devengo 31-12-2026 (año no bisiesto): el aniversario de 2026 es el
  # 28-02 y ya pasó → 34 años → art. 9.1.b se cumple → 300,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Boundary_Leap_Birth_35_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Boundary_Leap_Birth_35_0_00:
  # Nacido el 29-02-1992; devengo 28-02-2027 (año no bisiesto, aniversario recortado al último
  # día del mes, ADR 001): 35 años cumplidos ese mismo día → deja de ser menor de 35 → 0,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2027-02-28|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Boundary_Leap_Birth_34_Day_Before_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Boundary_Leap_Birth_34_Day_Before_300_00:
  # Nacido el 29-02-1992; devengo 27-02-2027: un día antes del aniversario → 34 años → 300,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2027-02-27|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Boundary_Month_End_34_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Boundary_Month_End_34_300_00:
  # Nacido el 31-03-1991; devengo 30-03-2026, la víspera del 35.º cumpleaños → 34 años → 300,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1991-03-31|
  definition result.accrual_date equals |2026-03-30|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Boundary_Month_End_35_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Boundary_Month_End_35_0_00:
  # Nacido el 31-03-1991; devengo 31-03-2026, el mismo día del fin de mes del cumpleaños:
  # 35 años cumplidos → 0,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1991-03-31|
  definition result.accrual_date equals |2026-03-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Investment_Boundary_Leap_Accrual_34_300_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Andalucia_Investment_Boundary_Leap_Accrual_34_300_00:
  # Devengo en 29 de febrero bisiesto (2028) con nacimiento el 01-03-1993: el aniversario de
  # 2028 es el 01-03 y todavía no ha llegado → 34 años → 300,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1993-03-01|
  definition result.accrual_date equals |2028-02-29|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```

## 8. Art. 10.1 — frontera del límite máximo de 1.200,00 €

Casos con requisito subjetivo cumplido por edad (nacido el 01-01-1992, 34 años al 31-12-2026),
renta en el umbral individual (25.000,00), NIF del arrendador identificado y sin discapacidad.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Cap_Lower_Boundary_1200_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Cap_Lower_Boundary_1200_00:
  # u − 0,01: 7.999,99 × 0,15 = 1.199,9985 → 1.200,00.
  definition result.rent_deduction_base equals $7,999.99
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Cap_Exact_1200_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Cap_Exact_1200_00:
  # u del tope: 8.000,00 × 0,15 = 1.200,00 exactos. El importe igual al tope pertenece a la
  # deducción (ADR 003 §1.1, «con un límite máximo» → <=).
  definition result.rent_deduction_base equals $8,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Cap_Upper_Boundary_1200_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Cap_Upper_Boundary_1200_00:
  # u + 0,04: 8.000,04 × 0,15 = 1.200,006 → 1.200,01 sin tope; con el tope del apartado 1,
  # 1.200,00. Acotar la base del alquiler (180,00) sería leer el tope como una base máxima.
  definition result.rent_deduction_base equals $8,000.04
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Cap_Bites_1200_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Cap_Bites_1200_00:
  # 10.000,00 × 0,15 = 1.500,00 sin tope → 1.200,00 con el límite del apartado 1.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Below_Cap_900_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Below_Cap_900_00:
  # 6.000,00 × 0,15 = 900,00 sin llegar al tope: es el valor que fija el 15 % del apartado 1.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00
```

## 9. Art. 10.2 — frontera del límite de 1.500,00 € de las personas con discapacidad

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Disability_Cap_Exact_1500_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Disability_Cap_Exact_1500_00:
  # Persona con discapacidad del art. 3 (33 %): 10.000,00 × 0,15 = 1.500,00 exactos, que es
  # el límite del apartado 2 y supera el del apartado 1 → 1.500,00.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Disability_Cap_Usable_1350_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Disability_Cap_Usable_1350_00:
  # 9.000,00 × 0,15 = 1.350,00: por encima del tope del apartado 1 (1.200,00) y por debajo del
  # del apartado 2. Es el caso que prueba que el apartado 2 sube el tope y no solo el redondeo.
  definition result.rent_deduction_base equals $9,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,350.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Disability_Cap_Upper_Boundary_1500_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Disability_Cap_Upper_Boundary_1500_00:
  # 10.000,04 × 0,15 = 1.500,006 → 1.500,01 sin tope; con el tope del apartado 2 → 1.500,00.
  definition result.rent_deduction_base equals $10,000.04
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Disability_Cap_Bites_1500_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Disability_Cap_Bites_1500_00:
  # 12.000,00 × 0,15 = 1.800,00 sin tope → 1.500,00 con el límite del apartado 2.
  definition result.rent_deduction_base equals $12,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Disability_Income_Prevails_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Disability_Income_Prevails_0_00:
  # El apartado 2 exige «los requisitos de los párrafos a) y b) del apartado anterior»: con
  # suma 25.000,01 no hay deducción aunque haya discapacidad → 0,00.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Disability_NIF_Missing_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Disability_NIF_Missing_0_00:
  # El apartado 2 exige el párrafo b) (NIF del arrendador): sin él no hay deducción → 0,00.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals false
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```

## 10. Art. 10.1 y 10.3 — frontera de 35 y 65 años y vías alternativas de acceso

| Nacimiento | Devengo | Edad cumplida | Vía del art. 10.1 | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| `\|1992-01-01\|` | `\|2026-12-31\|` | 34 | menor de 35 (u − 1) | `$600.00` |
| `\|1991-12-31\|` | `\|2026-12-31\|` | 35 | ni menor de 35 ni mayor de 65 (u) | `$0.00` |
| `\|1961-12-31\|` | `\|2026-12-31\|` | 65 | mayor de 65 (u, ADR 002) | `$600.00` |
| `\|1962-01-01\|` | `\|2026-12-31\|` | 64 | ni menor de 35 ni mayor de 65 (u − 1) | `$0.00` |

Base de alquiler `$4,000.00`: 4.000,00 × 0,15 = 600,00, por debajo de los dos topes, de modo que el
resultado aísla el requisito subjetivo.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Age_34_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Age_34_600_00:
  # 34 años al devengo → menor de 35 → 4.000,00 × 0,15 = 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Age_35_Exact_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Age_35_Exact_0_00:
  # 35 años cumplidos el mismo día del devengo: no es «menor de 35» (ADR 003 §1.3) → 0,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Age_65_Exact_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Age_65_Exact_600_00:
  # Nacido el 31-12-1961: 65 años cumplidos al devengo. «Mayores de 65 años» es
  # completed_age >= 65 (ADR 002 y ADR 003 §1.3) → 4.000,00 × 0,15 = 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Age_64_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Age_64_0_00:
  # Nacido el 01-01-1962: 64 años al devengo, ni menor de 35 ni mayor de 65 → 0,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Victim_Domestic_Violence_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Victim_Domestic_Violence_600_00:
  # 40 años (sin cumplir la edad) con la consideración de víctima de violencia doméstica del
  # art. 6: es una vía alternativa del art. 10.1 → 4.000,00 × 0,15 = 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals true
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Victim_Terrorism_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Victim_Terrorism_600_00:
  # Víctima del terrorismo o persona afectada (art. 7), 40 años → 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals true
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_No_Subjective_Ground_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_No_Subjective_Ground_0_00:
  # 40 años, sin discapacidad y sin ser víctima: no concurre ninguna vía del art. 10.1 → 0,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```

## 11. Art. 10.1.a) y 10.1.b) — frontera de renta y NIF del arrendador

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Income_Individual_Exact_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Income_Individual_Exact_600_00:
  # 20.000,00 + 5.000,00 = 25.000,00: exactamente el umbral individual del art. 10.1.a),
  # «no sea superior a» → cumple → 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Income_Individual_Above_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Income_Individual_Above_0_00:
  # 25.000,01 supera el umbral individual en un céntimo → 0,00 (el requisito subjetivo no
  # rescata el exceso de renta).
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Income_Joint_Exact_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Income_Joint_Exact_600_00:
  # 25.000,00 + 5.000,00 = 30.000,00 en conjunta: exactamente el umbral → cumple → 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Income_Joint_Above_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Income_Joint_Above_0_00:
  # 30.000,01 supera el umbral de la conjunta en un céntimo → 0,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Landlord_NIF_Missing_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Landlord_NIF_Missing_0_00:
  # Art. 10.1.b): sin identificar al arrendador con su NIF no hay deducción, aunque se cumplan
  # el requisito subjetivo y el de renta → 0,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals false
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```

## 12. Clases de entrada del art. 10: `negative_money` y `boundary_dates`

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Negative_Base_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Negative_Base_0_00:
  # Importe negativo literal en la base del alquiler: −2.000,00 × 0,15 = −300,00, y una
  # deducción en cuota nunca es negativa (ADR 003 §4.1) → 0,00.
  definition result.rent_deduction_base equals -$2,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Negative_Bases_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Negative_Bases_600_00:
  # Bases imponibles negativas: −10.000,00 + −5.000,00 = −15.000,00 «no es superior» a
  # 25.000,00, luego el requisito a) se cumple → 4.000,00 × 0,15 = 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Boundary_Leap_Birth_65_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Boundary_Leap_Birth_65_600_00:
  # Nacido el 29-02-1960; devengo 28-02-2025: el aniversario de 2025 (año no bisiesto) es el
  # 28-02 y ya ha llegado → 65 años → «mayor de 65» se cumple → 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2025-02-28|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Boundary_Leap_Birth_64_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Boundary_Leap_Birth_64_0_00:
  # Nacido el 29-02-1960; devengo 27-02-2025, la víspera del aniversario → 64 años → 0,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2025-02-27|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Boundary_Month_End_34_600_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Boundary_Month_End_34_600_00:
  # Nacido el 31-08-1991; devengo 30-08-2026, víspera del 35.º cumpleaños → 34 años → 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1991-08-31|
  definition result.accrual_date equals |2026-08-30|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Boundary_Month_End_35_0_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Boundary_Month_End_35_0_00:
  # Nacido el 31-08-1991; devengo 31-08-2026, el mismo día del fin de mes del cumpleaños:
  # 35 años → ni menor de 35 ni mayor de 65 → 0,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_birth_date equals |1991-08-31|
  definition result.accrual_date equals |2026-08-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```

## 13. Art. 10.2 — lectura del cruce de requisitos (duda abierta del cierre)

El apartado 2 condiciona el límite de 1.500 euros a «los requisitos de los párrafos a) y b) del
apartado anterior» y **no** menciona el requisito subjetivo del apartado 1 (edad o víctima). El caso
de este apartado fija la lectura literal del cruce: la discapacidad es una vía propia y solo se le
exigen la renta y el NIF, de modo que un contribuyente de 40 años con discapacidad del 33 % y
12.000,00 de alquiler tiene 15 % × 12.000,00 = 1.800,00 acotado en 1.500,00. Si el módulo exige
además el requisito subjetivo del apartado 1, este caso devolverá `$0.00`: la discrepancia se escala
en `docs/ticket_reports/W2-AN-03__oracle.json` y no se ajusta aquí.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Rent_Disability_Without_Age_Ground_1500_00:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction
scope Test_Oracle_Andalucia_Rent_Disability_Without_Age_Ground_1500_00:
  # 40 años (sin cumplir la edad) con discapacidad del 33 %: el apartado 2 solo exige a) y b)
  # → 12.000,00 × 0,15 = 1.800,00 acotado en el límite de 1.500,00.
  definition result.rent_deduction_base equals $12,000.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,500.00
```

## 14. Cobertura declarada y cobertura no aplicable

- **Umbrales del backlog probados**: `$25,000.00` (§6.1, §6.2, §11.1, §11.2), `$30,000.00` (§6.3,
  §6.4, §6.5, §6.6, §11.3, §11.4), `$9,040.00` (§3), `$1,200.00` (§8), `$1,500.00` (§9), **35 años**
  (§5, §10.1, §10.2, §12.5 y §12.6) y **65 años** (§10.3, §10.4, §12.3 y §12.4).
- **`negative_money`**: importe negativo literal en las dos bases del cálculo (§7.1 y §12.1) y bases
  imponibles negativas (§7.2 y §12.2).
- **`boundary_dates`**: nacimiento en 29 de febrero de año bisiesto con aniversario recortado al 28
  (§7.3, §7.4, §7.5, §12.3 y §12.4), fin de mes de 31 días (§7.6, §7.7, §12.5 y §12.6) y devengo en
  29 de febrero bisiesto (§7.8).
- **`empty_and_singleton_list`**: no se prueba. Ninguno de los dos *scopes* recibe una lista (seis
  importes, dos fechas, tres o cuatro booleanos, un `FilingMode` y un `DisabilityLevel`), así que la
  clase no está en las `edge_classes` del ticket y no hay recorrido que acotar.
- **`zero_divisor`**: no se prueba. `zero_divisor_fields` está vacío en el backlog y los dos *scopes*
  solo multiplican por un coeficiente fijo (0,06 y 0,15): no hay cociente con denominador variable.
- **Escala autonómica y columna «Cuota íntegra»**: no aplica a este ticket. Ninguno de los dos
  artículos contiene tramos; la comprobación límite a límite de la escala andaluza es de `W2-AN-01`
  (`src/ccaa/tests/test_andalucia_scale_oracle.catala_en.md`). La deducción de este ticket se resta
  en la cuota íntegra autonómica (art. 10, primer párrafo), magnitud que publica `Andalucia_scale` y
  que no se recalcula aquí.
