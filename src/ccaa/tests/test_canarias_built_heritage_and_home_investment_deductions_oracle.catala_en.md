> Using Canarias_built_heritage_and_home_investment_deductions

# Tests (Oracle) — W2-CA-06 Deducciones del inmueble: restauración de bienes de interés cultural e inversión en vivienda habitual

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículo 6 (líneas 219-225), artículo 14 (líneas
487-511) y artículo 14 quater (líneas 573-577). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/canarias.json`, con huella
`d683696a94b72ce592a5f029218a6cee0d1f91380bed71a38894e2ffce34fe9a`.

## 0. Texto de los artículos (cita literal)

**Artículo 6. Deducción por cantidades destinadas a restauración, rehabilitación o reparación.**

Los contribuyentes podrán deducirse el 10 por 100 de las cantidades destinadas por los titulares de bienes inmuebles ubicados en el territorio de la Comunidad Autónoma de Canarias a la restauración, rehabilitación o reparación de los mismos, con el límite del 10 por 100 de la cuota íntegra autonómica, y siempre que concurran las siguientes condiciones:

a) Que los citados bienes estén inscritos en el Registro Canario de Bienes de Interés Cultural o afectados por la declaración de Bien de Interés Cultural, siendo necesario, en este caso, que los inmuebles reúnan las condiciones que reglamentariamente se determinen.

b) Que las obras de restauración, rehabilitación o reparación hayan sido autorizadas por el órgano competente de la Comunidad Autónoma o, en su caso, por el cabildo insular o ayuntamiento correspondiente.

**Artículo 14. Deducción por inversión en vivienda habitual.**

Sin perjuicio de la aplicación en el tramo autonómico de la deducción por inversión en vivienda habitual contemplada en la normativa estatal del impuesto sobre la renta de las personas físicas, se establece una deducción por las cantidades satisfechas en el periodo impositivo por la adquisición de la vivienda que constituya o vaya a constituir la residencia habitual del contribuyente, en los mismos términos y siempre que concurran los mismos requisitos exigidos en el artículo 68.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, según redacción vigente el 1 de enero de 2012.

El porcentaje de deducción aplicable será el que corresponda de los siguientes:

– Si la renta es inferior a 26.035 euros: el 5%.

– Si la renta es igual o superior a 26.035 euros e inferior a 46.455 euros: el 3,5%.

Los citados porcentajes serán del 5,5% y del 4%, respectivamente, si el contribuyente es menor de 40 años.

La base máxima de esta deducción será de 6.000 euros anuales.

**Artículo 14 quater. Límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter.**

El importe de las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter del presente texto refundido no podrá superar el 15 por 100 de la cuota íntegra autonómica.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo redondeo por magnitud legal** (ADR 003 §3.c.1 y §3.d): cada importe se arrastra en
   `decimal` y se convierte a `money` una sola vez. Los dos topes del ticket son distintos y no se
   confunden:
   - **Art. 6: los dos topes son porcentajes de cuota íntegra.** La deducción es
     `min(10 % × cantidades; 10 % × cuota íntegra autonómica)` y el tope se aplica **después** del
     producto, porque lo que la ley acota es el importe de la deducción frente a un porcentaje de la
     cuota (§2 y §4). No hay base acotada en el art. 6.
   - **Art. 14: el tope es una base** («La base máxima de esta deducción será de 6.000 euros
     anuales»), así que se aplica **antes** del producto: `tipo × min(cantidades; 6.000,00)` (§3,
     §9). Acotar el producto en 6.000 euros daría 360,00 € y no es lo que dice el texto.
2. **Suelo en `$0` de cada deducción** (ADR 003 §4.1, regla de las deducciones de la Oleada 2): si
   una entrada fuera de dominio (cantidades negativas, cuota íntegra negativa) diera un importe
   negativo, la salida es `$0.00` (§4.11, §4.12, §10.4 y §10.5). El suelo se aplica **después** del
   tope: un tope negativo sobre una deducción positiva no puede devolver un importe negativo.
3. **Desigualdades** (ADR 003 §1.1 y §1.2):
   - «inferior a 26.035 euros» → `< $26,035.00`: **26.034,99 €** aplica el 5 % y **26.035,00 €** ya
     no (§5.1 y §5.2).
   - «igual o superior a 26.035 euros e inferior a 46.455 euros» → `>= $26,035.00 and < $46,455.00`:
     **26.035,00 €** entra en el 3,5 %, **46.454,99 €** sigue dentro y **46.455,00 €** queda fuera
     (§5, §6 y §7).
   - «la renta es igual o superior a 46.455 euros» no tiene tramo propio: por encima del segundo
     umbral **no hay porcentaje** y la deducción es `$0.00` (§6.2 y §7.5).
   - **«menor de 40 años» → `completed_age < 40`** (ADR 003 §1.3, fila «menor de N años»): **39 años
     cumplidos sí y 40 no** (§8.1 y §8.2).
4. **La renta de la tabla es la base imponible del contribuyente**: base imponible general **más**
   base imponible del ahorro (convención «Concepto de renta (art. 17)» del backlog y comentario de
   la `catala-metadata`). Los casos de §5 a §7 parten la base en dos importes para probar que lo que
   se compara es **la suma**: 20.000,00 + 6.035,00 = 26.035,00 (§5.4) frente a 20.000,00 +
   6.034,99 = 26.034,99 (§5.5), y 40.000,00 + 6.455,00 = 46.455,00 (§6.4).
5. **«La base máxima de esta deducción será de 6.000 euros anuales» es una base, no un importe de
   deducción** (§1.1). La discriminación está en §9.4 a §9.7: 7.000,00 de cantidades dan 300,00 con
   el 5 % (y darían 350,00 sin tope), 330,00 con el 5,5 % (385,00 sin tope), 210,00 con el 3,5 %
   (245,00 sin tope) y 240,00 con el 4 % (280,00 sin tope).
6. **Condiciones del art. 6: son precondiciones del llamador.** Las letras a) y b) del art. 6
   (inscripción en el Registro Canario de Bienes de Interés Cultural o declaración de BIC, y
   autorización de las obras por el órgano competente) no llegan como campos al *scope* congelado:
   el contrato recibe solo `restoration_expenses` y `regional_gross_tax`, y el llamador entrega las
   cantidades de los bienes que cumplen a) y b) (ADR 003 §4.2 y §4.4, nota 3 del backlog). Por eso
   no hay `label` ni `exception` que probar en el art. 6: no hay cadena de excepciones legal, sino
   un requisito de admisión previo.
7. **Cadena del art. 14: el tipo del menor de 40 años prevalece sobre el tipo general del mismo
   tramo.** «Los citados porcentajes serán del 5,5% y del 4%, respectivamente, si el contribuyente
   es menor de 40 años» sustituye el 5 % y el 3,5 % **tramo a tramo**, en el mismo orden en que los
   nombra el párrafo anterior: 5,5 % donde el general dice 5 % y 4 % donde dice 3,5 %. Se prueba con
   las dos fronteras de renta en §7 (5,5 % hasta 26.034,99 y 4 % desde 26.035,00) y con la frontera
   de edad en §8 (39 años → 330,00 y 40 años → 300,00 sobre la misma base de 20.000,00). El último
   escalón de la cadena es la falta de tramo por encima de 46.455,00, que devuelve `$0.00` tanto con
   39 como con 45 años (§7.5 y §6.2).
8. **El límite conjunto del 15 % del art. 14 quater no se prueba aquí.** El backlog lo declara en
   `global_caps` y lo implementa `CanariasHousingDeductionsCap` de `W2-CA-07`
   (`Canarias_home_works_deductions`), que recibe los cuatro importes ya calculados, y el reparto a
   prorrata del exceso lo fija el ADR 006 §4. La `catala-metadata` congelada de este ticket no
   declara ese input ni esa salida, así que un caso con la suma del bloque por encima del 15 % no
   tendría dónde asertarse (§12).
9. **La incompatibilidad del art. 14 bis.6 tampoco se prueba aquí.** El backlog la declara en
   `incompatibilities` con `chooser: contribuyente`: las tres deducciones se publican con su importe
   y el llamador entrega `$0` en las que no aplique sobre las mismas cantidades (ADR 004 §2). Los dos
   *scopes* de este ticket no reciben ningún booleano de incompatibilidad (§12).

## 2. Art. 6 — cálculo a mano del tope del 10 % de la cuota íntegra

Deducción = `min(0,10 × cantidades; 0,10 × cuota íntegra autonómica)`, nunca por debajo de `$0`.

| Cantidades | Cuota íntegra | 10 % de las cantidades | 10 % de la cuota | Esperado | Caso |
| ---: | ---: | ---: | ---: | ---: | :--- |
| `$0.00` | 100.000,00 | 0,0000 | 10.000,0000 | `$0.00` | §4.1 |
| `$0.01` | 100.000,00 | 0,0010 → 0,00 | 10.000,0000 | `$0.00` | §4.2 |
| 10.000,00 | 400.000,00 | 1.000,0000 | 40.000,0000 | `$1,000.00` | §4.3 |
| 1.234,56 | 400.000,00 | 123,4560 → 123,46 | 40.000,0000 | `$123.46` | §4.4 |
| 9.000,00 | 9.000,00 | 900,0000 | 900,0000 | `$900.00` | §4.5 |
| 9.000,00 | 8.999,94 | 900,0000 | 899,9940 → 899,99 | `$899.99` | §4.6 |
| 9.000,00 | 9.000,06 | 900,0000 | 900,0060 → 900,01 | `$900.00` | §4.7 |
| 50.000,00 | 20.000,00 | 5.000,0000 | 2.000,0000 | `$2,000.00` | §4.8 |
| 20.000,00 | 12.345,67 | 2.000,0000 | 1.234,5670 → 1.234,57 | `$1,234.57` | §4.9 |
| 10.000,00 | 0,00 | 1.000,0000 | 0,0000 | `$0.00` | §4.10 |
| −5.000,00 | 100.000,00 | −500,0000 | 10.000,0000 | `$0.00` | §4.11 |
| 10.000,00 | −40.000,00 | 1.000,0000 | −4.000,0000 | `$0.00` | §4.12 |

Las tres filas del tope alrededor de 900,00 (u − 0,01 en la cuota, u y u + 0,01) son las que prueban
que el tope se mide en la cuota íntegra y no en las cantidades, y que el límite exactamente igual no
recorta: 9.000,00 de cuota y 9.000,00 de cantidades dan las dos 900,00.

## 3. Art. 14 — cálculo a mano de los tipos y de la base máxima

Deducción = `tipo × min(cantidades; 6.000,00)`, nunca por debajo de `$0`.

Con la base acotada en **6.000,00**, los cuatro tipos dan:

| Renta (general + ahorro) | Edad cumplida | Tipo | 6.000,00 × tipo | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| < 26.035,00 | ≥ 40 | 5 % | 300,0000 | `$300.00` |
| ≥ 26.035,00 y < 46.455,00 | ≥ 40 | 3,5 % | 210,0000 | `$210.00` |
| < 26.035,00 | < 40 | 5,5 % | 330,0000 | `$330.00` |
| ≥ 26.035,00 y < 46.455,00 | < 40 | 4 % | 240,0000 | `$240.00` |
| ≥ 46.455,00 | cualquiera | sin tramo | 0,0000 | `$0.00` |

Fronteras de la renta, con las dos edades (los valores esperados de §5 a §7):

| Renta | Tipo con 45 años | Esperado | Tipo con 30 años | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 26.034,99 | 5 % | `$300.00` | 5,5 % | `$330.00` |
| 26.035,00 | 3,5 % | `$210.00` | 4 % | `$240.00` |
| 26.035,01 | 3,5 % | `$210.00` | 4 % | `$240.00` |
| 46.454,99 | 3,5 % | `$210.00` | 4 % | `$240.00` |
| 46.455,00 | sin tramo | `$0.00` | sin tramo | `$0.00` |
| 46.455,01 | sin tramo | `$0.00` | sin tramo | `$0.00` |

Frontera de la edad, con renta 20.000,00 (tramo del 5 %) y con renta 30.000,00 (tramo del 3,5 %):

| Edad | Tipo (renta 20.000,00) | Esperado | Tipo (renta 30.000,00) | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 5,5 % | `$330.00` | 4 % | `$240.00` |
| 39 | 5,5 % | `$330.00` | 4 % | `$240.00` |
| 40 | 5 % | `$300.00` | 3,5 % | `$210.00` |
| 41 | 5 % | `$300.00` | 3,5 % | `$210.00` |

## 4. Art. 6 — tope del 10 % de la cuota, suelo y fronteras

```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Zero_Expenses_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Zero_Expenses_0_00:
  # $0 de cantidades: 0,10 × 0,00 = 0,00, y el tope es 0,10 × 100.000,00 = 10.000,00.
  definition result.restoration_expenses equals $0.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.built_heritage_restoration_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_One_Cent_Expenses_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_One_Cent_Expenses_0_00:
  # El escalón inferior al céntimo: 0,10 × 0,01 = 0,001 → 0,00. El tope (10.000,00) no interviene.
  definition result.restoration_expenses equals $0.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.built_heritage_restoration_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Ordinary_1000_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Ordinary_1000_00:
  # 0,10 × 10.000,00 = 1.000,00; tope 0,10 × 400.000,00 = 40.000,00, que no muerde.
  definition result.restoration_expenses equals $10,000.00
  definition result.regional_gross_tax equals $400,000.00
  assertion result.built_heritage_restoration_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Rounded_Cents_123_46:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Rounded_Cents_123_46:
  # 0,10 × 1.234,56 = 123,456 → 123,46: el único redondeo de la magnitud, al céntimo más cercano.
  definition result.restoration_expenses equals $1,234.56
  definition result.regional_gross_tax equals $400,000.00
  assertion result.built_heritage_restoration_deduction = $123.46
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Limit_Equal_900_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Limit_Equal_900_00:
  # u del tope: 0,10 × 9.000,00 = 900,00 por los dos lados. El límite exactamente igual se aplica.
  definition result.restoration_expenses equals $9,000.00
  definition result.regional_gross_tax equals $9,000.00
  assertion result.built_heritage_restoration_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Limit_Lower_By_Cents_899_99:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Limit_Lower_By_Cents_899_99:
  # u − 0,01 de la cuota: 0,10 × 8.999,94 = 899,994 → 899,99, por debajo de 900,00, luego muerde.
  definition result.restoration_expenses equals $9,000.00
  definition result.regional_gross_tax equals $8,999.94
  assertion result.built_heritage_restoration_deduction = $899.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Limit_Higher_By_Cents_900_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Limit_Higher_By_Cents_900_00:
  # u + 0,06 de la cuota: 0,10 × 9.000,06 = 900,006 → 900,01, un céntimo por encima de 900,00.
  definition result.restoration_expenses equals $9,000.00
  definition result.regional_gross_tax equals $9,000.06
  assertion result.built_heritage_restoration_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Limit_Bites_2000_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Limit_Bites_2000_00:
  # 0,10 × 50.000,00 = 5.000,00 sin tope; tope 0,10 × 20.000,00 = 2.000,00 → 2.000,00.
  definition result.restoration_expenses equals $50,000.00
  definition result.regional_gross_tax equals $20,000.00
  assertion result.built_heritage_restoration_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Limit_Rounded_1234_57:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Limit_Rounded_1234_57:
  # 0,10 × 12.345,67 = 1.234,567 → 1.234,57: el tope también se redondea al céntimo.
  definition result.restoration_expenses equals $20,000.00
  definition result.regional_gross_tax equals $12,345.67
  assertion result.built_heritage_restoration_deduction = $1,234.57
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Zero_Gross_Tax_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Zero_Gross_Tax_0_00:
  # Cuota íntegra cero: el tope es 0,10 × 0,00 = 0,00 y la deducción queda en $0.
  definition result.restoration_expenses equals $10,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.built_heritage_restoration_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Negative_Expenses_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Negative_Expenses_0_00:
  # Cantidades negativas: 0,10 × (−5.000,00) = −500,00 → el suelo de $0 (ADR 003 §4.1).
  definition result.restoration_expenses equals -$5,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.built_heritage_restoration_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Restoration_Negative_Gross_Tax_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_Oracle_Canarias_Restoration_Negative_Gross_Tax_0_00:
  # Cuota íntegra negativa: el tope es −4.000,00 y el mínimo con 1.000,00 es negativo → suelo de $0.
  definition result.restoration_expenses equals $10,000.00
  definition result.regional_gross_tax equals -$40,000.00
  assertion result.built_heritage_restoration_deduction = $0.00
