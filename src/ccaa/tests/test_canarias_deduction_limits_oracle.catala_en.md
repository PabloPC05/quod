> Using Canarias_deduction_limits
> Using Fiscal_types

# Tests (Oracle) — W2-CA-03 Normas comunes de las deducciones: concepto de renta, minoración por ayudas públicas y límite conjunto

Casos del **Oracle ciego**. Cada valor esperado de este fichero está calculado a mano desde el texto
legal fijado de la Comunidad Autónoma de Canarias, con la aritmética escrita al lado del caso, y
**no** procede de ninguna ejecución del módulo ni de sus tests (`AGENTS.md` §5.2). No se ha leído el
módulo del Coder ni su fichero de tests: si un caso falla, el hallazgo es que la implementación (o la
`catala-metadata` congelada) no reproduce el BOE, y se escala con el cierre JSON del ticket sin
ajustar el caso.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/canarias.json`, con huella
`b80d81a572636954fa3407609cf34ee956adb00ef3984fdeb3c39fc9d00a4b54`: tres `scope` independientes de
un solo resultado cada uno.

| `scope` | Entradas | Salida | Artículo | Operador (ADR 003 §1.1) |
| :--- | :--- | :--- | :--- | :--- |
| `CanariasDeductionIncomeLimit` | `general_tax_base`, `savings_tax_base`, `filing_mode` | `income_limit_met` (`boolean`) | 17 con 10.2 y 15.1.a), y 2.3 | «por importe superior a» (causa de exclusión) → se cumple con `<=` |
| `CanariasAidReducedDeductionBase` | `gross_deductible_expenses`, `exempt_public_aid_covering_expenses` | `deductible_base` (`money`) | 18.3 | resta, acotada en `$0` |
| `CanariasDeductionsTotalLimit` | `regional_deductions`, `regional_gross_tax` | `applied_regional_deductions_total` (`money`) | 18.1 | tope `min` y suelo `$0` |

Las tres `internal` de la spec congelada (`contributor_tax_base`, `income_threshold`,
`regional_deductions_sum`, `deductions_limit`) no son definibles ni consultables desde un test de
Catala 1.3.2: se prueban **solo** a través de la salida, que es lo correcto para un oráculo.

## 1. Texto fijado (cita literal)

### Artículo 2 (líneas 116-126)

###### Artículo 2. Deducciones en el tramo autonómico del Impuesto sobre la Renta de las Personas Físicas.

1\. Los contribuyentes del Impuesto sobre la Renta de las Personas Físicas que residan habitualmente en la Comunidad Autónoma de Canarias podrán practicar las deducciones autonómicas que se regulan en este Texto Refundido, en los términos establecidos en los artículos siguientes. A estos efectos, se estará al concepto de residencia habitual recogido en la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas.

2\. La determinación de las circunstancias personales y familiares que deban tenerse en cuenta para la aplicación de estas deducciones se realizará atendiendo a la situación existente en la fecha del devengo, salvo que expresamente se disponga otra cosa.

3\. Cuando las personas a que se refiere el apartado 1, integradas en una unidad familiar, opten por tributar conjuntamente en los términos de la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas, las deducciones autonómicas previstas en este texto refundido que se imputarán a la unidad familiar serán aquellas que le hubieran correspondido a cada contribuyente si hubieran optado por la tributación individual, si bien los límites que en las mismas se contemplan se referirán a la cuota íntegra autonómica correspondiente a la tributación conjunta.

4\. En el caso de que los contribuyentes que formen parte de una unidad familiar opten por la tributación conjunta y alguno de ellos resida en otra comunidad autónoma distinta de la Comunidad Autónoma de Canarias, será de aplicación lo dispuesto en este Texto Refundido siempre que el miembro de la misma residente habitualmente en la Comunidad Autónoma de Canarias tenga la mayor base liquidable, de conformidad con las normas de individualización del impuesto.

### Artículo 17 (líneas 769-773)

###### Artículo 17. Referencia normativa.

A los efectos de la aplicación de las deducciones autonómicas de la Comunidad Autónoma de Canarias en el impuesto sobre la renta de las personas físicas, las referencias contenidas a la expresión “renta” en las normas reguladoras de las mismas deberán entenderse hechas a la base imponible general y del ahorro definida en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o en el texto legal que lo sustituya.

### Artículo 18 (líneas 775-791)

###### Artículo 18. Límites.

1\. La suma de las deducciones previstas en este capítulo aplicadas sobre la cuota íntegra autonómica en ningún caso podrá superar el importe de la misma.

2\. Sobre un mismo bien, por parte de un mismo contribuyente, no se podrá aplicar más de una de las deducciones previstas en el presente capítulo.

3\. Las bases de las deducciones a la cuota íntegra autonómica reguladas en el presente texto refundido, se minorarán en el importe de las ayudas concedidas por las Administraciones Públicas en el periodo impositivo de que se trate, que cubran la totalidad o parte de los gastos que dan derecho a la deducción.

Lo establecido en este apartado será aplicable cuando la ayuda tenga la consideración de renta exenta a los efectos del Impuesto sobre la Renta de las Personas Físicas.

### Los dos umbrales de renta que el capítulo repite (arts. 10.2 y 15.1.a))

Art. 10.2 (línea 371):

2\. Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en que se origina el derecho a la deducción por importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

Art. 15.1.a) y su párrafo de incremento (líneas 583-585):

a) Que no hayan obtenido rentas superiores a 46.455 euros en el periodo impositivo.

Este importe se incrementará en 15.315 euros en el supuesto de opción por la tributación conjunta.

### Artículo 18 bis, escala autonómica (líneas 793-805), para la «cuota íntegra autonómica» del art. 18.1

La escala autonómica aplicable a la base liquidable general, a la que se refiere el artículo 74.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en redacción dada por la Ley 39/2010, de 22 de diciembre, de Presupuestos Generales del Estado para el año 2011, será la siguiente:

| Tramos | Base liquidable – Desde euros | Cuota íntegra – En euros | Resto base liquidable – Hasta euros | Tipo aplicable – % |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 13.748,00 | 9,00 |
| 2 | 13.748,00 | 1.237,32 | 5.674,00 | 11,50 |
| 3 | 19.422,00 | 1.889,83 | 16.502,00 | 14,00 |
| 4 | 35.924,00 | 4.200,11 | 21.642,00 | 18,50 |
| 5 | 57.566,00 | 8.203,88 | 35.702,00 | 23,50 |
| 6 | 93.268,00 | 16.593,85 | 30.477,00 | 25,00 |
| 7 | 123.745,00 | 24.213,1 | en adelante | 26,00 |

## 2. Convenciones con las que se fijan los valores esperados

1. **«Renta» es base imponible general más base imponible del ahorro.** Art. 17: «las referencias
   contenidas a la expresión “renta” en las normas reguladoras de las mismas deberán entenderse
   hechas a la base imponible general y del ahorro». El `scope` recibe las dos bases por separado
   (`general_tax_base`, `savings_tax_base`) y el umbral se compara con la **suma**: cada frontera de
   §4 se prueba dos veces, con la base entera en `general_tax_base` y repartida entre las dos, para
   que un módulo que comparase una sola de las dos bases —o la mayor de ellas— falle.
2. **«Por importe superior a 46.455 euros» es la causa de exclusión.** Art. 10.2 y art. 15.1.a). El
   derecho se tiene cuando la renta **no** es superior al umbral, de modo que el límite se cumple con
   `<=` (ADR 003 §1.1, fila «no supere / no exceda»). Consecuencia que fija los casos de §4.4, §4.7 y
   §4.13: **46.455,00 cumple en individual** y 46.455,01 no; **61.770,00 cumple en conjunta** y
   61.770,01 no; en los dos, el céntimo exacto por debajo cumple.
3. **Los dos umbrales son excluyentes por modo de declaración y el de conjunta no se extiende a la
   individual.** El art. 10.2 dice «y, en el supuesto de tributación conjunta» y el art. 15.1.a) dice
   «Este importe **se incrementará** en 15.315 euros en el supuesto de opción por la tributación
   conjunta»: el incremento existe solo en conjunta. Los casos §4.15 y §4.17-§4.20 lo fijan con la
   misma renta de 61.770,00 leída en los dos modos.
4. **46.455,00 + 15.315,00 = 61.770,00 exacto.** Es la comprobación de que el umbral de la conjunta
   que declara el art. 10.2 y el incremento del art. 15.1.a) son la misma magnitud; los dos importes
   aparecen literalmente en los casos §4.15 a §4.19.
5. **Las bases pueden ser negativas y la comparación se hace con el signo.** Arts. 48.a) y 50.3
   LIRPF y ADR 003 §4.1: una base negativa no se recorta a `$0` en estas entradas, y una renta
   negativa cumple cualquier umbral positivo. Los casos §4.20 y §4.21 usan además sumandos de signo
   contrario: `$50,000.00 + (-$3,545.01) = $46,454.99` cumple y `$50,000.00 + (-$3,544.99) =
   $46,455.01` no, de modo que un módulo que comparase cada base por separado o tomase el valor
   absoluto falla en uno de los dos.
6. **Art. 18.3: la base de la deducción es una resta de dos importes legales, acotada en `$0`.**
   `deductible_base = max($0, gross_deductible_expenses − exempt_public_aid_covering_expenses)`. La
   resta se hace en `money` (ADR 003 §3.b: importes que se pagan o se comparan con otro importe) y no
   hay producto ni prorrateo, así que no hay ninguna decisión de redondeo que fijar. El suelo en `$0`
   no es una interpretación libre: ADR 003 §4.1 lo manda para toda deducción cuyo resultado pudiera
   ser negativo y nombra expresamente «el gasto o **la base de la deducción** negativa», y lo repite
   la nota del Planner en el backlog («el scope lo resta en `$0` si la ayuda supera el gasto»).
7. **Art. 18.1: la suma se topa con la cuota íntegra autonómica y se acota en `$0`.**
   `applied_regional_deductions_total = max($0, min(sum(regional_deductions), regional_gross_tax))`.
   El precepto limita la suma, no reparte el exceso entre deducciones, así que el exceso se pierde y
   no se reordena nada (nota del Planner en el backlog). El suelo en `$0` cubre dos entradas fuera de
   dominio: una cuota íntegra negativa (§6.12) y un sumando negativo (§6.11), que ADR 003 §4.1 acota
   **por separado en cada sumando** además de en el total.
8. **El límite del art. 18.1 está en el tramo inferior de la escala.** La cuota íntegra que el
   `scope` recibe no la calcula él, pero los casos §6.13 a §6.19 la toman exactamente de la columna
   «Cuota íntegra» del art. 18 bis en los límites de tramo, comprobada a mano en §3, para que el tope
   del art. 18.1 se pruebe contra la magnitud legal y no contra un número inventado.

## 3. Comprobación a mano de la columna «Cuota íntegra» del art. 18 bis

Cada fila cierra con el tramo anterior y la amplitud del siguiente, y **el límite pertenece al tramo
inferior** (ADR 003 §1.2): la cuota acumulada de una fila es la de la fila anterior más el tipo de
esa fila por su «Resto base liquidable».

| Frontera | Cuota acumulada a mano | Cuota del BOE | Cierra |
| --- | --- | --- | --- |
| 13.748,00 | 13.748,00 × 9,00 % = 1.237,32 | 1.237,32 | sí |
| 19.422,00 | 1.237,32 + 5.674,00 × 11,50 % = 1.237,32 + 652,51 = 1.889,83 | 1.889,83 | sí |
| 35.924,00 | 1.889,83 + 16.502,00 × 14,00 % = 1.889,83 + 2.310,28 = 4.200,11 | 4.200,11 | sí |
| 57.566,00 | 4.200,11 + 21.642,00 × 18,50 % = 4.200,11 + 4.003,77 = 8.203,88 | 8.203,88 | sí |
| 93.268,00 | 8.203,88 + 35.702,00 × 23,50 % = 8.203,88 + 8.389,97 = 16.593,85 | 16.593,85 | sí |
| 123.745,00 | 16.593,85 + 30.477,00 × 25,00 % = 16.593,85 + 7.619,25 = 24.213,10 | 24.213,1 | sí |

Las seis fronteras cierran **al céntimo, sin residuo** (los seis productos dan exactamente dos
decimales), de modo que ningún caso de este fichero depende de una regla de redondeo. Y la amplitud
de cada tramo es la diferencia entre las dos bases de la tabla (13.748,00 → 19.422,00 = 5.674,00;
…; 93.268,00 → 123.745,00 = 30.477,00), lo que prueba que 13.748,00 se grava **solo** al 9 % del
tramo 1: si el límite perteneciera al tramo 2, la columna «Cuota íntegra» no cerraría en ninguna fila
(ADR 003 §1.2, regla 2). El cálculo de la escala es del ticket `W2-CA-01` (`Canarias_scale`); aquí
solo se usan sus valores como entrada de `regional_gross_tax`.

## 4. `CanariasDeductionIncomeLimit` — art. 17 con los arts. 10.2, 15.1.a) y 2.3

### 4.1 Punto 0 de la renta

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Zero_Individual:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Zero_Individual:
  # Punto 0 de la magnitud de renta: 0,00 + 0,00 = 0,00, que no es superior a 46.455,00.
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Zero_One_Cent_Individual:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Zero_One_Cent_Individual:
  # Punto 0,01, el siguiente céntimo del punto 0: 0,00 + 0,01 = 0,01 <= 46.455,00.
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

### 4.2 Frontera de 46.455,00 en individual, con la base entera en la general

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Individual_Below_Whole_In_General:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Individual_Below_Whole_In_General:
  # u - 0,01 del umbral de 46.455,00: 46.454,99 + 0,00 = 46.454,99, que no es superior.
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Individual_At_Whole_In_General:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Individual_At_Whole_In_General:
  # u del umbral: 46.455,00 + 0,00 = 46.455,00. «por importe superior a 46.455» es la
  # causa de exclusión, así que el valor exacto SÍ cumple (ADR 003 §1.1).
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Individual_Above_Whole_In_General:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Individual_Above_Whole_In_General:
  # u + 0,01 del umbral: 46.455,01 + 0,00 = 46.455,01 sí es superior a 46.455,00.
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

### 4.3 La misma frontera de 46.455,00 repartida entre las dos bases

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Individual_Below_Split:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Individual_Below_Split:
  # u - 0,01 con la suma partida: 30.000,00 + 16.454,99 = 46.454,99 <= 46.455,00.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,454.99
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Individual_At_Split:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Individual_At_Split:
  # u con la suma partida: 30.000,00 + 16.455,00 = 46.455,00 exacto, cumple.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Individual_Above_Split:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Individual_Above_Split:
  # u + 0,01 con la suma partida: 30.000,00 + 16.455,01 = 46.455,01 > 46.455,00.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.01
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

### 4.4 Frontera de 61.770,00 en conjunta, con la base entera en la general

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Joint_Below_Whole_In_General:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Joint_Below_Whole_In_General:
  # u - 0,01 del umbral de la conjunta: 61.769,99 + 0,00 = 61.769,99 <= 61.770,00.
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Joint_At_Whole_In_General:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Joint_At_Whole_In_General:
  # u del umbral de la conjunta: 61.770,00 + 0,00 = 61.770,00, que no es superior.
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Joint_Above_Whole_In_General:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Joint_Above_Whole_In_General:
  # u + 0,01 del umbral de la conjunta: 61.770,01 + 0,00 = 61.770,01 > 61.770,00.
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = false
```

