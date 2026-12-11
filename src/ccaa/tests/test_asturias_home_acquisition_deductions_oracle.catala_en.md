> Using Asturias_home_acquisition_deductions

# Tests (Oracle) — W2-AS-06 Adquisición o adecuación de vivienda habitual con discapacidad y vivienda habitual protegida (arts. 4 y 6)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el
módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo 4 (líneas 275-289) y artículo 6 (líneas
297-321). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/asturias.json`, con huella
`0c4b4dd40c6a8d698b2e8eec8cf83766f733f60caf5ca51af560b95864b5a184`.

## 0. Texto de los dos artículos (cita literal)

### Artículo 4 — `sources/ccaa/2026/asturias/BOE-A-2015-945.md:275-289`

###### Artículo 4. Deducción por adquisición o adecuación de vivienda habitual en el Principado de Asturias para contribuyentes con discapacidad.

1\. Los contribuyentes que acrediten un grado de discapacidad igual o superior al 65 por ciento, con residencia habitual en el Principado de Asturias, podrán deducir el 3 por ciento de las cantidades satisfechas durante el ejercicio en la adquisición o adecuación de aquella vivienda que constituya o vaya a constituir su residencia habitual.

2\. La presente deducción resultará igualmente aplicable cuando la discapacidad sea padecida por el cónyuge, ascendientes o descendientes que convivan con el contribuyente durante más de 183 días al año y que no tengan rentas anuales, incluidas las exentas, superiores a 35 000 euros.

3\. La adquisición de la nueva vivienda o, en su caso, las obras e instalaciones en que la adecuación consista, deberán resultar estrictamente necesarias para la accesibilidad y comunicación sensorial, de manera que faciliten el desenvolvimiento digno y adecuado de las personas con discapacidad, extremo que habrá de ser acreditado ante la administración tributaria mediante resolución o certificado expedido por la consejería competente en materia de valoración de discapacidad.

4\. La base de la deducción la constituyen las cantidades satisfechas durante el ejercicio en la adquisición o rehabilitación de la vivienda, incluyéndose los importes destinados a la amortización de préstamos hipotecarios.

5\. La base máxima de esta deducción será de 15 000 euros.

6\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos ascendientes o descendientes para un mismo período impositivo, la base máxima de la deducción se prorrateará entre ellos por partes iguales. No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación de la reducción corresponderá a los de grado más cercano.

### Artículo 6 — `sources/ccaa/2026/asturias/BOE-A-2015-945.md:297-321`

###### Artículo 6. Deducción por inversión en vivienda habitual que tenga la consideración de protegida.

1\. Los contribuyentes que adquieran o rehabiliten una vivienda habitual que tenga la consideración de protegida, conforme a la normativa estatal o autonómica en la materia, tendrán derecho a aplicar la siguiente deducción por las cantidades satisfechas durante el ejercicio en la adquisición o rehabilitación de aquella:

Hasta 5.000 euros en el ejercicio en el que se lleve a cabo la adquisición o rehabilitación.

Hasta 1.000 euros en los ejercicios sucesivos.

2\. En el supuesto de que el gasto que origine el derecho a la deducción no resulte superior a los importes establecidos en el apartado anterior, el límite máximo de la deducción se fijará en la cuantía del citado gasto efectivo. El importe total de esta deducción no podrá superar en ningún caso los importes fijados en el apartado anterior.

3\. La base de la deducción la constituyen las cantidades satisfechas durante el ejercicio en la adquisición o rehabilitación de la vivienda, incluyéndose los importes destinados a la amortización de préstamos hipotecarios.

4\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

5\. En el supuesto en que el contribuyente carezca de cuota íntegra autonómica suficiente para aplicarse el total de la deducción en el período impositivo en que se lleve a cabo el gasto, el importe no deducido podrá aplicarse en los tres períodos impositivos siguientes hasta agotar, en su caso, el importe total de la deducción respetando lo previsto en el apartado 2. La aplicación de las cantidades pendientes de ejercicios previos se llevará a cabo después de aplicar las deducciones del ejercicio a las que el contribuyente tenga derecho.

6\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos bienes para un mismo período impositivo, el importe máximo de la deducción se prorrateará entre ellos por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquéllos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo redondeo por magnitud legal** (ADR 003 §3.c.1 y §3.d.1). Ninguno de los dos *scopes*
   encadena dos productos ni dos divisiones sobre `money`: la cadena se arrastra en `decimal` y se
   convierte a `money` una sola vez, al final. La `catala-metadata` congelada lo confirma con sus
   `internal` en `decimal` (`maximum_deduction_base`, `deduction_base`, `sharing_share`), y el art. 6
   declara `annual_cap` en `money` porque el tope del art. 6.1 **es** él mismo un importe legal
   (ADR 003 §3.c.2).
2. **Los topes de los dos artículos son de naturaleza distinta y no se confunden** (esta es la
   lectura que discrimina los casos de §5, §6, §10 y §12):
   - **Art. 4.5: el tope es una base** («La base máxima de esta deducción será de 15 000 euros»),
     así que se aplica **antes** del producto: `0,03 × min(cantidades; 15.000,00 ÷ n)`.
   - **Art. 6.1 y 6.2: el tope es un importe de deducción** («Hasta 5.000 euros» / «Hasta 1.000
     euros», y el apartado 2 manda que el límite máximo sea el gasto efectivo cuando no los supera y
     que el importe total no los supere en ningún caso), así que la deducción es
     `min(gasto efectivo; tope anual) ÷ n`: es el 100 por 100 del gasto acotado.
3. **El prorrateo del art. 4.6 recae sobre la base máxima, y el del art. 6.6 sobre el importe máximo**
   (el texto lo dice expresamente en cada artículo: «la base máxima de la deducción se prorrateará»
   frente a «el importe máximo de la deducción se prorrateará»). Consecuencia numérica que fija §6 y
   §12: en el art. 4 la división va **dentro** del `min` y antes del 3 por ciento
   (`0,03 × min(A; 15.000,00 ÷ n)`), mientras que en el art. 6 va **después** del `min`
   (`min(E; tope) ÷ n`). Las cantidades satisfechas por el contribuyente **no** se reparten: el
   prorrateo recae sobre el tope, no sobre lo que cada uno pagó.
4. **Suelo `$0` en toda deducción** (ADR 003 §4.1, regla de la Oleada 2): si una entrada de dominio
   negativo (cantidad satisfecha o gasto efectivo negativo) diera un resultado negativo, la salida se
   acota en `$0.00`. Se acota la deducción, nunca la base (§7 y §13).
5. **Desigualdades** (ADR 003 §1.1): «igual o superior al 65 por ciento» y «no superiores a 35 000
   euros» del art. 4, y «Hasta 5.000 euros» / «Hasta 1.000 euros» del art. 6.1, son `<=`: el valor
   exacto del umbral **pertenece** al derecho (los casos `u` de §5 y §10 dan el tope íntegro).
6. **Los hechos acreditados del llamador no se recalculan aquí** (ADR 003 §4.2): el grado de
   discapacidad del contribuyente o de sus familiares con la convivencia de más de 183 días y las
   rentas de hasta 35.000 euros del art. 4.1 y 4.2 llegan como
   `qualifying_disability_requirement_met`; la consideración de vivienda protegida, la residencia
   habitual en el Principado y la acreditación del art. 4.3 llegan resueltas dentro de
   `amounts_paid` / `eligible_expenditure`; y el ejercicio de la adquisición o rehabilitación del
   art. 6.1 llega como `first_year_of_acquisition_or_rehabilitation`. Lo que sí se prueba es que
   cada uno **frena o cambia** la deducción (§8, §9, §11).
7. **Divisores a salvo de cero** (ADR 003 §3.e.2 y la convención de la Oleada 2): con
   `taxpayers_sharing_deduction` a `0` o negativo el *scope* no divide por cero, se comporta como un
   solo contribuyente (`Integer.max of (n, 1)`) y da el importe íntegro, nunca `$0.00` (§7 y §13).
8. **Sin escala autonómica, sin listas y sin fechas en este ticket.** Los arts. 4 y 6 son
   «porcentaje × base con tope» y «tope sobre el gasto»: no hay tramos que probar ni columna «Cuota
   íntegra» que contrastar (esa comprobación es de `W2-AS-01`,
   `src/ccaa/tests/test_asturias_scale_oracle.catala_en.md`, y su divergencia de redondeo de un
   céntimo está fijada en ADR 007 §5). El backlog del ticket declara
   `edge_classes: ["negative_money", "zero_divisor"]`: ningún *scope* recibe listas ni fechas, así
   que `empty_and_singleton_list` y `boundary_dates` no se prueban ni se declaran (§14).
9. **Art. 4.3 y art. 6.5 quedan fuera del contrato congelado**: la acreditación de que las obras son
   estrictamente necesarias y el arrastre a los tres ejercicios siguientes por insuficiencia de cuota
   íntegra autonómica no tienen entrada en la `catala-metadata`; los resuelve el llamador (§14).
10. **Empates de medio céntimo.** Ningún caso de este fichero cae exactamente en medio céntimo, para
    no depender de la política de redondeo de la conversión `decimal` → `money` (los importes
    esperados solo exigen el redondeo final que el ADR 003 §3.d.1 fija para toda magnitud legal).

## 2. Cálculo a mano del art. 4 — `0,03 × min(cantidades; 15.000,00 ÷ n)`

**Sin prorrateo (n = 1)**, para fijar el 3 por ciento y la base máxima:

| Cantidades satisfechas | 3 % sin tope | ¿Muerde la base máxima? | Esperado |
| ---: | ---: | :--- | ---: |
| `$0.00` | 0,0000 | no | `$0.00` |
| `$0.01` | 0,0003 | no | `$0.00` |
| `$33.33` | 0,9999 | no | `$1.00` |
| `$1,000.00` | 30,0000 | no | `$30.00` |
| `$5,000.00` | 150,0000 | no | `$150.00` |
| `$14,999.99` | 449,9997 | no (u − 0,01) | `$450.00` |
| `$15,000.00` | 450,0000 | no (u) | `$450.00` |
| `$15,000.01` | 450,0003 | sí (u + 0,01); el céntimo coincide | `$450.00` |
| `$15,003.34` | 450,1002 → 450,10 | sí, y el céntimo cambia | `$450.00` |
| `$20,000.00` | 600,0000 | sí | `$450.00` |

La fila `$15,003.34` es la que discrimina el tope sobre la base: sin acotar daría `450,10` y acotando
`450,00`. El tope del art. 4.5 en euros es, por tanto, **450,00** (3 % de 15.000,00) y no 15.000.

**Con prorrateo de la base máxima (art. 4.6)**, donde la división entra antes del 3 por ciento:

| Cantidades | n | Base máxima prorrateada | Base aplicada | 3 % | Esperado |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `$1,000.00` | 2 | 7.500,00 | 1.000,00 | 30,0000 | `$30.00` |
| `$7,499.99` | 2 | 7.500,00 | 7.499,99 | 224,9997 | `$225.00` |
| `$7,500.00` | 2 | 7.500,00 | 7.500,00 | 225,0000 | `$225.00` |
| `$7,500.01` | 2 | 7.500,00 | 7.500,00 | 225,0000 | `$225.00` |
| `$7,501.00` | 2 | 7.500,00 | 7.500,00 | 225,0000 | `$225.00` (sin tope: 225,03) |
| `$20,000.00` | 2 | 7.500,00 | 7.500,00 | 225,0000 | `$225.00` |
| `$1,000.00` | 3 | 5.000,00 | 1.000,00 | 30,0000 | `$30.00` |
| `$10,000.00` | 3 | 5.000,00 | 5.000,00 | 150,0000 | `$150.00` |
| `$3,750.00` | 4 | 3.750,00 | 3.750,00 | 112,5000 | `$112.50` |
| `$3,000.00` | 7 | 2.142,857142857… | 2.142,857142857… | 64,2857142857 | `$64.29` |

La fila `$1,000.00` con `n = 2` es la que discrimina la lectura del art. 4.6: prorratear la **base
máxima** da `0,03 × 1.000,00 = 30,00`, mientras que prorratear la deducción daría `30,00 ÷ 2 = 15,00`
y prorratear las cantidades daría lo mismo. El texto dice «la base máxima de la deducción se
prorrateará», así que el esperado es `$30.00`. La fila `n = 7` prueba que la base máxima prorrateada
no se redondea antes del producto: `2.142,86 × 0,03 = 64,2858 → 64,29` y `2.142,857142857… × 0,03 =
64,2857142857 → 64,29` coinciden aquí, pero el arrastre en `decimal` es el que fija el ADR 003 §3.c.1.

## 3. Cálculo a mano del art. 6 — `min(gasto efectivo; tope anual) ÷ n`

Tope de 5.000,00 en el ejercicio de la adquisición o rehabilitación y de 1.000,00 en los sucesivos
(art. 6.1); el apartado 2 fija el límite máximo en el gasto efectivo cuando no supera esos importes y
prohíbe superarlos en ningún caso, de modo que la deducción es el 100 por 100 del gasto acotado.

| Gasto efectivo | ¿Primer ejercicio? | Tope | Base acotada | n | Esperado |
| ---: | :--- | ---: | ---: | ---: | ---: |
| `$0.00` | sí | 5.000,00 | 0,00 | 1 | `$0.00` |
| `$0.01` | sí | 5.000,00 | 0,01 | 1 | `$0.01` |
| `$4,999.99` | sí | 5.000,00 | 4.999,99 | 1 | `$4,999.99` |
| `$5,000.00` | sí | 5.000,00 | 5.000,00 | 1 | `$5,000.00` |
| `$5,000.01` | sí | 5.000,00 | 5.000,00 | 1 | `$5,000.00` |
| `$6,000.00` | sí | 5.000,00 | 5.000,00 | 1 | `$5,000.00` |
| `$1,000.01` | sí | 5.000,00 | 1.000,01 | 1 | `$1,000.01` |
| `$0.00` | no | 1.000,00 | 0,00 | 1 | `$0.00` |
| `$0.01` | no | 1.000,00 | 0,01 | 1 | `$0.01` |
| `$999.99` | no | 1.000,00 | 999,99 | 1 | `$999.99` |
| `$1,000.00` | no | 1.000,00 | 1.000,00 | 1 | `$1,000.00` |
| `$1,000.01` | no | 1.000,00 | 1.000,00 | 1 | `$1,000.00` |
| `$2,000.00` | no | 1.000,00 | 1.000,00 | 1 | `$1,000.00` |
| `$0.02` | sí | 5.000,00 | 0,02 | 3 | `$0.01` (0,006666… → 0,01) |
| `$1.00` | no | 1.000,00 | 1,00 | 3 | `$0.33` (0,3333… → 0,33) |
| `$1,000.00` | sí | 5.000,00 | 1.000,00 | 2 | `$500.00` |
| `$1,200.00` | sí | 5.000,00 | 1.200,00 | 2 | `$600.00` |
| `$6,000.00` | sí | 5.000,00 | 5.000,00 | 2 | `$2,500.00` |
| `$10,000.00` | sí | 5.000,00 | 5.000,00 | 3 | `$1,666.67` (5.000÷3 = 1.666,666…) |
| `$2,000.00` | sí | 5.000,00 | 2.000,00 | 8 | `$250.00` |
| `$2,000.00` | no | 1.000,00 | 1.000,00 | 3 | `$333.33` (1.000÷3 = 333,333…) |

La pareja `$1,000.01` con primer ejercicio (`$1,000.01`) y con ejercicio sucesivo (`$1,000.00`) es la
que prueba que la entrada booleana cambia el tope y no el redondeo. La fila `$6,000.00` con `n = 2`
frente a `n = 1` prueba que el prorrateo del art. 6.6 se aplica **después** de acotar: `5.000,00 ÷ 2`,
no `6.000,00 ÷ 2` ni `5.000,00` para cada uno.

## 4. Art. 4.1 — el 3 por ciento y el suelo del importe

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Zero_Amount_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Zero_Amount_0_00:
  # Art. 4.1 y 4.5: con cero cantidades satisfechas el 3 por ciento es 0,0000 y la deducción
  # es $0.00. Frontera inferior de todo importe (regla de la Oleada 2: $0 en $0 y $0.01).
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_One_Cent_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_One_Cent_0_00:
  # Un céntimo: 0,01 × 0,03 = 0,0003 → $0.00 (el céntimo de base no llega a medio céntimo
  # de deducción). Cierra la frontera inferior del 3 por ciento.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_First_Cent_1_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_First_Cent_1_00:
  # 33,33 × 0,03 = 0,9999 → $1.00: el primer importe en el que el 3 por ciento da un céntimo
  # redondeado. Prueba que el redondeo es al céntimo más próximo y no truncamiento (0,99).
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $33.33
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $1.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Thousand_30_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Thousand_30_00:
  # 1.000,00 × 0,03 = 30,00 exactos, con la base máxima muy por encima: el tipo del art. 4.1
  # se aplica tal cual.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Five_Thousand_150_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Five_Thousand_150_00:
  # 5.000,00 × 0,03 = 150,00. Es la misma cifra de gasto que el tope del art. 6.1, pero aquí
  # no hay tope de deducción: el tope del art. 4.5 es de base (15.000,00) y no muerde.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $5,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $150.00
```