```

## 5. Art. 14 — frontera de los 26.035,00 € con contribuyente de 45 años

Los tres primeros casos dan la renta como un solo importe, para que la frontera se lea en el céntimo;
los dos últimos la parten entre base imponible general y base imponible del ahorro, para probar que lo
que se compara es **la suma**. En los cinco, las cantidades satisfechas son 6.000,00 (la base máxima
exacta), de modo que el resultado depende solo del tipo.

```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_26034_99_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_26034_99_300_00:
  # u − 0,01: renta 26.034,99 < 26.035,00 → 5 %; 0,05 × 6.000,00 = 300,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $26,034.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_26035_00_210_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_26035_00_210_00:
  # u exacta: 26.035,00, «igual o superior» → 3,5 %; 0,035 × 6.000,00 = 210,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $26,035.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $210.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_26035_01_210_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_26035_01_210_00:
  # u + 0,01: 26.035,01 sigue en el tramo del 3,5 %; 0,035 × 6.000,00 = 210,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $26,035.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $210.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Split_26035_00_210_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Split_26035_00_210_00:
  # La renta es la suma: 20.000,00 + 6.035,00 = 26.035,00 → 3,5 %; 0,035 × 6.000,00 = 210,00.
  # Ninguna de las dos partes llega por sí sola al umbral, así que un módulo que comparase solo una
  # de ellas daría 300,00 (5 %) en lugar de 210,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,035.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $210.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Split_26034_99_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Split_26034_99_300_00:
  # Un céntimo por debajo de la suma: 20.000,00 + 6.034,99 = 26.034,99 → 5 %; 300,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,034.99
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```

## 6. Art. 14 — frontera de los 46.455,00 € con contribuyente de 45 años

```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_46454_99_210_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_46454_99_210_00:
  # u − 0,01: 46.454,99 < 46.455,00 → 3,5 %; 0,035 × 6.000,00 = 210,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $210.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_46455_00_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_46455_00_0_00:
  # u exacta: 46.455,00 no es «inferior a 46.455» ni entra en el primer tramo → sin porcentaje → $0.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_46455_01_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_46455_01_0_00:
  # u + 0,01: 46.455,01 tampoco tiene tramo → $0.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Split_46455_00_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Split_46455_00_0_00:
  # La suma es la que cuenta: 40.000,00 + 6.455,00 = 46.455,00 → sin tramo → $0. Comparar solo la
  # base general (40.000,00) daría 210,00 (3,5 %).
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```

## 7. Art. 14 — las mismas dos fronteras con contribuyente menor de 40 años

```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_26034_99_330_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_26034_99_330_00:
  # 30 años y renta 26.034,99 → 5,5 %; 0,055 × 6.000,00 = 330,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $26,034.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $330.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_26035_00_240_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_26035_00_240_00:
  # 30 años y renta 26.035,00 exactos → 4 %; 0,04 × 6.000,00 = 240,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $26,035.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $240.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_26035_01_240_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_26035_01_240_00:
  # 30 años y renta 26.035,01 → 4 %; 0,04 × 6.000,00 = 240,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $26,035.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $240.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_46454_99_240_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_46454_99_240_00:
  # 30 años y renta 46.454,99 → 4 %; 0,04 × 6.000,00 = 240,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $240.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_46455_00_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_46455_00_0_00:
  # 30 años y renta 46.455,00: el 4 % sustituye al 3,5 % del mismo tramo, pero por encima de
  # 46.455,00 no hay tramo que sustituir → $0.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_46455_01_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_46455_01_0_00:
  # 30 años y renta 46.455,01 → sin tramo → $0.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $0.00
