> Using Andalucia_disability_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AN-07 Deducciones por discapacidad del contribuyente (art. 16) y de su cónyuge o pareja de hecho (art. 17)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Norma fijada: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículos **16** (líneas 357-362) y **17** (líneas
363-370), con el artículo **3** del concepto de persona con discapacidad (líneas 201-208). La
interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/andalucia.json`, con huella
`9f7f846b5b7a59ae8bb581b27a7c7488de5bbad1c8aaf12624431f883915b268`.

## 0. Texto de los artículos (cita literal)

### Artículo 16

```text
###### Artículo 16. Deducción autonómica para contribuyentes con discapacidad.

1\. Los contribuyentes que tengan la consideración de personas con discapacidad tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 150 euros.

2\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros, en caso de tributación individual, o a 30.000 euros en caso de tributación conjunta.
```

### Artículo 17

```text
###### Artículo 17. Deducción autonómica para contribuyentes con cónyuges o parejas de hecho con discapacidad.

1\. Los contribuyentes con cónyuges o parejas inscritas en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras administraciones públicas que no sean declarantes por tributación individual del impuesto en el ejercicio y con un grado de discapacidad igual o superior al 65% tendrán derecho a aplicar una deducción de 100 euros en la cuota íntegra autonómica.

2\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros, en caso de tributación individual, o a 30.000 euros en caso de tributación conjunta.

3\. No tendrán derecho a aplicar esta deducción los contribuyentes con cónyuges o parejas de hecho con discapacidad que hayan aplicado la deducción prevista en el artículo anterior.
```

### Artículo 3 (remisión del art. 16.1: «personas con discapacidad»)

```text
###### Artículo 3. Consideración de persona con discapacidad.

A los efectos de esta Ley, la consideración de persona con discapacidad es la fijada por la normativa estatal del impuesto sobre la renta de las personas físicas, según lo siguiente:

1\. Tendrán la consideración de personas con discapacidad los contribuyentes que tengan reconocido un grado igual o superior al 33 por ciento, de acuerdo con el baremo a que se refiere el artículo 367 del texto refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 8/2015, de 30 de octubre, o norma que lo sustituya.

2\. En particular, se considerará acreditado un grado de discapacidad igual o superior al 33 por ciento en el caso de los pensionistas de la Seguridad Social que tengan reconocida una pensión de incapacidad permanente total, absoluta o gran invalidez y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no sea superior a U»** → `<= U` (ADR 003 §1.1, fila «no supere / no exceda»): el valor exacto
   del umbral **cumple** y `u + 0,01` **no cumple**. Es la fórmula de los arts. 16.2 y 17.2, idéntica
   en los dos, con los mismos dos importes por modalidad de tributación.
2. **La magnitud limitada es la suma, no cada base.** El texto dice «la suma de las bases imponibles
   general y del ahorro»: 12.500,00 + 12.500,00 pasa el umbral individual de 25.000,00 aunque ninguna
   de las dos bases llegue al umbral por separado, y 25.000,00 + 0,01 no lo pasa. La suma es
   algebraica: una base negativa compensa a la otra (casos de §11).
3. **«tengan la consideración de personas con discapacidad»** (art. 16.1) remite al art. 3.1, que la
   reconoce a partir de un grado «igual o superior al 33 por ciento». En `Fiscal_types.DisabilityLevel`
   el umbral es la frontera entre `None` y `Between33And65`: los dos constructores con grado
   (`Between33And65` desde el 33 % y `AtLeast65`) dan derecho a los 150 euros, y `None` no. Es una
   frontera de enumeración, no de importe: no existe un «32,99 %» que probar (`DisabilityLevel` no
   lleva el grado numérico).
4. **«igual o superior al 65%»** (art. 17.1) → `Fiscal_types.DisabilityLevel.AtLeast65`, y el texto
   estatal del mismo umbral ya lo lee así en `src/core/fiscal_types.catala_en.md` §5 y en los módulos
   que lo aplican (`galicia_minimum.catala_en.md:47`). `Between33And65` (33 % a 64 %) **no** cumple el
   art. 17.1 aunque sí cumpliera el art. 16.1. Frontera de enumeración: el valor exacto del 65 % es
   `AtLeast65`.
5. **«que no sean declarantes por tributación individual del impuesto en el ejercicio»** (art. 17.1)
   es el hecho que documenta `spouse_or_partner_files_individual_return` (`notes` del ticket: el
   módulo no puede deducirlo de sus entradas). El requisito es negativo: `false` cumple, `true` anula
   la deducción.