## 5. Art. 4.5 — frontera de la base máxima de 15.000,00 € (n = 1)

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Lower_Boundary_450_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Lower_Boundary_450_00:
  # u − 0,01 de la base máxima: 14.999,99 × 0,03 = 449,9997 → $450.00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $14,999.99
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Exact_450_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Exact_450_00:
  # u de la base máxima: 15.000,00 × 0,03 = 450,00 exactos. «Hasta» incluye el extremo
  # (ADR 003 §1.1), así que el tope íntegro pertenece al contribuyente.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Upper_Boundary_450_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Upper_Boundary_450_00:
  # u + 0,01: 15.000,01 × 0,03 = 450,0003 → 450,00 sin tope y 450,00 con la base acotada.
  # El céntimo coincide, así que el caso no discrimina por sí solo; lo hace con
  # `Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Maximum_Bites_450_00`.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Maximum_Bites_450_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Base_Maximum_Bites_450_00:
  # 15.003,34 × 0,03 = 450,1002 → 450,10 sin tope; con la base acotada en 15.000,00 → 450,00.
  # Es el caso que discrimina que el art. 4.5 acota la BASE y no el importe de la deducción.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,003.34
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Well_Above_Maximum_450_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Well_Above_Maximum_450_00:
  # 20.000,00 × 0,03 = 600,00 sin tope; con la base acotada → $450.00. El tope en euros del
  # art. 4 es 450,00 y no 15.000,00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $20,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```