### 4.5 La misma frontera de 61.770,00 repartida entre las dos bases

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Joint_Below_Split:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Joint_Below_Split:
  # u - 0,01 con la suma partida: 40.000,00 + 21.769,99 = 61.769,99 <= 61.770,00.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,769.99
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Joint_At_Split:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Joint_At_Split:
  # u con la suma partida: 40.000,00 + 21.770,00 = 61.770,00 exacto, cumple.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.00
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Joint_Above_Split:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Joint_Above_Split:
  # u + 0,01 con la suma partida: 40.000,00 + 21.770,01 = 61.770,01 > 61.770,00.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.01
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = false
```

### 4.6 El incremento de 15.315,00 del art. 15.1.a) es solo de la conjunta

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Increment_Only_Joint:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Increment_Only_Joint:
  # 46.455,00 + 15.315,00 = 61.770,00 exacto leído en INDIVIDUAL: el umbral de la
  # conjunta no se extiende a la individual, así que 61.770,00 > 46.455,00 y no cumple.
  # Este caso usa literalmente el incremento de 15.315 euros del art. 15.1.a).
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,315.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Increment_At_Joint:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Increment_At_Joint:
  # La misma renta de 61.770,00 exacta, ahora en CONJUNTA: cumple.
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,315.00
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Increment_Below_By_One_Cent_Joint:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Increment_Below_By_One_Cent_Joint:
  # u - 0,01 medido sobre el incremento: 46.455,00 + 15.314,99 = 61.769,99 <= 61.770,00.
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,314.99
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Increment_Below_By_One_Cent_Individual:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Increment_Below_By_One_Cent_Individual:
  # El mismo 61.769,99 en INDIVIDUAL: supera 46.455,00, así que no hay derecho.
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,314.99
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Increment_Above_By_One_Cent_Joint:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Increment_Above_By_One_Cent_Joint:
  # u + 0,01 medido sobre el incremento: 46.455,00 + 15.315,01 = 61.770,01 > 61.770,00.
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,315.01
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = false
```