6. **Las cuantías son fijas: 150,00 y 100,00 euros.** No hay porcentaje, producto, división ni
   prorrateo en ninguno de los dos artículos (`rounding_notes` del ticket), así que no hay redondeo
   que probar y el importe no disminuye cuando las bases son pequeñas: con bases a cero la deducción
   sigue siendo el importe legal íntegro (§6 y §10). El único suelo es el `$0` de la deducción
   (ADR 003 §4.1) y tampoco puede hacer falta: una cuantía fija nunca es negativa. Los casos de §11
   lo fijan con bases negativas.
7. **Art. 17.3 es una incompatibilidad entre las dos deducciones, no dentro de un scope.** Cada scope
   solo conoce sus propias entradas y ninguno de los dos recibe la deducción del otro, así que la
   prelación la resuelve el llamador entregando `$0` en la que no aplique (ADR 004 §2 y `notes` del
   ticket). El caso de §12 lo deja fijado: los dos scopes devuelven su importe legal completo a la
   vez y el módulo no elige.
8. **`negative_money` es la única clase de entrada declarada** y se cubre con importes negativos
   literales en las bases (§11). Las bases imponibles negativas son datos fuera de dominio (ADR 003
   §4.4) que el scope no corrige ni reinterpreta: el signo entra en la suma tal cual, como en el art.
   48.a LIRPF, y lo que se acota en `$0` es la deducción, nunca la base (ADR 003 §4.1).

## 2. Aritmética a mano de los dos artículos

| Artículo | Deducción | Condiciones (todas copulativas) |
| :--- | :--- | :--- |
| 16.1 y 16.2 | `$150.00` | `taxpayer_disability_level` es `Between33And65` o `AtLeast65` (art. 3.1: grado ≥ 33 %) **y** `general_tax_base + savings_tax_base <= $25,000.00` (individual) o `<= $30,000.00` (conjunta) |
| 17.1 y 17.2 | `$100.00` | `spouse_or_partner_disability_level` es `AtLeast65` (grado ≥ 65 %) **y** `spouse_or_partner_files_individual_return` es `false` **y** `general_tax_base + savings_tax_base <= $25,000.00` (individual) o `<= $30,000.00` (conjunta) |

En cualquier otro caso la deducción es `$0.00`. No hay orden de prelación entre condiciones: los
requisitos son copulativos y el fallo de cualquiera de ellos deja el importe en cero, que es lo que
prueban los casos de requisito fallido en solitario (§5, §9 y §11).

## 3. Art. 16.2 — umbral de `$25,000.00` en tributación individual

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Individual_Limit_Under:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Individual_Limit_Under:
  # u - 0,01 del umbral de 25.000,00 (individual), repartido entre las dos bases:
  # 20.000,00 + 4.999,99 = 24.999,99 <= 25.000,00. La cuantía del art. 16.1 es
  # fija: 150,00 aunque la base no llegue al umbral.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Individual_Limit_At:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Individual_Limit_At:
  # u del umbral de 25.000,00: 20.000,00 + 5.000,00 = 25.000,00. «no sea superior
  # a» es <= (ADR 003 §1.1), así que el valor exacto SÍ cumple: 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Individual_Limit_Over:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Individual_Limit_Over:
  # u + 0,01 del umbral de 25.000,00: 20.000,00 + 5.000,01 = 25.000,01 > 25.000,00.
  # El art. 16.2 no se cumple y no hay deducción: 0,00, no una deducción reducida.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Individual_Limit_Over_From_Savings:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Individual_Limit_Over_From_Savings:
  # El céntimo que rompe el umbral está en la base del ahorro, no en la general:
  # 25.000,00 + 0,01 = 25.000,01 > 25.000,00. Prueba que la magnitud limitada es
  # la suma de las dos bases (art. 16.2) y no solo la general.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Individual_Limit_Sum_Reaches:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Individual_Limit_Sum_Reaches:
  # Ninguna base llega sola al umbral, pero la suma sí lo toca exactamente:
  # 12.500,00 + 12.500,00 = 25.000,00 <= 25.000,00. 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $12,500.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