```

## 8. Art. 14 — frontera de los 40 años («menor de 40 años»)

```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Age_39_Young_Rate_330_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Age_39_Young_Rate_330_00:
  # 39 años cumplidos = «menor de 40» → 5,5 %; 0,055 × 6.000,00 = 330,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $330.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Age_40_General_Rate_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Age_40_General_Rate_300_00:
  # 40 años cumplidos ya no es menor de 40 → 5 %; 0,05 × 6.000,00 = 300,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Age_41_General_Rate_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Age_41_General_Rate_300_00:
  # 41 años → 5 %; 0,05 × 6.000,00 = 300,00 (el escalón por encima de la frontera).
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 41
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Age_39_Second_Bracket_240_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Age_39_Second_Bracket_240_00:
  # 39 años, renta 30.000,00 (segundo tramo) → 4 %; 0,04 × 6.000,00 = 240,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $240.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Age_40_Second_Bracket_210_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Age_40_Second_Bracket_210_00:
  # 40 años, renta 30.000,00 → 3,5 %; 0,035 × 6.000,00 = 210,00. La frontera de edad mueve el
  # tipo de los dos tramos, no solo del primero.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_investment_deduction = $210.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Age_0_Young_Rate_330_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Age_0_Young_Rate_330_00:
  # 0 años cumplidos también es «menor de 40» → 5,5 %; 0,055 × 6.000,00 = 330,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 0
  assertion result.primary_residence_investment_deduction = $330.00