### 4.7 Clase `negative_money` — bases negativas y sumandos de signo contrario

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Negative_Bases:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Negative_Bases:
  # Arts. 48.a) y 50.3 LIRPF: las dos bases pueden ser negativas y el signo no se recorta
  # (ADR 003 §4.1). -10.000,00 + (-5.000,00) = -15.000,00 <= 46.455,00.
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Mixed_Sign_Below:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Mixed_Sign_Below:
  # 50.000,00 + (-3.545,01) = 46.454,99 <= 46.455,00: cumple por un céntimo.
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals -$3,545.01
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Income_Mixed_Sign_Above:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit
scope Test_Oracle_Canarias_Income_Mixed_Sign_Above:
  # 50.000,00 + (-3.544,99) = 46.455,01 > 46.455,00: no cumple por un céntimo. Comparar
  # cada base por separado (50.000,00 ya supera el umbral) o el valor absoluto de la
  # suma falla en uno de los dos casos de signo contrario.
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals -$3,544.99
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

## 5. `CanariasAidReducedDeductionBase` — art. 18.3

### 5.1 Resta y frontera del céntimo

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_No_Aid:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_No_Aid:
  # Sin ayudas públicas la base no se minora: 1.000,00 - 0,00 = 1.000,00.
  definition result.gross_deductible_expenses equals $1,000.00
  definition result.exempt_public_aid_covering_expenses equals $0.00
  assertion result.deductible_base = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_Below_By_One_Cent:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_Below_By_One_Cent:
  # La ayuda cubre casi todo el gasto: 1.000,00 - 999,99 = 0,01, el céntimo que queda.
  definition result.gross_deductible_expenses equals $1,000.00
  definition result.exempt_public_aid_covering_expenses equals $999.99
  assertion result.deductible_base = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_At_Expense:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_At_Expense:
  # «cubran la totalidad … de los gastos»: 1.000,00 - 1.000,00 = 0,00.
  definition result.gross_deductible_expenses equals $1,000.00
  definition result.exempt_public_aid_covering_expenses equals $1,000.00
  assertion result.deductible_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_Above_By_One_Cent:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_Above_By_One_Cent:
  # La ayuda cubre MÁS que el gasto: 1.000,00 - 1.000,01 = -0,01, que la base de una
  # deducción no puede ser (ADR 003 §4.1) y se acota en $0.
  definition result.gross_deductible_expenses equals $1,000.00
  definition result.exempt_public_aid_covering_expenses equals $1,000.01
  assertion result.deductible_base = $0.00