## 4. Art. 16.2 — umbral de `$30,000.00` en tributación conjunta

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Joint_Limit_Under:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Joint_Limit_Under:
  # u - 0,01 del umbral de 30.000,00 (conjunta): 20.000,00 + 9.999,99 = 29.999,99.
  # Cumple; 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Joint_Limit_At:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Joint_Limit_At:
  # u del umbral de 30.000,00: 20.000,00 + 10.000,00 = 30.000,00. El valor exacto
  # cumple el «no sea superior a» de la conjunta: 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Joint_Limit_Over:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Joint_Limit_Over:
  # u + 0,01 del umbral de 30.000,00: 20.000,00 + 10.000,01 = 30.000,01 > 30.000,00.
  # No hay deducción: 0,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Joint_Limit_Above_Individual:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Joint_Limit_Above_Individual:
  # 25.000,01 en tributación conjunta: por encima del umbral individual y por
  # debajo del de la conjunta, así que sí aplica. Prueba que la rama usa los
  # 30.000,00 del art. 16.2 cuando filing_mode es Joint. 150,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Individual_No_Joint_Extension:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Individual_No_Joint_Extension:
  # 30.000,00 en tributación individual: el umbral de la conjunta NO se extiende a
  # la individual, así que el art. 16.2 no se cumple: 0,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

## 5. Arts. 16.1 y 3 — la consideración de persona con discapacidad (33 %)

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_No_Disability_No_Deduction:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_No_Disability_No_Deduction:
  # Frontera inferior del art. 3.1 (grado inferior al 33 %): DisabilityLevel.None.
  # Con 10.000,00 de bases el art. 16.2 se cumple, pero falta el requisito del
  # art. 16.1 y no hay deducción: 0,00.
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Grade_33_Lower_Bound:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Grade_33_Lower_Bound:
  # Valor exacto del umbral del 33 % del art. 3.1: el grado reconocido es
  # «igual o superior al 33 por ciento», así que el constructor Between33And65
  # (que arranca en el 33 %) ya da derecho a los 150,00 del art. 16.1.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Grade_At_Least_65_Same_Amount:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Grade_At_Least_65_Same_Amount:
  # El art. 16.1 no gradúa la cuantía: un grado del 65 % o superior cobra los
  # mismos 150,00 que el tramo del 33 % (el texto fija «una deducción de 150
  # euros», sin tramos). 10.000,00 de bases: cumple el 16.2.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_No_Disability_Zero_Base:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_No_Disability_Zero_Base:
  # Las bases a cero no sustituyen al requisito del grado: sin discapacidad
  # (art. 3.1) el art. 16.2 cumplido no da derecho a nada. 0,00.
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $0.00
```

## 6. Art. 16 — la cuantía es fija: bases a cero y bases mínimas

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Zero_Bases_Full_Amount:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Zero_Bases_Full_Amount:
  # $0 del art. 16.1: la deducción es una cuantía legal fija, no un porcentaje de
  # la base. Con bases a cero (suma 0,00 <= 25.000,00) siguen siendo 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_One_Cent_Bases_Full_Amount:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_One_Cent_Bases_Full_Amount:
  # $0,01 del art. 16.1: el otro extremo inferior de la frontera declarada. La
  # suma 0,01 <= 25.000,00 y la cuantía no se prorratea: 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

## 7. Art. 17.2 — umbral de `$25,000.00` en tributación individual

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Individual_Limit_Under:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Individual_Limit_Under:
  # u - 0,01 del umbral de 25.000,00: 20.000,00 + 4.999,99 = 24.999,99. Cumple el
  # art. 17.2 y la cuantía fija del art. 17.1 es 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Individual_Limit_At:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Individual_Limit_At:
  # u del umbral de 25.000,00: 20.000,00 + 5.000,00 = 25.000,00. «no sea superior
  # a» es <= (ADR 003 §1.1): el valor exacto cumple. 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Individual_Limit_Over:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Individual_Limit_Over:
  # u + 0,01 del umbral de 25.000,00: 20.000,00 + 5.000,01 = 25.000,01. El
  # art. 17.2 no se cumple: 0,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Individual_Limit_Over_From_Savings:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Individual_Limit_Over_From_Savings:
  # El céntimo que rompe el umbral está en la base del ahorro:
  # 25.000,00 + 0,01 = 25.000,01 > 25.000,00. La suma del art. 17.2 incluye las
  # dos bases. 0,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

## 8. Art. 17.2 — umbral de `$30,000.00` en tributación conjunta

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Joint_Limit_Under:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Joint_Limit_Under:
  # u - 0,01 del umbral de 30.000,00 (conjunta): 20.000,00 + 9.999,99 = 29.999,99.
  # Cumple; 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Joint_Limit_At:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Joint_Limit_At:
  # u del umbral de 30.000,00: 20.000,00 + 10.000,00 = 30.000,00. El valor exacto
  # cumple: 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Joint_Limit_Over:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Joint_Limit_Over:
  # u + 0,01 del umbral de 30.000,00: 20.000,00 + 10.000,01 = 30.000,01. 0,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Joint_Limit_Above_Individual:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Joint_Limit_Above_Individual:
  # 25.000,01 en conjunta: por encima del umbral individual y por debajo del de la
  # conjunta, así que sí aplica. Prueba que la rama lee los 30.000,00 del art.
  # 17.2. 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Individual_No_Joint_Extension:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Individual_No_Joint_Extension:
  # 30.000,00 en tributación individual: el umbral de la conjunta no se extiende a
  # la individual. 0,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

## 9. Art. 17.1 — el grado del 65 % y el requisito de no declarante

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Grade_64_Not_Enough:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Grade_64_Not_Enough:
  # u - 0,01 del umbral del 65 % del art. 17.1, en la escala de la enumeración: un
  # grado del 33 % al 64 % es Between33And65 y NO llega al 65 %. Cumple el resto
  # (no declarante, bases de 10.000,00) y no hay deducción: 0,00.
  definition result.spouse_or_partner_disability_level equals Between33And65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Grade_65_Lower_Bound:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Grade_65_Lower_Bound:
  # Valor exacto del umbral del 65 % del art. 17.1: «igual o superior al 65%» es
  # AtLeast65, así que el grado exactamente del 65 % ya da derecho a los 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Grade_None_No_Deduction:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Grade_None_No_Deduction:
  # grado inferior al 33 % (None): tampoco llega al 65 % del art. 17.1. 0,00.
  definition result.spouse_or_partner_disability_level equals None
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Spouse_Is_Individual_Filer:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Spouse_Is_Individual_Filer:
  # El art. 17.1 exige un cónyuge o pareja «que no sea declarante por tributación
  # individual del impuesto en el ejercicio». Con grado del 65 % y bases de
  # 10.000,00, el único requisito que falla es este: 0,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Spouse_Filer_At_Base_Limit:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Spouse_Filer_At_Base_Limit:
  # El requisito del declarante individual no admite compensación con las bases:
  # con la suma exactamente en el umbral (25.000,00) y grado del 65 %, el cónyuge
  # declarante sigue anulando la deducción. 0,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

## 10. Art. 17 — la cuantía es fija: bases a cero y bases mínimas

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Zero_Bases_Full_Amount:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Zero_Bases_Full_Amount:
  # $0 del art. 17.1: cuantía legal fija, no porcentaje. Bases a cero, cumple el
  # art. 17.2 y la deducción íntegra: 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_One_Cent_Bases_Full_Amount:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_One_Cent_Bases_Full_Amount:
  # $0,01 del art. 17.1: el otro extremo inferior. La suma 0,01 <= 25.000,00 y la
  # cuantía no se prorratea: 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```