## 6. Art. 4.6 — prorrateo de la base máxima antes del 3 por ciento

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Own_Amounts_30_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Own_Amounts_30_00:
  # Art. 4.6: la base máxima se prorratea (15.000,00 ÷ 2 = 7.500,00) y las cantidades del
  # contribuyente no se reparten. 1.000,00 × 0,03 = $30.00. La lectura contraria —prorratear la
  # deducción o las cantidades— daría $15.00, así que este caso discrimina la dos lecturas.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_housing_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Lower_Boundary_225_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Lower_Boundary_225_00:
  # u − 0,01 de la base máxima prorrateada (7.500,00): 7.499,99 × 0,03 = 224,9997 → $225.00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $7,499.99
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_housing_deduction = $225.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Exact_225_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Exact_225_00:
  # u de la base máxima prorrateada: 7.500,00 × 0,03 = 225,00 exactos.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $7,500.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_housing_deduction = $225.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Upper_Boundary_225_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Upper_Boundary_225_00:
  # u + 0,01: 7.500,01 × 0,03 = 225,0003 y la base acotada da 225,0000; las dos → $225.00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $7,500.01
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_housing_deduction = $225.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Maximum_Bites_225_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Maximum_Bites_225_00:
  # 7.501,00 × 0,03 = 225,03 sin tope; con la base prorrateada (7.500,00) → $225.00. Prueba que
  # lo que se acota es la base máxima prorrateada y que el tope muerde por tres céntimos.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $7,501.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_housing_deduction = $225.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Above_225_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Two_Above_225_00:
  # 20.000,00 con dos contribuyentes: base máxima prorrateada 7.500,00 × 0,03 = $225.00. La suma
  # de los dos no puede pasar de los 450,00 del tope conjunto (2 × 225,00 = 450,00).
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $20,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_housing_deduction = $225.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Three_150_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Three_150_00:
  # Tres contribuyentes: base máxima prorrateada 15.000,00 ÷ 3 = 5.000,00; 5.000,00 × 0,03 =
  # $150.00 (y 3 × 150,00 = 450,00, el tope conjunto).
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $10,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_housing_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Three_Small_30_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Three_Small_30_00:
  # Con tres contribuyentes y sólo 1.000,00 satisfechos por cada uno, la base máxima
  # prorrateada (5.000,00) no muerde y la deducción es 1.000,00 × 0,03 = $30.00: el reparto del
  # art. 4.6 sólo afecta al tope.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_housing_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Four_112_50:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Four_112_50:
  # Cuatro contribuyentes: base máxima prorrateada 15.000,00 ÷ 4 = 3.750,00; 3.750,00 × 0,03 =
  # 112,50 exactos, sin redondeo de por medio.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $3,750.00
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.disabled_housing_deduction = $112.50
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Seven_64_29:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Shared_Seven_64_29:
  # Siete contribuyentes: base máxima prorrateada 15.000,00 ÷ 7 = 2.142,857142857…, que se
  # arrastra en decimal (no se redondea antes del producto, ADR 003 §3.c.1); × 0,03 =
  # 64,2857142857 → $64.29.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $3,000.00
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.disabled_housing_deduction = $64.29
```

## 7. Art. 4 — `negative_money` y `zero_divisor`

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Negative_Amounts_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Negative_Amounts_0_00:
  # Clase negative_money (importe negativo literal): cantidades satisfechas de −5.000,00 dan un
  # producto de −150,00, que no es una deducción. ADR 003 §4.1: el importe se acota en $0.00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals -$5,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Negative_One_Cent_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Negative_One_Cent_0_00:
  # Clase negative_money en la frontera: −0,01 × 0,03 = −0,0003 → $0.00, no −$0.00 ni un importe
  # con signo.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals -$0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Negative_Shared_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Negative_Shared_0_00:
  # negative_money con prorrateo: −6.000,00 acotado por la base máxima prorrateada (5.000,00)
  # sigue siendo negativo (−5.000,00) y el 3 por ciento da −150,00 → $0.00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals -$6,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Zero_Taxpayers_450_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Zero_Taxpayers_450_00:
  # Clase zero_divisor: con taxpayers_sharing_deduction a 0 el módulo no puede dividir. El divisor
  # se blinda con Integer.max of (n, 1) y se comporta como un solo contribuyente:
  # min(15.000,00; 15.000,00 ÷ 1) × 0,03 = $450.00 (nunca $0.00 ni un importe indefinido).
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.disabled_housing_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Negative_Taxpayers_30_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Negative_Taxpayers_30_00:
  # Un número negativo de contribuyentes está fuera de contrato, pero Integer.max of (n, 1) lo
  # lleva a 1: 1.000,00 × 0,03 = $30.00, el mismo blindaje que el cero y sin que el divisor
  # negativo convierta la deducción en un importe negativo.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.disabled_housing_deduction = $30.00
```