```

## 9. Art. 14 — base máxima de 6.000,00 € anuales

```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Base_5999_99_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Base_5999_99_300_00:
  # u − 0,01 de la base máxima: 0,05 × 5.999,99 = 299,9995 → 300,00.
  definition result.investment_amount equals $5,999.99
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Base_6000_00_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Base_6000_00_300_00:
  # u de la base máxima: 0,05 × 6.000,00 = 300,00 exactos.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Base_6000_01_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Base_6000_01_300_00:
  # u + 0,01: la base se acota en 6.000,00 y 0,05 × 6.000,00 = 300,00.
  definition result.investment_amount equals $6,000.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Base_Caps_Five_Percent_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Base_Caps_Five_Percent_300_00:
  # 0,05 × 7.000,00 = 350,00 sin tope; con la base acotada en 6.000,00 → 300,00. Es el caso que
  # discrimina si el tope es la base (art. 14) o el importe de la deducción.
  definition result.investment_amount equals $7,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Base_Caps_Young_Five_330_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Base_Caps_Young_Five_330_00:
  # 0,055 × 7.000,00 = 385,00 sin tope; acotada la base → 0,055 × 6.000,00 = 330,00.
  definition result.investment_amount equals $7,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $330.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Base_Caps_Three_Half_210_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Base_Caps_Three_Half_210_00:
  # 0,035 × 7.000,00 = 245,00 sin tope; acotada la base → 0,035 × 6.000,00 = 210,00.
  definition result.investment_amount equals $7,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $210.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Base_Caps_Young_Four_240_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Base_Caps_Young_Four_240_00:
  # 0,04 × 7.000,00 = 280,00 sin tope; acotada la base → 0,04 × 6.000,00 = 240,00.
  definition result.investment_amount equals $7,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $240.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Below_Base_250_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Below_Base_250_00:
  # Por debajo de la base máxima: 0,05 × 5.000,00 = 250,00.
  definition result.investment_amount equals $5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Rounded_61_73:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Rounded_61_73:
  # 0,05 × 1.234,56 = 61,728 → 61,73: un solo redondeo, al céntimo más cercano.
  definition result.investment_amount equals $1,234.56
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $61.73
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_Rounded_67_90:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_Rounded_67_90:
  # 0,055 × 1.234,56 = 67,9008 → 67,90.
  definition result.investment_amount equals $1,234.56
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $67.90
```

## 10. Art. 14 — `$0`, importes negativos y bases imponibles negativas

```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Zero_Amount_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Zero_Amount_0_00:
  # Cantidades satisfechas nulas: 0,05 × 0,00 = 0,00.
  definition result.investment_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_One_Cent_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_One_Cent_0_00:
  # El primer céntimo: 0,05 × 0,01 = 0,0005 → 0,00.
  definition result.investment_amount equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_One_Cent_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_One_Cent_0_00:
  # El primer céntimo con el 4 %: 0,04 × 0,01 = 0,0004 → 0,00.
  definition result.investment_amount equals $0.01
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Negative_Amount_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Negative_Amount_0_00:
  # Cantidades negativas: 0,05 × (−1.000,00) = −50,00 → suelo de $0 (ADR 003 §4.1).
  definition result.investment_amount equals -$1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_Negative_Amount_0_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_Negative_Amount_0_00:
  # Cantidades negativas con el 4 %: 0,04 × (−2.000,00) = −80,00 → suelo de $0.
  definition result.investment_amount equals -$2,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Zero_Bases_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Zero_Bases_300_00:
  # Base imponible cero: 0,00 < 26.035,00 → 5 %; 0,05 × 6.000,00 = 300,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Zero_Savings_Base_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Zero_Savings_Base_300_00:
  # Base del ahorro a cero: 20.000,00 + 0,00 = 20.000,00 → 5 %; 0,05 × 6.000,00 = 300,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Negative_General_Base_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Negative_General_Base_300_00:
  # Base general negativa: −20.000,00 + 0,00 = −20.000,00, que es «inferior a 26.035 euros» → 5 %;
  # la base de la deducción no es la renta, así que 0,05 × 6.000,00 = 300,00 y no se acota en $0
  # más que al final (la deducción es positiva).
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Young_Investment_Negative_Bases_330_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Young_Investment_Negative_Bases_330_00:
  # Las dos bases negativas: −3.000,00 + (−4.000,00) = −7.000,00 < 26.035,00 → 5,5 % con 30 años;
  # 0,055 × 6.000,00 = 330,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals -$3,000.00
  definition result.savings_tax_base equals -$4,000.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_investment_deduction = $330.00