## 11. `negative_money` — bases imponibles negativas

La clase declarada por el ticket se prueba con importes negativos literales en las bases. La
aritmética es la del art. 16.2 y la del art. 17.2: la suma entra con su signo y el derecho se decide
solo por ella; la deducción, que es una minoración en cuota, se acota en `$0` y nunca es negativa
(ADR 003 §4.1), pero con una cuantía fija el suelo no llega a activarse.

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Negative_Base_Sum_At_Limit:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Negative_Base_Sum_At_Limit:
  # negative_money: general -10.000,00 + ahorro 35.000,00 = 25.000,00 <=
  # 25.000,00. La base negativa compensa y el umbral se toca exactamente: 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $35,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Negative_Base_Sum_Over_Limit:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Negative_Base_Sum_Over_Limit:
  # negative_money, u + 0,01: -10.000,00 + 35.000,01 = 25.000,01 > 25.000,00. El
  # céntimo se cuenta igual con una base negativa: 0,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $35,000.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art16_Both_Bases_Negative_Full_Amount:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Oracle_Art16_Both_Bases_Negative_Full_Amount:
  # negative_money: -1.000,00 + -2.000,00 = -3.000,00 <= 25.000,00, así que el
  # art. 16.2 se cumple y la cuantía es la del art. 16.1: 150,00. Un resultado
  # negativo de la base no reduce ni anula la deducción (ADR 003 §4.1 y §4.4).
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Negative_Base_Sum_At_Limit:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Negative_Base_Sum_At_Limit:
  # negative_money: -10.000,00 + 35.000,00 = 25.000,00 <= 25.000,00. Cumple el
  # art. 17.2 con el resto de requisitos del 17.1: 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $35,000.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Negative_Base_Sum_Over_Limit:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Negative_Base_Sum_Over_Limit:
  # negative_money, u + 0,01: -10.000,00 + 35.000,01 = 25.000,01 > 25.000,00.
  # 0,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $35,000.01
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_Both_Bases_Negative_Full_Amount:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_Both_Bases_Negative_Full_Amount:
  # negative_money: -1.000,00 + -2.000,00 = -3.000,00 <= 25.000,00. La deducción
  # es la cuantía fija del art. 17.1, nunca un importe negativo: 100,00.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```