## 8. Art. 4.1 y 4.2 — el hecho acreditado del llamador

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Requirement_Not_Met_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Requirement_Not_Met_0_00:
  # Ni el grado de discapacidad del art. 4.1 ni el supuesto del art. 4.2 concurren: sin el hecho
  # acreditado no hay deducción por muchas cantidades que se hayan satisfecho, y el tope de la
  # base máxima no la rescata.
  definition result.qualifying_disability_requirement_met equals false
  definition result.amounts_paid equals $15,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Requirement_Not_Met_Shared_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Requirement_Not_Met_Shared_0_00:
  # El hecho acreditado manda también sobre el reparto del art. 4.6: sin derecho no hay base
  # máxima que prorratear ni deducción que repartir.
  definition result.qualifying_disability_requirement_met equals false
  definition result.amounts_paid equals $20,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Requirement_Met_At_Base_Maximum_450_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Disabled_Housing_Requirement_Met_At_Base_Maximum_450_00:
  # Art. 4.2 (discapacidad del cónyuge, ascendientes o descendientes) entra por el mismo booleano
  # que el art. 4.1: con el hecho acreditado y la base en el tope, 15.000,00 × 0,03 = $450.00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```

## 9. Art. 6.1 — frontera del tope de 5.000,00 € (ejercicio de la adquisición o rehabilitación)

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Zero_Expenditure_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Zero_Expenditure_0_00:
  # Gasto efectivo de $0.00 en el primer ejercicio: el art. 6.2 fija el límite máximo en la
  # cuantía del gasto, así que la deducción es $0.00. Frontera inferior del importe.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_One_Cent_0_01:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_One_Cent_0_01:
  # Un céntimo de gasto: min(0,01; 5.000,00) = 0,01 → $0.01. El art. 6.2 da el 100 por 100 del
  # gasto efectivo cuando no supera el tope.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Lower_Boundary_4_999_99:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Lower_Boundary_4_999_99:
  # u − 0,01 del tope de 5.000,00: el gasto no supera el tope y el art. 6.2 fija el límite máximo
  # en el gasto efectivo → $4,999.99.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $4,999.99
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $4,999.99
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Exact_5_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Exact_5_000_00:
  # u del tope: «Hasta 5.000 euros» incluye el extremo (ADR 003 §1.1) → $5,000.00.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $5,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Upper_Boundary_5_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Upper_Boundary_5_000_00:
  # u + 0,01: el gasto supera el tope en un céntimo, pero el art. 6.2 prohíbe que el importe total
  # supere los 5.000,00 euros → $5,000.00 (no 5.000,01).
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $5,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Bites_5_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Bites_5_000_00:
  # 6.000,00 de gasto acotados por el tope del primer ejercicio → $5,000.00.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $6,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Small_1_000_01:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_First_Year_Small_1_000_01:
  # 1.000,01 en el primer ejercicio: el tope de 5.000,00 no muerde y la deducción es el gasto
  # → $1,000.01. Es la pareja del caso del ejercicio sucesivo con el mismo gasto
  # (`Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Upper_Boundary_1_000_00`), que da
  # $1,000.00: discrimina que la entrada booleana cambia el tope.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $1,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $1,000.01