```

## 11. Fechas de devengo y la frontera de los 40 años en el año de vencimiento

El devengo del IRPF es el 31 de diciembre, así que la fecha que decide la edad del art. 14 es un fin
de año, `|2026-12-31|`; cuando el contribuyente nació un 29 de febrero, el aniversario se recorta al
último día de febrero y en un año bisiesto ese día es `|2024-02-29|` (ADR 003 §2.2 y §2.4). El
contrato congelado **no recibe la fecha**: recibe `taxpayer_completed_age` como `integer` ya
computado, de modo que la clase `boundary_dates` de este ticket se cubre documentalmente y la
frontera que sí se prueba es la de los 40 años cumplidos. El caso de este apartado es el mismo
umbral con el devengo nombrado en el comentario.

```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Age_At_Devengo_39_330_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Age_At_Devengo_39_330_00:
  # Devengo a |2026-12-31| (fin de año) y, en un bisiesto, el 29 de febrero |2024-02-29|: 39 años
  # cumplidos a esa fecha → «menor de 40» → 5,5 %; 0,055 × 6.000,00 = 330,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $330.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_Investment_Age_At_Devengo_40_300_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Canarias_Investment_Age_At_Devengo_40_300_00:
  # El mismo devengo |2026-12-31| con 40 años cumplidos: ya no es menor de 40 → 5 %; 300,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_investment_deduction = $300.00