## 12. Art. 17.3 — la incompatibilidad es del llamador, no de los scopes

El art. 17.3 no crea una excepción dentro de ninguno de los dos scopes: ningún scope recibe la
deducción del otro, de modo que la prelación la aplica el llamador entregando `$0` en la que no
corresponda (ADR 004 §2 y la entrada `incompatibilities` del fragmento de Andalucía para el art.
17.3, con `chooser: contribuyente`). La prelación del texto es asimétrica —cede la del art. 17
cuando se ha aplicado la del art. 16, y no al contrario— y esa dirección también es del llamador. El
caso fija el contrato de los dos scopes: con las mismas bases y los dos grados suficientes, cada uno
devuelve su importe legal completo (150,00 y 100,00) a la vez y el módulo no elige ni silencia nada.
Un `Conflict` o un cero en cualquiera de los dos sería una lectura del art. 17.3 dentro de un scope
que la interfaz congelada no permite.

```catala
#[test]
declaration scope Test_W2AN07_Oracle_Art17_3_Both_Deductions_Computed:
  output taxpayer scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
  output spouse scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Oracle_Art17_3_Both_Deductions_Computed:
  # Art. 17.3: las dos deducciones se calculan por separado. Suma de bases
  # 20.000,00 + 5.000,00 = 25.000,00 (umbral individual exacto de los dos
  # apartados 2), grado del contribuyente del 33 % o más (art. 16.1) y grado del
  # cónyuge del 65 % con cónyuge no declarante (art. 17.1): 150,00 y 100,00.
  definition taxpayer.taxpayer_disability_level equals AtLeast65
  definition taxpayer.general_tax_base equals $20,000.00
  definition taxpayer.savings_tax_base equals $5,000.00
  definition taxpayer.filing_mode equals Individual
  definition spouse.spouse_or_partner_disability_level equals AtLeast65
  definition spouse.spouse_or_partner_files_individual_return equals false
  definition spouse.general_tax_base equals $20,000.00
  definition spouse.savings_tax_base equals $5,000.00
  definition spouse.filing_mode equals Individual
  assertion taxpayer.taxpayer_disability_deduction = $150.00
  assertion spouse.spouse_disability_deduction = $100.00
```

## 13. Lo que este ticket no prueba, y por qué

1. **Escala autonómica y columna «Cuota íntegra».** Los arts. 16 y 17 son cuantías fijas que se
   restan de la cuota íntegra autonómica (art. 77.1.b LIRPF): el ticket no contiene ninguna escala,
   así que no hay tramos que probar en sus límites ni columna del BOE que cerrar. Esa comprobación es
   del ticket de la escala de Andalucía (`test_andalucia_scale_oracle.catala_en.md`). Tampoco hay
   topes que agoten ni prorrateos que dividan.
2. **`zero_divisor`.** El ticket declara `zero_divisor_fields` vacío y ninguno de los dos apartados
   divide: no hay divisor que llevar a cero. Aun así, las bases se prueban en `$0.00` y `$0.01` (§6 y
   §10) y la suma de bases a cero (§5).
3. **`empty_and_singleton_list` y `boundary_dates`.** No se declaran y no hay entrada de tipo lista ni
   de tipo `date` en los dos scopes: las cuatro entradas son un grado de discapacidad, un booleano,
   dos importes y una modalidad de tributación.
4. **La cuantía de 150 euros se cobra una sola vez, también en tributación conjunta.** El art. 16.1
   no la duplica ni la reparte entre los miembros de la unidad familiar y el art. 17.1 tampoco: en
   los casos de la conjunta (§4 y §8) el importe esperado es el mismo que en la individual.
5. **Art. 17.3** se documenta en §12 y su encaje en el cierre (la suma del art. 77.1.b) es del
   llamador: este fichero no puede probar que el cierre no sume las dos deducciones incompatibles.