```

## 10. Art. 6.1 — frontera del tope de 1.000,00 € (ejercicios sucesivos)

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Zero_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Zero_0_00:
  # Ejercicio sucesivo sin gasto: $0.00.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_One_Cent_0_01:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_One_Cent_0_01:
  # Un céntimo en un ejercicio sucesivo: min(0,01; 1.000,00) → $0.01.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Lower_Boundary_999_99:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Lower_Boundary_999_99:
  # u − 0,01 del tope de 1.000,00 → el gasto efectivo es el límite: $999.99.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $999.99
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $999.99
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Exact_1_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Exact_1_000_00:
  # u del tope de los ejercicios sucesivos: «Hasta 1.000 euros» → $1,000.00.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Upper_Boundary_1_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Upper_Boundary_1_000_00:
  # u + 0,01: 1.000,01 acotados por 1.000,00 → $1,000.00. Con el mismo gasto en el primer
  # ejercicio la deducción sería $1,000.01: es el par que discrimina el tope del art. 6.1.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $1,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Bites_1_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Bites_1_000_00:
  # 2.000,00 de gasto en un ejercicio sucesivo → tope de 1.000,00: $1,000.00, no 5.000,00 ni
  # 2.000,00.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $2,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $1,000.00
```

## 11. Art. 6.2 — el límite máximo es el gasto efectivo

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Expenditure_Is_The_Limit_600_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Expenditure_Is_The_Limit_600_00:
  # 600,00 de gasto en el primer ejercicio: muy por debajo del tope de 5.000,00, y el art. 6.2
  # fija el límite máximo en la cuantía del gasto efectivo. La deducción es el 100 por 100 del
  # gasto (no un porcentaje suyo): $600.00.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $600.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Expenditure_Limit_400_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Later_Year_Expenditure_Limit_400_00:
  # 400,00 de gasto en un ejercicio sucesivo: el límite es el gasto, no los 1.000,00 del tope
  # → $400.00.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $400.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $400.00