```

### 5.2 Punto 0 del gasto y del gasto mínimo

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_Zero_Both:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_Zero_Both:
  # Punto 0 de las dos entradas: 0,00 - 0,00 = 0,00.
  definition result.gross_deductible_expenses equals $0.00
  definition result.exempt_public_aid_covering_expenses equals $0.00
  assertion result.deductible_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_Expense_One_Cent:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_Expense_One_Cent:
  # Punto 0,01 del gasto sin ayuda: 0,01 - 0,00 = 0,01.
  definition result.gross_deductible_expenses equals $0.01
  definition result.exempt_public_aid_covering_expenses equals $0.00
  assertion result.deductible_base = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_Zero_Expense_With_Aid:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_Zero_Expense_With_Aid:
  # Ayuda sobre un gasto nulo: 0,00 - 500,00 = -500,00, acotado en $0.
  definition result.gross_deductible_expenses equals $0.00
  definition result.exempt_public_aid_covering_expenses equals $500.00
  assertion result.deductible_base = $0.00
```

### 5.3 Clase `negative_money` y cobertura parcial

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_Negative_Expense:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_Negative_Expense:
  # Gasto negativo fuera de dominio: -1.000,00 - 0,00 = -1.000,00. ADR 003 §4.1 nombra
  # expresamente «el gasto o la base de la deducción negativa»: la base se acota en $0.
  definition result.gross_deductible_expenses equals -$1,000.00
  definition result.exempt_public_aid_covering_expenses equals $0.00
  assertion result.deductible_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Aid_Partial_Cover:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase
scope Test_Oracle_Canarias_Aid_Partial_Cover:
  # «cubran … parte de los gastos»: 3.000,00 - 1.200,50 = 1.799,50.
  definition result.gross_deductible_expenses equals $3,000.00
  definition result.exempt_public_aid_covering_expenses equals $1,200.50
  assertion result.deductible_base = $1,799.50
```

## 6. `CanariasDeductionsTotalLimit` — art. 18.1

### 6.1 Lista vacía y lista de un solo elemento

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Empty_List:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Empty_List:
  # Lista vacía: la suma es 0,00 y el tope de la cuota no cambia nada: 0,00.
  # (clase empty_and_singleton_list, extremo vacío)
  definition result.regional_deductions equals []
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Empty_List_Gross_Zero:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Empty_List_Gross_Zero:
  # Lista vacía con cuota íntegra 0,00: punto 0 de las dos entradas, resultado 0,00.
  definition result.regional_deductions equals []
  definition result.regional_gross_tax equals $0.00
  assertion result.applied_regional_deductions_total = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Singleton_Below_Cap:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Singleton_Below_Cap:
  # Lista de un solo elemento por debajo de la cuota: 300,00 <= 1.000,00, luego 300,00.
  # (clase empty_and_singleton_list, extremo de un elemento)
  definition result.regional_deductions equals [$300.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Singleton_At_Cap:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Singleton_At_Cap:
  # Un solo elemento exactamente igual a la cuota íntegra: 1.000,00 = 1.000,00,
  # «en ningún caso podrá superar» se cumple con la igualdad (ADR 003 §1.1).
  definition result.regional_deductions equals [$1,000.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Singleton_Above_Cap:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Singleton_Above_Cap:
  # Un solo elemento por encima de la cuota: la suma 3.000,00 supera 1.000,00 y se
  # aplica la cuota íntegra: 1.000,00. El exceso no se arrastra.
  definition result.regional_deductions equals [$3,000.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $1,000.00
```