```

## 12. Cobertura declarada y cobertura no aplicable

- **Umbrales del backlog probados**: `$26,035.00` (§5.1 a §5.5 y §7.1 a §7.3), `$46,455.00`
  (§6.1 a §6.4 y §7.4 a §7.6), `$6,000.00` (§9.1, §9.2, §9.3), **10 %** (§2 y §4, los dos topes del
  art. 6), **5 %** (§5.1, §5.5, §8.2, §8.3, §9.2 y §10.6), **3,5 %** (§5.2 a §5.4, §6.1 y §8.5),
  **5,5 %** (§7.1, §8.1, §8.6 y §11), **4 %** (§7.2 a §7.4 y §8.4) y **40 años** (§8.1 a §8.5 y §11).
- **`negative_money`**: importe negativo literal en las cantidades del art. 6 (§4.11), en la cuota
  íntegra autonómica (§4.12), en las cantidades satisfechas del art. 14 (§10.4 y §10.5) y en las dos
  bases imponibles (§10.8 y §10.9).
- **`boundary_dates`**: devengo de fin de año y 29 de febrero bisiesto en §11. La `catala-metadata`
  congelada no declara ninguna entrada de tipo `date` (la edad llega como `integer` ya computado), así
  que la frontera de fechas se documenta y la que se prueba con valores es la de los 40 años
  cumplidos (§8 y §11, duda abierta en el cierre JSON).
- **`empty_and_singleton_list`**: no se prueba. Ninguno de los dos *scopes* recibe una lista (dos
  importes en el art. 6; tres importes y un entero en el art. 14), así que la clase no está en las
  `edge_classes` del ticket y no hay recorrido que acotar.
- **`zero_divisor`**: no se prueba. `zero_divisor_fields` está vacío en el backlog y ninguno de los
  dos *scopes* divide: el art. 6 multiplica por 0,10 y el art. 14 por un tipo fijo. Las bases
  imponibles a `$0` de §10.6 y §10.7 se prueban igualmente porque son sumandos de una comparación,
  no denominadores.
- **Escala autonómica y columna «Cuota íntegra»**: no aplica a este ticket. Ninguno de los dos
  artículos contiene tramos de escala; la tabla del art. 14 es una tabla de porcentajes sobre la
  renta y su último escalón no tiene cuota íntegra que comprobar. La comprobación límite a límite de
  la escala canaria es de `W2-CA-01` (`src/ccaa/tests/test_canarias_scale_oracle.catala_en.md`). La
  cuota íntegra autonómica del art. 6 llega ya calculada en `regional_gross_tax`.
- **Límite conjunto del art. 14 quater (15 %)**: no se prueba aquí. Lo implementa
  `CanariasHousingDeductionsCap` de `W2-CA-07` con los cuatro importes ya calculados y el reparto a
  prorrata del ADR 006 §4; este ticket no declara ese input ni esa salida (§1.8).
- **Incompatibilidad del art. 14 bis.6**: no se prueba aquí. La resuelve el llamador entregando `$0`
  en las deducciones que no aplique sobre las mismas cantidades (ADR 004 §2), y ninguno de los dos
  *scopes* recibe un booleano de incompatibilidad (§1.9).