```

## 12. Art. 6.6 — prorrateo del importe máximo después de acotar

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Two_500_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Two_500_00:
  # Dos contribuyentes por los mismos bienes con 1.000,00 de gasto: min(1.000,00; 5.000,00) =
  # 1.000,00 ÷ 2 = $500.00. El reparto recae sobre el importe máximo (art. 6.6), que el art. 6.2
  # fija en el gasto efectivo cuando no supera el tope.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.protected_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Two_600_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Two_600_00:
  # 1.200,00 de gasto y dos contribuyentes: 1.200,00 ÷ 2 = $600.00, sin que ningún tope muerda.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $1,200.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.protected_housing_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Two_2_500_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Two_2_500_00:
  # 6.000,00 de gasto y dos contribuyentes: primero se acota en 5.000,00 y después se reparte
  # → 5.000,00 ÷ 2 = $2,500.00 (no 3.000,00, que sería el reparto sin tope). La suma de los dos
  # no supera los 5.000,00 del art. 6.1.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $6,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.protected_housing_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Three_1_666_67:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Three_1_666_67:
  # 10.000,00 de gasto y tres contribuyentes: 5.000,00 ÷ 3 = 1.666,666… → $1,666.67 (un solo
  # redondeo al final; 3 × 1.666,67 = 5.000,01, pero cada declaración es independiente).
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $10,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.protected_housing_deduction = $1,666.67
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Eight_250_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Eight_250_00:
  # 2.000,00 de gasto entre ocho contribuyentes: 2.000,00 ÷ 8 = 250,00 exactos.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $2,000.00
  definition result.taxpayers_sharing_deduction equals 8
  assertion result.protected_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Three_Later_333_33:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Three_Later_333_33:
  # Ejercicio sucesivo con 2.000,00 de gasto y tres contribuyentes: tope 1.000,00 ÷ 3 =
  # 333,333… → $333.33.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $2,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.protected_housing_deduction = $333.33
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Three_Two_Cents_0_01:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Three_Two_Cents_0_01:
  # Dos céntimos de gasto entre tres: 0,02 ÷ 3 = 0,006666… → $0.01. Prueba que el reparto se
  # hace en decimal y se redondea una sola vez, y no truncando a cero.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $0.02
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.protected_housing_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Three_One_Euro_0_33:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Shared_Three_One_Euro_0_33:
  # Un euro de gasto en un ejercicio sucesivo entre tres: 1,00 ÷ 3 = 0,3333… → $0.33.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $1.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.protected_housing_deduction = $0.33
```