### 6.2 Frontera del tope con dos sumandos

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Sum_Below_By_One_Cent:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Sum_Below_By_One_Cent:
  # u - 0,01 del tope: 599,99 + 400,00 = 999,99 <= 1.000,00, luego 999,99.
  definition result.regional_deductions equals [$599.99; $400.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Sum_At_Cap:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Sum_At_Cap:
  # u del tope: 600,00 + 400,00 = 1.000,00 exacto, se aplica la suma entera.
  definition result.regional_deductions equals [$600.00; $400.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Sum_Above_By_One_Cent:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Sum_Above_By_One_Cent:
  # u + 0,01 del tope: 600,01 + 400,00 = 1.000,01 > 1.000,00, se aplica 1.000,00.
  definition result.regional_deductions equals [$600.01; $400.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $1,000.00
```

### 6.3 Punto 0 y punto 0,01 de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Gross_Zero:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Gross_Zero:
  # El techo del art. 18.1 en su punto 0: «en ningún caso podrá superar el importe de la
  # misma», con la cuota a 0,00 no se aplica ninguna deducción: 0,00.
  definition result.regional_deductions equals [$500.00]
  definition result.regional_gross_tax equals $0.00
  assertion result.applied_regional_deductions_total = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Gross_One_Cent:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Gross_One_Cent:
  # El techo en su punto 0,01: suma 500,00 > 0,01, luego se aplica 0,01.
  definition result.regional_deductions equals [$500.00]
  definition result.regional_gross_tax equals $0.01
  assertion result.applied_regional_deductions_total = $0.01
```

### 6.4 Clase `negative_money` — sumando negativo y cuota íntegra negativa

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Negative_Addend:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Negative_Addend:
  # Un sumando negativo es una deducción fuera de dominio y se acota en $0 por separado
  # (ADR 003 §4.1, suelo «en cada sumando»): max(0, -500,00) + 100,00 = 100,00, que
  # además no supera la cuota de 1.000,00. Sumar sin acotar daría -400,00 y el suelo del
  # total lo dejaría en 0,00.
  definition result.regional_deductions equals [-$500.00; $100.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Negative_Gross_Tax:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Negative_Gross_Tax:
  # Una cuota íntegra autonómica negativa es una entrada fuera de dominio; el mínimo
  # entre 500,00 y -100,00 es -100,00 y el resultado de una minoración no puede ser
  # negativo (ADR 003 §4.1): 0,00.
  definition result.regional_deductions equals [$500.00]
  definition result.regional_gross_tax equals -$100.00
  assertion result.applied_regional_deductions_total = $0.00
```

### 6.5 El tope del art. 18.1 contra la cuota íntegra de la escala del art. 18 bis

Cada `regional_gross_tax` de esta sección es el valor de la columna «Cuota íntegra» del cuadro del
BOE en la base del límite de tramo, comprobado a mano en §3.

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Bracket_13748_Below:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Bracket_13748_Below:
  # Base 13.748,00 → cuota íntegra 13.748,00 × 9,00 % = 1.237,32. u - 0,01 del tope:
  # una sola deducción de 1.237,31 <= 1.237,32, luego 1.237,31.
  definition result.regional_deductions equals [$1,237.31]
  definition result.regional_gross_tax equals $1,237.32
  assertion result.applied_regional_deductions_total = $1,237.31
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Bracket_13748_At:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Bracket_13748_At:
  # Base 13.748,00 → cuota 1.237,32; u del tope: 1.237,32 = 1.237,32, se aplica entera.
  definition result.regional_deductions equals [$1,237.32]
  definition result.regional_gross_tax equals $1,237.32
  assertion result.applied_regional_deductions_total = $1,237.32
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Bracket_13748_Above:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Bracket_13748_Above:
  # Base 13.748,00 → cuota 1.237,32; u + 0,01: 1.000,00 + 237,33 = 1.237,33 > 1.237,32,
  # luego se aplica 1.237,32.
  definition result.regional_deductions equals [$1,000.00; $237.33]
  definition result.regional_gross_tax equals $1,237.32
  assertion result.applied_regional_deductions_total = $1,237.32
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Bracket_19422_At:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Bracket_19422_At:
  # Base 19.422,00 → cuota 1.237,32 + 5.674,00 × 11,50 % = 1.889,83. Suma exacta:
  # 900,00 + 989,83 = 1.889,83, luego 1.889,83.
  definition result.regional_deductions equals [$900.00; $989.83]
  definition result.regional_gross_tax equals $1,889.83
  assertion result.applied_regional_deductions_total = $1,889.83
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Bracket_19422_Above:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Bracket_19422_Above:
  # Base 19.422,00 → cuota 1.889,83; suma 1.400,00 + 489,84 = 1.889,84 > 1.889,83, luego
  # se aplica 1.889,83.
  definition result.regional_deductions equals [$1,400.00; $489.84]
  definition result.regional_gross_tax equals $1,889.83
  assertion result.applied_regional_deductions_total = $1,889.83
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Bracket_35924_Above:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Bracket_35924_Above:
  # Base 35.924,00 → cuota 1.889,83 + 16.502,00 × 14,00 % = 4.200,11; una deducción de
  # 4.200,12 lo supera por un céntimo y se aplica 4.200,11.
  definition result.regional_deductions equals [$4,200.12]
  definition result.regional_gross_tax equals $4,200.11
  assertion result.applied_regional_deductions_total = $4,200.11
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Bracket_123745_Above:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Bracket_123745_Above:
  # Base 123.745,00 → cuota 16.593,85 + 30.477,00 × 25,00 % = 24.213,10. Suma
  # 20.000,00 + 4.213,11 = 24.213,11 > 24.213,10, luego se aplica 24.213,10.
  definition result.regional_deductions equals [$20,000.00; $4,213.11]
  definition result.regional_gross_tax equals $24,213.10
  assertion result.applied_regional_deductions_total = $24,213.10
```

### 6.6 Composición 18.3 → 18.1 y lista larga

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Composed_ADR006_Control:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Composed_ADR006_Control:
  # Caso de control del ADR 006 §3 (Canarias): las dos deducciones del art. 16 quater.4 y
  # del art. 16 quinquies.1 sobre las mismas cuotas de 3.000,00 dan 20 % × 3.000,00 =
  # 600,00 cada una, con su propio tope de 500,00, así que la suma que llega aquí es
  # 500,00 + 500,00 = 1.000,00 y no supera la cuota íntegra de 5.000,00: 1.000,00. Con un
  # tope compartido la suma sería 500,00 y este caso lo delataría.
  definition result.regional_deductions equals [$500.00; $500.00]
  definition result.regional_gross_tax equals $5,000.00
  assertion result.applied_regional_deductions_total = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Composed_Cuota_Binds:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Composed_Cuota_Binds:
  # La misma suma de 1.000,00 con una cuota íntegra autonómica de 800,00: es la cuota la
  # que limita (art. 18.1), luego 800,00 y se pierden 200,00 de deducción.
  definition result.regional_deductions equals [$500.00; $500.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_regional_deductions_total = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Total_Many_Addends:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
scope Test_Oracle_Canarias_Total_Many_Addends:
  # Cinco sumandos: 100,00 + 200,00 + 300,00 + 400,00 + 500,01 = 1.500,01 > 1.500,00,
  # luego se aplica la cuota íntegra: 1.500,00.
  definition result.regional_deductions equals [$100.00; $200.00; $300.00; $400.00; $500.01]
  definition result.regional_gross_tax equals $1,500.00
  assertion result.applied_regional_deductions_total = $1,500.00
```

## 7. Clases de entrada que no aplican, y por qué

- **`zero_divisor`: no aplica.** Las cuatro entradas de la spec congelada son tres `money` y una
  lista de `money`; no hay ningún divisor, base de reparto, cociente ni número de miembros que
  proteger con `Integer.max of (n, 1)`, y el backlog declara `zero_divisor_fields: []`. Un `$0` sí
  aparece, pero como el **punto 0 de cada umbral** (§4.1, §5.2, §6.3), que es lo que prueba el
  suelo y el techo del art. 18.1, no como denominador.
- **`boundary_dates`: no aplica.** La spec congelada no tiene ninguna entrada ni salida de tipo
  `date` o `duration`: la fecha de devengo del art. 2.2 no entra al modelo, porque la condición
  personal y familiar la resuelve el llamador y este módulo solo compara rentas, resta ayudas y topa
  sumas. Sin fechas no hay 29 de febrero ni fin de mes que probar, y el ticket no declara la clase.
- **`empty_and_singleton_list`: aplica**, y se cubre en §6.1 con la lista vacía (dos veces, con y sin
  cuota) y la lista de un solo elemento (tres veces: por debajo del tope, en el tope y por encima).
- **`negative_money`: aplica**, y se cubre en §4.7 (dos bases negativa y suma de signo contrario),
  §5.3 (gasto negativo) y §6.4 (sumando negativo y cuota íntegra negativa).

## 8. Cadena de excepciones

La `catala-metadata` congelada de este ticket **no declara ningún `label` ni `exception`**, y el
texto fijado no impone aquí ninguna prelación que modelar como cadena: los tres artículos exponen
condiciones **acumulativas** y no alternativas.

1. Art. 18.3 y art. 18.1 se componen en serie, no compiten: el 18.3 minora la **base** de cada
   deducción («las bases … se minorarán») y el 18.1 topa la **suma** de las deducciones ya
   calculadas. Ninguno cede ante el otro, y §6.6 lo prueba con la composición completa (dos
   deducciones de 500,00 tras el art. 18.3, sumadas y topadas por la cuota del art. 18.1).
2. Art. 2.3 no crea una excepción al art. 18.1: dice que en tributación conjunta las deducciones son
   las de cada contribuyente y que «los límites … se referirán a la cuota íntegra autonómica
   correspondiente a la tributación conjunta», es decir, la **misma** regla del art. 18.1 con la
   cuota de la conjunta como techo. El `scope` recibe esa cuota en `regional_gross_tax` y no hay nada
   que repartir entre contribuyentes: §4.6 y §6.6 fijan las dos mitades.
3. Art. 18.2 («sobre un mismo bien … no se podrá aplicar más de una de las deducciones») **no se
   modela aquí**: el backlog lo deja fuera de los `scope` de este ticket porque afecta a deducciones
   de otros tickets y lo resuelve el llamador (ADR 004 §2). Este fichero no lo prueba; §6.6 admite
   expresamente dos deducciones sobre las mismas cuotas porque el ADR 006 §3 (Canarias) decide que
   son compatibles y que las cuotas a la Seguridad Social no son «un bien» a efectos del 18.2.
4. Los dos umbrales de renta **sí** son alternativos, y la alternancia la fija `filing_mode`, no una
   excepción: §4.6 prueba la misma renta en los dos modos con resultados contrarios (61.770,00 no
   cumple en individual y sí en conjunta), que es lo que descarta un módulo que tomase el umbral
   mayor siempre o el menor siempre.

## 9. Qué prueba cada bloque

| Sección | Bloques | Qué fija |
| :--- | ---: | :--- |
| §4.1 | 2 | punto 0 y punto 0,01 de la renta |
| §4.2 y §4.4 | 6 | las tres fronteras de 46.455,00 y de 61.770,00 con la base entera en la general |
| §4.3 y §4.5 | 6 | las mismas seis fronteras con la suma repartida entre las dos bases (art. 17) |
| §4.6 | 5 | el incremento de 15.315,00 del art. 15.1.a) y su exclusividad por modo de declaración |
| §4.7 | 3 | `negative_money`: bases negativas y sumandos de signo contrario |
| §5.1 y §5.2 | 7 | resta del art. 18.3, frontera del céntimo, punto 0 y suelo `$0` |
| §5.3 | 2 | `negative_money` en el gasto y la cobertura parcial |
| §6.1 y §6.2 | 8 | `empty_and_singleton_list` y las tres fronteras del tope del art. 18.1 |
| §6.3 | 2 | punto 0 y punto 0,01 de la cuota íntegra autonómica |
| §6.4 | 2 | `negative_money` en el sumando y en la cuota |
| §6.5 | 7 | el tope contra la cuota íntegra del art. 18 bis en los límites de tramo |
| §6.6 | 3 | composición 18.3 → 18.1, la cuota como techo efectivo y lista larga |

Total: **53 escenarios** `#[test]`, todos independientes y con los valores esperados deducidos del
BOE en el comentario de cada uno.