## 13. Art. 6 — `negative_money` y `zero_divisor`

```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Negative_Expenditure_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Negative_Expenditure_0_00:
  # Clase negative_money (importe negativo literal): un gasto efectivo de −1.000,00 no genera
  # deducción; el importe se acota en $0.00 (ADR 003 §4.1).
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals -$1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Negative_One_Cent_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Negative_One_Cent_0_00:
  # negative_money en la frontera: −0,01 acotado por el tope de 1.000,00 sigue siendo −0,01 y el
  # resultado se acota en $0.00, no −$0.00.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals -$0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Negative_Shared_0_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Negative_Shared_0_00:
  # negative_money con reparto: −5.000,00 ÷ 2 = −2.500,00 → $0.00. Un divisor mayor no convierte
  # un gasto negativo en una deducción positiva.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals -$5,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.protected_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Zero_Taxpayers_5_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Zero_Taxpayers_5_000_00:
  # Clase zero_divisor: con taxpayers_sharing_deduction a 0 el divisor se blinda con
  # Integer.max of (n, 1); min(6.000,00; 5.000,00) ÷ 1 = $5,000.00 (nunca $0.00 ni un importe
  # indefinido).
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $6,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.protected_housing_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Zero_Taxpayers_Later_1_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Zero_Taxpayers_Later_1_000_00:
  # zero_divisor en un ejercicio sucesivo: min(2.000,00; 1.000,00) ÷ 1 = $1,000.00.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $2,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.protected_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Negative_Taxpayers_1_000_00:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction
scope Test_W2AS06_Oracle_Asturias_Protected_Housing_Negative_Taxpayers_1_000_00:
  # Un número negativo de contribuyentes está fuera de contrato, pero Integer.max of (n, 1) lo
  # lleva a 1: min(2.000,00; 1.000,00) ÷ 1 = $1,000.00, sin producir un importe negativo por un
  # divisor negativo.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $2,000.00
  definition result.taxpayers_sharing_deduction equals -3
  assertion result.protected_housing_deduction = $1,000.00
```

## 14. Cobertura del ticket y lo que queda fuera

| Requisito del ticket | Dónde queda cubierto |
| :--- | :--- |
| Frontera `u − 0,01`, `u`, `u + 0,01` de `$15,000.00` | §5 (`14.999,99`, `15.000,00`, `15.000,01`) y §6 con el tope prorrateado (`7.499,99`, `7.500,00`, `7.500,01`) |
| Frontera de `$5,000.00` | §9 (`4.999,99`, `5.000,00`, `5.000,01`) |
| Frontera de `$1,000.00` | §10 (`999,99`, `1.000,00`, `1.000,01`) |
| Valor exacto del `3 %` | §4 y §2 (`33,33 → 1,00`; `1.000,00 → 30,00`; `5.000,00 → 150,00`) |
| `$0` en `$0` y `$0.01` | §4 (`$0.00`, `$0.01`), §9 y §10 (`$0.00`, `$0.01`), §12 (`$0.02` entre tres) |
| `negative_money` | §7 (art. 4) y §13 (art. 6), con importe negativo literal y con prorrateo |
| `zero_divisor` | §7 (art. 4, `n = 0` y `n = -2`) y §13 (art. 6, `n = 0` dos veces y `n = -3`) |
| Cada `label` que el texto haga prevalecer | el hecho acreditado del art. 4.1 y 4.2 prevalece sobre todo (§8); el tope del art. 6.1 prevalece sobre el gasto y el del art. 6.2 sobre el importe (§9 a §11) |

**Fuera del contrato congelado, y por qué no se prueba aquí:**

1. **Art. 4.3**: la acreditación de que la adquisición o las obras son estrictamente necesarias para
   la accesibilidad no tiene entrada en la `catala-metadata`; es un hecho del llamador (ADR 003 §4.2).
2. **Art. 4.6, segunda frase**: la preferencia de «los de grado más cercano» cuando los contribuyentes
   tienen distinto parentesco con el ascendiente o descendiente **no** tiene entrada en la
   `catala-metadata` congelada, así que el reparto por partes iguales de §6 es el único caso que este
   fichero puede fijar. Se deja abierto en el cierre JSON.
3. **Art. 4.1, residencia habitual en el Principado** y **art. 6.1, vivienda protegida**: llegan
   resueltos al llamador y se documentan en el contrato de las entradas; no hay booleano propio.
4. **Art. 6.5**: el arrastre a los tres ejercicios siguientes por insuficiencia de cuota íntegra
   autonómica queda fuera del *scope* por decisión del Planner (nota del ticket en
   `docs/wave2_backlog/asturias.json`) y no tiene entrada.
5. **Escala autonómica del art. 2 y columna «Cuota íntegra»**: la comprobación de los tramos y de la
   divergencia de un céntimo que fija el ADR 007 §5 corresponde a `W2-AS-01`
   (`src/ccaa/tests/test_asturias_scale_oracle.catala_en.md`); los arts. 4 y 6 no tienen tramos.
6. **`empty_and_singleton_list` y `boundary_dates`**: ningún *scope* de este ticket recibe listas ni
   fechas, y el backlog no las declara en `edge_classes`.
