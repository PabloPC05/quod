> Using CastileLaMancha_housing_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CM-09 Deducciones por intereses de la primera vivienda, adquisición o rehabilitación en zonas rurales y ahorro-inversión para la primera vivienda (arts. 12, 12 ter y 12 octies)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket.

Norma fijada: `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (BOE-A-2014-1368, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), artículos **12** (líneas 447-454), **12 ter** (líneas
485-518) y **12 octies** (líneas 611-642). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/castilla_la_mancha.json`, con huella
`c30e13fcfc9cd259512ae677697432965ea18a5fd81af1ec2c526be73e679b81`.

## 0. Texto de los artículos (cita literal)

### Artículo 12

```text
###### Artículo 12. Deducción por los gastos en intereses por la financiación ajena de la adquisición de primera vivienda habitual por menores de 40 años.

Los contribuyentes menores de 40 años podrán deducirse de la cuota íntegra autonómica las cantidades satisfechas durante el período impositivo en concepto de intereses por la financiación ajena concertada para la adquisición de la primera vivienda habitual, siempre que el préstamo o crédito sea a interés variable, con los siguientes límites:

a) 150 euros, para los contribuyentes cuya suma de la base imponible general y de la base imponible del ahorro del periodo impositivo no sea superior a 12.500 euros en tributación individual o a 25.000 euros en tributación conjunta.

b) 100 euros, para los contribuyentes cuya suma de la base imponible general y de la base imponible del ahorro del periodo impositivo no sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.

```

### Artículo 12 ter

```text
###### Artículo 12 ter. Deducción por adquisición o rehabilitación de la vivienda habitual en zonas rurales.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades que durante el período impositivo satisfagan por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, siempre que se cumplan, simultáneamente, los siguientes requisitos:

a) Que la vivienda esté situada en alguno de los municipios incluidos en las zonas a que se refiere el artículo 12 de la Ley 2/2021, de 7 de mayo, de Medidas Económicas, Sociales y Tributarias frente a la Despoblación y para el Desarrollo del Medio Rural en Castilla-La Mancha, y que la población del mismo sea inferior a 5.000 habitantes.

b) Que la adquisición o rehabilitación de la vivienda se haya producido a partir del 1 de enero de 2021.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de Medidas de Reforma Económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

La base máxima total de la deducción será de 180.000 euros, o el importe de adquisición o rehabilitación de la vivienda que da origen a la deducción si este fuera menor, minorado por los importes recibidos de la Junta de Comunidades de Castilla-La Mancha en concepto de subvenciones por la adquisición o rehabilitación de la vivienda. A su vez, la base máxima a aplicar en cada ejercicio será de 12.000 euros.

3\. Cuando se adquiera una vivienda habitual habiendo disfrutado ya de la deducción prevista en este artículo, la base máxima total de la deducción se minorará en las cantidades invertidas en la adquisición de las viviendas anteriores, en tanto dichas cantidades hubieran sido objeto de deducción.

Cuando con ocasión de la enajenación de una vivienda habitual por la que se hubiera practicado la deducción prevista en este artículo se genere una ganancia patrimonial exenta por reinversión, la base de deducción por la adquisición o rehabilitación de la nueva vivienda se minorará en el importe de la ganancia patrimonial a la que se aplique la exención por reinversión. En este caso, no se podrá practicar deducción por la adquisición de la nueva mientras las cantidades invertidas en la misma no superen tanto el precio de la anterior, en la medida en que haya sido objeto de deducción, como la ganancia patrimonial exenta por reinversión.

5\. La aplicación de esta deducción requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el período de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los intereses y demás gastos de financiación. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el período impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente.

```

### Artículo 12 octies

```text
###### Artículo 12 octies. Deducción por ahorro-inversión en la adquisición o construcción de la primera vivienda habitual.

1\. Los contribuyentes menores de 36 años podrán deducirse de la cuota íntegra autonómica un 15 por ciento de las cantidades que se depositen durante el período impositivo en cuentas de entidades de crédito siempre que el importe depositado que haya generado el derecho a la deducción se destine, antes del transcurso de 6 años a partir de la fecha de apertura de la cuenta, a la adquisición o construcción de su primera vivienda habitual. En cualquier caso, esta deberá estar ubicada en el territorio de la Comunidad Autónoma de Castilla-La Mancha.

A los efectos de esta deducción se entenderá por adquisición de vivienda, la adquisición en sentido jurídico del derecho de propiedad o pleno dominio de la misma, sin que tal consideración quede desvirtuada porque esta propiedad se comparta con otros cotitulares.

2\. La deducción máxima total será de 3.000 euros y la deducción máxima anual de 750 euros.

3\. En la aplicación de esta deducción se tendrán en cuenta las siguientes condiciones:

a) Podrán incluirse en la deducción las aportaciones que el obligado realice en la cuenta dentro del ejercicio en el que cumpla los 36 años.

b) Las cuentas en las que se efectúe el depósito de las cantidades base de la deducción deberán estar separadas de cualquier otro tipo de imposición, pudiendo únicamente cada contribuyente mantener una cuenta de este tipo. En el caso de tributación conjunta el importe de la deducción se prorrateará entre los contribuyentes en función a la aportación realizada por cada uno de ellos.

c) Será requisito que el saldo de la cuenta a fecha de devengo del impuesto sea superior a la fecha de devengo del periodo impositivo anterior, al menos por el mismo importe que ha dado derecho a practicarse la deducción.

5\. La aplicación de la deducción prevista en este artículo requerirá que la persona contribuyente tenga una base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.

```

El apartado 4 del art. 12 ter (nulidad, divorcio y separación) y los apartados 6 y siguientes de los
tres artículos regulan el concepto de vivienda habitual, que es el estatal (el art. 12 ter.6 remite a
la normativa del IRPF y el art. 12 octies.4 lo reenvía al art. 12 ter.6.a): no hay entrada en los
scopes y no se prueban aquí (`AGENTS.md` §1.3). El art. 12 ter.1.b) (adquisición a partir de 1 de
enero de 2021) tampoco tiene entrada: la acredita el llamador.

## 1. Convenciones con las que se fijan los valores esperados

1. **«no sea superior a U»** (art. 12, letras a y b; art. 12 octies.5) → `<= U` (ADR 003 §1.1,
   fila «no supere / no exceda»): el valor exacto del umbral **cumple** y `u + 0,01` **no cumple**.
2. **La magnitud limitada es la suma de las dos bases.** Art. 12: «la suma de la base imponible
   general y de la base imponible del ahorro del periodo impositivo». Art. 12 octies.5: «la suma de
   la base imponible general y la del ahorro». `20.000,00 + 7.000,00 = 27.000,00` pasa el umbral de
   la letra b) aunque ninguna base llegue sola, y `27.000,01` no lo pasa. La suma es algebraica: una
   base negativa compensa a la otra (§3, caso `Art12_Negative_Bases`).
3. **La cuantía del art. 12 es un límite, no un importe fijo.** El precepto manda deducir «las
   cantidades satisfechas … en concepto de intereses» **con** los límites de las letras a) y b), de
   modo que la deducción es `min(intereses, tope)`: con `$200,00` de intereses y tope de `150,00` la
   deducción es `150,00`, y con `$80,00` de intereses es `80,00`, no `150,00`. Los `fixed_amounts`
   del backlog (`$150,00`, `$100,00`) son los dos topes, no deducciones ciertas.
4. **Edad.** «menores de 40 años» (art. 12) es `taxpayer_age < 40` y «menores de 36 años» (art. 12
   octies.1) es `taxpayer_age < 36`, con la edad en años cumplidos (`ADR 003` §1.3 y `ADR 002`). El
   llamador la calcula con `Fiscal_types.CompletedAge`; el contrato del art. 12 lo ancla
   expresamente a la fecha de devengo (art. 61.3.ª LIRPF).
5. **Art. 12 octies.3.a) mueve el umbral de edad a `<= 36`.** «Podrán incluirse en la deducción las
   aportaciones que el obligado realice en la cuenta dentro del ejercicio en el que cumpla los 36
   años»: con la edad tomada a la fecha de devengo —31 de diciembre, `ADR 002`—, quien cumple 36
   durante el ejercicio tiene 36 años cumplidos en el devengo, así que `taxpayer_age < 36` dejaría
   el apartado 3.a) sin efecto posible. El corte se fija en `taxpayer_age <= 36` y el caso
   `Art12octies_Age_Thirty_Six` lo prueba en los dos lados (`36` deduce, `37` no). Queda como duda
   abierta en el cierre del ticket, porque el corte depende de un anclaje temporal que la spec
   congelada no fija para este scope.
6. **Art. 12 ter.1.a): «población … inferior a 5.000 habitantes»** → `municipality_population <
   5000` (ADR 003 §1.1, fila «inferior a / menor de U»): `4.999` cumple, `5.000` ya no.
7. **Art. 12 ter.2, base máxima total.** «La base máxima total de la deducción será de 180.000
   euros, o el importe de adquisición o rehabilitación de la vivienda que da origen a la deducción
   si este fuera menor, **minorado** por los importes recibidos … en concepto de subvenciones»: el
   menor de los dos topes se calcula **antes** de restar las subvenciones, porque el participio
   «minorado» recae sobre la magnitud «180.000 euros, o el importe de adquisición si fuera menor».
   La base máxima total se reparte entre los adquirentes en proporción a su porcentaje de
   titularidad (`ownership_share`, acotado en `[0, 1]` por ADR 003 §3.e.2) y el art. 12 ter.3 la
   minora en las cantidades ya deducidas de viviendas anteriores (y en la ganancia exenta por
   reinversión, que la spec congela en la misma entrada `previous_deducted_investment_amounts`).
8. **La base máxima anual de 12.000 euros es única por declaración**, tanto en individual como en
   conjunta (nota del ticket en `docs/wave2_backlog/castilla_la_mancha.json`): no se prorratea por
   titularidad, solo la total.
9. **Base del ejercicio = `min(cantidades satisfechas, base máxima anual, base máxima total)`**, y
   la deducción es el 15 % de esa base. Con un solo `input` para las cantidades satisfechas, el
   tope de 180.000 solo puede morder a través del reparto por titularidad (casos
   `Art12ter_Ownership_*`); se anota en el cierre como duda de interfaz.
10. **Suelo en `$0` en cada deducción y en cada magnitud intermedia** (ADR 003 §4.1): intereses,
    subvenciones o inversiones negativas no pueden producir una deducción negativa. Se prueba con
    importes negativos literales en §3, §4 y §5.
11. **Redondeo único** (ADR 003 §3.d.1 y `rounding_notes` del ticket): el 15 % se compone en
    `decimal` y se convierte a `money` una sola vez, al céntimo más próximo y alejándose de cero.
    `0,15 × 11.999,99 = 1.799,9985` da `1.800,00` (no `1.799,99`) y `0,15 × 0,01 = 0,0015` da
    `0,00`.
12. **Art. 12 octies.3.b): el prorrateo de la conjunta lo hace el llamador.** La spec congelada
    dice que el scope «recibe la aportación propia ya separada», así que el scope **no divide** por
    el número de contribuyentes: `$2.500,00` depositados por uno de los cónyuges dan `375,00` con
    `filing_mode: Joint` (caso `Art12octies_Joint_Own_Contribution`).

## 2. Aritmética a mano de los tres scopes

| Scope | Deducción | Condiciones (todas copulativas) |
| :--- | :--- | :--- |
| `CastileLaManchaFirstHomeInterestDeduction` (art. 12) | `max($0, min(intereses, tope))` con `tope` = `$150.00` si la suma está en la letra a), `$100.00` en la letra b), `$0.00` por encima | `taxpayer_age < 40` **y** `variable_interest_loan`; suma de bases `<= $12,500.00` (individual) / `<= $25,000.00` (conjunta) para a); `<= $27,000.00` / `<= $36,000.00` para b) |
| `CastileLaManchaRuralHomeAcquisitionDeduction` (art. 12 ter) | `max($0, 0,15 × min(cantidades, $12.000,00, base máxima total))` | `municipality_population < 5000` **y** `municipality_in_article_12_zone` **y** `patrimony_increase_met`; base máxima total = `max($0, min(180.000,00 × share, cantidades) − subvenciones − cantidades ya deducidas)` |
| `CastileLaManchaHomeSavingsAccountDeduction` (art. 12 octies) | `max($0, min(0,15 × depósitos, $750.00))` | `taxpayer_age <= 36` **y** suma de bases `<= $27,000.00` (individual) / `<= $36,000.00` (conjunta) **y** `account_balance_increase_met` |

En cualquier otro caso la deducción es `$0.00`.

## 3. Art. 12 — topes de `$150.00` y `$100.00` y fronteras de `$12.500,00`, `$25.000,00`, `$27.000,00` y `$36.000,00`

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_A_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_A_Under:
  # u - 0,01 de la letra a) individual: 7.499,99 + 5.000,00 = 12.499,99 <= 12.500,00. Tope
  # 150,00 e intereses de 200,00: min(200,00; 150,00) = 150,00.
  definition result.general_tax_base equals $7,499.99
  definition result.savings_tax_base equals $5,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_A_At:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_A_At:
  # u de la letra a) individual: 12.000,00 + 500,00 = 12.500,00. «no sea superior a» es <=
  # (ADR 003 §1.1), así que el valor exacto SÍ entra en la letra a): min(200,00; 150,00) = 150,00.
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_A_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_A_Over:
  # u + 0,01 de la letra a) individual: 12.000,00 + 500,01 = 12.500,01 > 12.500,00. Sale de a) y
  # entra en b) porque 12.500,01 <= 27.000,00: el tope baja a 100,00, no a 0. Es un escalón de la
  # escalera de límites, no dos reglas independientes (ADR 003 §1.2, punto 3).
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.01
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_B_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_B_Under:
  # u - 0,01 de la letra b) individual: 20.000,00 + 6.999,99 = 26.999,99 <= 27.000,00.
  # Tope 100,00 e intereses de 200,00: 100,00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_B_At:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_B_At:
  # u de la letra b) individual: 20.000,00 + 7.000,00 = 27.000,00 <= 27.000,00. Deducción: 100,00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_B_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_B_Over:
  # u + 0,01 de la letra b) individual: 20.000,00 + 7.000,01 = 27.000,01 > 27.000,00. Ninguna de
  # las dos letras lo cubre y no hay un tercer tramo: deducción 0,00, no una deducción reducida.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_A_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_A_Under:
  # u - 0,01 de la letra a) conjunta: 20.000,00 + 4.999,99 = 24.999,99 <= 25.000,00. Tope 150,00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_A_At:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_A_At:
  # u de la letra a) conjunta: 20.000,00 + 5.000,00 = 25.000,00. El valor exacto cumple: 150,00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_A_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_A_Over:
  # u + 0,01 de la letra a) conjunta: 20.000,00 + 5.000,01 = 25.000,01 > 25.000,00. Entra en b)
  # porque 25.000,01 <= 36.000,00: el tope es 100,00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_B_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_B_Under:
  # u - 0,01 de la letra b) conjunta: 30.000,00 + 5.999,99 = 35.999,99 <= 36.000,00. Tope 100,00.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,999.99
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_B_At:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_B_At:
  # u de la letra b) conjunta: 30.000,00 + 6.000,00 = 36.000,00. Deducción: 100,00.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_B_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_B_Over:
  # u + 0,01 de la letra b) conjunta: 30.000,00 + 6.000,01 = 36.000,01 > 36.000,00. Deducción: 0,00.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Interest_Below_Cap:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Interest_Below_Cap:
  # El art. 12 deduce «las cantidades satisfechas», con el tope como límite máximo: 80,00 euros de
  # intereses bajo el tope de 150,00 dan 80,00, no 150,00.
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.mortgage_interest_amounts_paid equals $80.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $80.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Interest_One_Cent:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Interest_One_Cent:
  # Un solo céntimo de intereses deducibles: min(0,01; 150,00) = 0,01.
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.mortgage_interest_amounts_paid equals $0.01
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Interest_Zero:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Interest_Zero:
  # Sin intereses satisfechos no hay cantidad que deducir aunque el contribuyente cumpla todo lo
  # demás: 0,00.
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.mortgage_interest_amounts_paid equals $0.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Interest_Negative:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Interest_Negative:
  # Clase de entrada `negative_money`: intereses de -500,00 (devolución de intereses o dato
  # erróneo del llamador). Una deducción es una minoración y no puede ser negativa: suelo en
  # 0,00 (ADR 003 §4.1).
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.mortgage_interest_amounts_paid equals -$500.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Age_Thirty_Nine:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Age_Thirty_Nine:
  # 39 años cumplidos al devengo: «menores de 40 años» (ADR 003 §1.3, `completed_age < 40`) se
  # cumple y la deducción es 150,00.
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 39
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Age_Forty:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Age_Forty:
  # 40 años cumplidos: «menor de 40» es `< 40`, así que el valor exacto queda fuera. 0,00.
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 40
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Age_Forty_One:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Age_Forty_One:
  # 41 años: por encima del umbral de edad en un año entero. 0,00.
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 41
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Fixed_Rate_Loan:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Fixed_Rate_Loan:
  # «siempre que el préstamo o crédito sea a interés variable»: con un préstamo a tipo fijo no hay
  # deducción aunque el contribuyente tenga 30 años y su base esté muy por debajo del umbral. 0,00.
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals false
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Negative_Bases:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Negative_Bases:
  # Clase de entrada `negative_money`: base imponible general de -1.000,00 (base tras
  # compensaciones) y 500,00 de ahorro. La suma es algebraica y vale -500,00 <= 12.500,00, así que
  # la letra a) se cumple: min(200,00; 150,00) = 150,00.
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $500.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_Crosses_Joint_Threshold:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_Crosses_Joint_Threshold:
  # 15.000,00 + 5.000,00 = 20.000,00: por encima del umbral individual de la letra a) (12.500,00)
  # pero por debajo del de la conjunta (25.000,00). En individual el tope es el de b): 100,00.
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_Same_Base_Gets_Top_Tier:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_Same_Base_Gets_Top_Tier:
  # La misma base de 20.000,00 con filing_mode Joint: 20.000,00 <= 25.000,00, letra a), 150,00.
  # El umbral aplicable depende de la modalidad de tributación (art. 12, letras a y b).
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Savings_Base_At_Threshold:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Savings_Base_At_Threshold:
  # El umbral se mide sobre la suma y no solo sobre la base general: 0,00 + 12.500,00 =
  # 12.500,00 <= 12.500,00, letra a), 150,00.
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $12,500.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Sum_Cent_In_General_Base:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Sum_Cent_In_General_Base:
  # El céntimo que rompe el umbral está en la base general: 12.500,01 + 0,00 = 12.500,01, letra
  # b), 100,00. La magnitud limitada es la suma, no cada base por separado.
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00
```

### 3.1 Fronteras con la suma en una sola base

Los casos anteriores reparten la suma limitada entre la base general y la del ahorro. Estos otros
fijan el mismo punto de frontera con la suma íntegra en la base general y la del ahorro a `$0.00`,
de modo que el importe del umbral `u - 0,01` / `u + 0,01` aparece literal y no solo como resultado
de la suma. La ley limita «la suma de la base imponible general y de la base imponible del ahorro»
(art. 12, letras a y b; art. 12 octies.5), así que las dos formas de presentar la misma suma dan el
mismo valor esperado; no son dos lecturas distintas del precepto.

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_A_Under_General_Only:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_A_Under_General_Only:
  # u - 0,01 de la letra a) individual con la frontera literal en una sola base:
  # 12.499,99 + 0,00 = 12.499,99 <= 12.500,00. Tope 150,00 e intereses de 200,00:
  # min(200,00; 150,00) = 150,00.
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_B_Under_General_Only:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_B_Under_General_Only:
  # u - 0,01 de la letra b) individual con la frontera literal en una sola base:
  # 26.999,99 + 0,00 = 26.999,99 <= 27.000,00. Tope 100,00.
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Individual_B_Over_General_Only:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Individual_B_Over_General_Only:
  # u + 0,01 de la letra b) individual con la frontera literal en una sola base:
  # 27.000,01 + 0,00 = 27.000,01 > 27.000,00. Ninguna letra lo cubre: 0,00.
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_A_Under_General_Only:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_A_Under_General_Only:
  # u - 0,01 de la letra a) conjunta con la frontera literal en una sola base:
  # 24.999,99 + 0,00 = 24.999,99 <= 25.000,00. Tope 150,00.
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_A_Over_General_Only:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_A_Over_General_Only:
  # u + 0,01 de la letra a) conjunta con la frontera literal en una sola base:
  # 25.000,01 + 0,00 = 25.000,01 > 25.000,00, pero <= 36.000,00: entra en b), tope 100,00.
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_B_Under_General_Only:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_B_Under_General_Only:
  # u - 0,01 de la letra b) conjunta con la frontera literal en una sola base:
  # 35.999,99 + 0,00 = 35.999,99 <= 36.000,00. Tope 100,00.
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12_Joint_B_Over_General_Only:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction
scope Test_W2CM09_Oracle_Art12_Joint_B_Over_General_Only:
  # u + 0,01 de la letra b) conjunta con la frontera literal en una sola base:
  # 36.000,01 + 0,00 = 36.000,01 > 36.000,00. Deducción: 0,00.
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.mortgage_interest_amounts_paid equals $200.00
  definition result.taxpayer_age equals 30
  definition result.variable_interest_loan equals true
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $0.00
```

## 4. Art. 12 ter — población `< 5.000`, 15 %, base anual de `$12.000,00`, base total de `$180.000,00` y minoraciones

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Population_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Population_Under:
  # u - 1 del umbral de población: 4.999 habitantes < 5.000, municipio de la zona del art. 12 de
  # la Ley 2/2021 y patrimonio cumplido. Base máxima total = min(180.000,00 × 1,0; 10.000,00) =
  # 10.000,00; base del ejercicio = min(10.000,00; 12.000,00; 10.000,00) = 10.000,00;
  # deducción = 0,15 × 10.000,00 = 1.500,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Population_At_Five_Thousand:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Population_At_Five_Thousand:
  # u del umbral de población: 5.000 habitantes. «Población … inferior a 5.000» es `< 5.000`
  # (ADR 003 §1.1), así que el valor exacto NO cumple: 0,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.municipality_population equals 5000
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Population_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Population_Over:
  # u + 1 del umbral de población: 5.001 habitantes > 5.000. 0,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.municipality_population equals 5001
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Outside_Article_12_Zone:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Outside_Article_12_Zone:
  # Los requisitos del art. 12 ter.1 son «simultáneos»: municipio de 4.999 habitantes pero fuera
  # de las zonas del art. 12 de la Ley 2/2021. 0,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals false
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Patrimony_Not_Increased:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Patrimony_Not_Increased:
  # Art. 12 ter.5: sin el incremento del patrimonio comprobado la deducción no es aplicable
  # aunque el resto de requisitos se cumplan. 0,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals false
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Annual_Base_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Annual_Base_Under:
  # u - 0,01 de la base máxima anual: cantidades de 11.999,99 <= 12.000,00. Deducción =
  # 0,15 × 11.999,99 = 1.799,9985, que al céntimo más próximo (ADR 003 §3.d) es 1.800,00.
  definition result.housing_investment_amounts_paid equals $11,999.99
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Annual_Base_At:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Annual_Base_At:
  # u de la base máxima anual: 12.000,00. Deducción = 0,15 × 12.000,00 = 1.800,00.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Annual_Base_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Annual_Base_Over:
  # u + 0,01 de la base máxima anual: 12.000,01, que la base del ejercicio recorta a 12.000,00.
  # Deducción: 1.800,00, no 1.800,0015 ni 1.800,02.
  definition result.housing_investment_amounts_paid equals $12,000.01
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Below_Annual_Base:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Below_Annual_Base:
  # Cantidades de 11.000,00, por debajo de los dos topes. Deducción = 0,15 × 11.000,00 = 1.650,00.
  definition result.housing_investment_amounts_paid equals $11,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,650.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Total_Cap_Over_Annual_Cap:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Total_Cap_Over_Annual_Cap:
  # Titularidad del 6,67 %: base máxima total = 180.000,00 × 0,0667 = 12.006,00. La base del
  # ejercicio la recorta el tope anual, más pequeño: min(12.000,00; 12.006,00) = 12.000,00.
  # Deducción = 0,15 × 12.000,00 = 1.800,00.
  definition result.housing_investment_amounts_paid equals $12,006.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.0667
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Total_Cap_Under_Annual_Cap:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Total_Cap_Under_Annual_Cap:
  # Titularidad del 6 %: base máxima total = 180.000,00 × 0,06 = 10.800,00, menor que el tope
  # anual de 12.000,00. Base del ejercicio = min(100.000,00; 12.000,00; 10.800,00) = 10.800,00.
  # Deducción = 0,15 × 10.800,00 = 1.620,00.
  definition result.housing_investment_amounts_paid equals $100,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.06
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,620.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Ownership_Half:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Ownership_Half:
  # Titularidad del 50 %: base máxima total = 180.000,00 × 0,5 = 90.000,00. Con 100.000,00
  # satisfechos el tope total no muerde y la base del ejercicio es la anual: 12.000,00.
  # Deducción = 1.800,00: la base anual NO se prorratea por titularidad.
  definition result.housing_investment_amounts_paid equals $100,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.5
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Ownership_Five_Percent:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Ownership_Five_Percent:
  # Titularidad del 5 %: base máxima total = 180.000,00 × 0,05 = 9.000,00. Base del ejercicio =
  # min(100.000,00; 12.000,00; 9.000,00) = 9.000,00. Deducción = 0,15 × 9.000,00 = 1.350,00.
  definition result.housing_investment_amounts_paid equals $100,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.05
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Ownership_Above_One_Clamped:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Ownership_Above_One_Clamped:
  # Fracción de titularidad fuera de rango: 1,5 se acota a 1 (ADR 003 §3.e.2). Base máxima total =
  # 180.000,00; base del ejercicio = min(12.000,00; 12.000,00) = 12.000,00; deducción 1.800,00.
  # Un 150 % de titularidad no puede dar más de los 180.000,00 de la vivienda.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.5
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Ownership_Zero:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Ownership_Zero:
  # Sin porcentaje de titularidad (0) la base máxima total repartida es 0,00 y no hay deducción:
  # 0,00. Blinda el reparto antes de multiplicar.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Ownership_Negative_Clamped:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Ownership_Negative_Clamped:
  # Fracción de titularidad negativa (-0,5) acotada a 0 en `[0, 1]` (ADR 003 §3.e.2): la base
  # máxima total es 0,00 y la deducción 0,00, no un importe negativo.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals -0.5
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Subsidies_Reduce_Total_Base:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Subsidies_Reduce_Total_Base:
  # Art. 12 ter.2: la base máxima total es el menor de 180.000,00 y el importe de adquisición
  # (12.000,00), minorado por la subvención de la Junta (2.000,00) = 10.000,00. Base del
  # ejercicio = min(12.000,00; 12.000,00; 10.000,00) = 10.000,00. Deducción = 1.500,00.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $2,000.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Subsidies_Exhaust_Total_Base:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Subsidies_Exhaust_Total_Base:
  # La subvención iguala el importe de adquisición: base máxima total = 5.000,00 − 5.000,00 =
  # 0,00, base del ejercicio 0,00 y deducción 0,00.
  definition result.housing_investment_amounts_paid equals $5,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $5,000.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Subsidies_Over_Investment:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Subsidies_Over_Investment:
  # Subvención (6.000,00) mayor que el importe satisfecho (5.000,00): la base máxima total sería
  # -1.000,00 y se acota en 0,00 (ADR 003 §4.1). Deducción 0,00, nunca negativa.
  definition result.housing_investment_amounts_paid equals $5,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $6,000.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Previous_Deducted_Reduce:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Previous_Deducted_Reduce:
  # Art. 12 ter.3: 85.000,00 ya deducidos por la vivienda anterior minoran la base máxima total.
  # Base máxima total = min(180.000,00 × 0,5; 100.000,00) − 85.000,00 = 90.000,00 − 85.000,00 =
  # 5.000,00. Base del ejercicio = min(100.000,00; 12.000,00; 5.000,00) = 5.000,00.
  # Deducción = 0,15 × 5.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $100,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.5
  definition result.previous_deducted_investment_amounts equals $85,000.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Previous_Deducted_Exhaust:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Previous_Deducted_Exhaust:
  # Las cantidades ya deducidas agotan la base máxima total: 90.000,00 − 90.000,00 = 0,00.
  # Deducción 0,00.
  definition result.housing_investment_amounts_paid equals $100,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.5
  definition result.previous_deducted_investment_amounts equals $90,000.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Amounts_Negative:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Amounts_Negative:
  # Clase de entrada `negative_money`: cantidades satisfechas de -1.000,00 (devolución de un pago
  # a cuenta). La base máxima total se acota en 0,00 y la deducción es 0,00 (ADR 003 §4.1).
  definition result.housing_investment_amounts_paid equals -$1,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Small_Amount:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Small_Amount:
  # Importe pequeño, sin topes en juego: 0,15 × 1.000,00 = 150,00.
  definition result.housing_investment_amounts_paid equals $1,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_One_Cent:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_One_Cent:
  # 0,01 de base: 0,15 × 0,01 = 0,0015, que al céntimo más próximo es 0,00 y no 0,01.
  definition result.housing_investment_amounts_paid equals $0.01
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12ter_Zero_Amounts:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction
scope Test_W2CM09_Oracle_Art12ter_Zero_Amounts:
  # Sin cantidades satisfechas no hay base: 0,00.
  definition result.housing_investment_amounts_paid equals $0.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

## 5. Art. 12 octies — edad `<= 36`, umbrales de `$27.000,00` y `$36.000,00` y tope anual de `$750,00`

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Individual_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Individual_Under:
  # u - 0,01 del umbral individual del art. 12 octies.5: 20.000,00 + 6.999,99 = 26.999,99
  # <= 27.000,00. Deducción = 0,15 × 1.000,00 = 150,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Individual_At:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Individual_At:
  # u del umbral individual: 20.000,00 + 7.000,00 = 27.000,00. «no superior a» es <=: 150,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Individual_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Individual_Over:
  # u + 0,01 del umbral individual: 20.000,00 + 7.000,01 = 27.000,01 > 27.000,00. 0,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Joint_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Joint_Under:
  # u - 0,01 del umbral de la conjunta: 30.000,00 + 5.999,99 = 35.999,99 <= 36.000,00. 150,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,999.99
  definition result.filing_mode equals Joint
  assertion result.home_savings_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Joint_At:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Joint_At:
  # u del umbral de la conjunta: 30.000,00 + 6.000,00 = 36.000,00 <= 36.000,00. 150,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.home_savings_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Joint_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Joint_Over:
  # u + 0,01 del umbral de la conjunta: 30.000,00 + 6.000,01 = 36.000,01 > 36.000,00. 0,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Joint
  assertion result.home_savings_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Individual_Crosses_Joint:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Individual_Crosses_Joint:
  # 15.000,00 + 15.000,00 = 30.000,00 supera el umbral individual (27.000,00): con filing_mode
  # Individual la deducción es 0,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Joint_Same_Base_Qualifies:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Joint_Same_Base_Qualifies:
  # La misma base de 30.000,00 en conjunta: 30.000,00 <= 36.000,00, deducción 150,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  assertion result.home_savings_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Annual_Cap_Under:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Annual_Cap_Under:
  # u - 0,01 del tope anual del art. 12 octies.2: 0,15 × 4.999,99 = 749,9985, que al céntimo más
  # próximo es 750,00 (no truncado a 749,99; ADR 003 §3.d).
  definition result.account_deposits_amounts equals $4,999.99
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Annual_Cap_At:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Annual_Cap_At:
  # u del tope anual: 0,15 × 5.000,00 = 750,00 exactos. Deducción 750,00.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Annual_Cap_Over:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Annual_Cap_Over:
  # u + 0,01 del tope anual: 0,15 × 5.000,01 = 750,0015, recortado por el máximo anual de 750,00
  # del art. 12 octies.2. Deducción 750,00, no 750,01.
  definition result.account_deposits_amounts equals $5,000.01
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Below_Cap:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Below_Cap:
  # Depósitos de 4.000,00 bajo el tope: 0,15 × 4.000,00 = 600,00.
  definition result.account_deposits_amounts equals $4,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Deposits_Zero:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Deposits_Zero:
  # Sin depósitos en el ejercicio no hay cantidad base: 0,00.
  definition result.account_deposits_amounts equals $0.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Deposits_One_Cent:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Deposits_One_Cent:
  # 0,01 depositado: 0,15 × 0,01 = 0,0015, que al céntimo más próximo es 0,00.
  definition result.account_deposits_amounts equals $0.01
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Deposits_Negative:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Deposits_Negative:
  # Clase de entrada `negative_money`: depósitos de -1.000,00 (retirada neta del ejercicio). El
  # 15 % sería negativo y la deducción se acota en 0,00 (ADR 003 §4.1).
  definition result.account_deposits_amounts equals -$1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Age_Thirty_Five:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Age_Thirty_Five:
  # 35 años cumplidos, por debajo del umbral del art. 12 octies.1: deduce 150,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Age_Thirty_Six:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Age_Thirty_Six:
  # Art. 12 octies.3.a): «las aportaciones que el obligado realice en la cuenta dentro del
  # ejercicio en el que cumpla los 36 años» entran en la deducción. Con la edad a la fecha de
  # devengo, 36 años cumplidos es ese ejercicio: 0,15 × 1.000,00 = 150,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Age_Thirty_Seven:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Age_Thirty_Seven:
  # 37 años: el ejercicio de cumplir los 36 ya pasó y no hay prórroga en el art. 12 octies. 0,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 37
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Balance_Not_Increased:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Balance_Not_Increased:
  # Art. 12 octies.3.c): si el saldo al devengo no supera al del devengo anterior en el importe
  # que dio derecho a la deducción, no hay deducción: 0,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Joint_Own_Contribution:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Joint_Own_Contribution:
  # Art. 12 octies.3.b): en conjunta el importe se prorratea «en función a la aportación realizada
  # por cada uno», y la spec congelada entrega la aportación propia ya separada. El scope no
  # divide otra vez: 0,15 × 2.500,00 = 375,00 (no 187,50).
  definition result.account_deposits_amounts equals $2,500.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $8,000.00
  definition result.filing_mode equals Joint
  assertion result.home_savings_deduction = $375.00
```

```catala
#[test]
declaration scope Test_W2CM09_Oracle_Art12octies_Negative_Bases:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction
scope Test_W2CM09_Oracle_Art12octies_Negative_Bases:
  # Clase de entrada `negative_money`: -2.000,00 + 1.000,00 = -1.000,00 <= 27.000,00. La suma es
  # algebraica y el umbral se cumple: 0,15 × 1.000,00 = 150,00.
  definition result.account_deposits_amounts equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $150.00
```

## 6. Clases de entrada declaradas

| Clase | Casos |
| :--- | :--- |
| `negative_money` | `Art12_Interest_Negative` (intereses de `-$500.00`), `Art12_Negative_Bases` (base general de `-$1,000.00`), `Art12ter_Amounts_Negative` (cantidades de `-$1,000.00`), `Art12octies_Deposits_Negative` (depósitos de `-$1,000.00`), `Art12octies_Negative_Bases` (base general de `-$2,000.00`) |

Las otras tres clases cerradas (`zero_divisor`, `empty_and_singleton_list`, `boundary_dates`) no
están declaradas para este ticket y no se prueban aquí: los tres scopes no reciben listas, no
reciben fechas y el único reparto (`ownership_share`) se blinda con `Art12ter_Ownership_Zero` y
`Art12ter_Ownership_Negative_Clamped`.

## 7. Cobertura de los umbrales del backlog

| Umbral | Dónde se prueba |
| :--- | :--- |
| `$12,500.00` | `Art12_Individual_A_Under` / `_At` / `_Over`, `Art12_Individual_A_Under_General_Only`, `Art12_Savings_Base_At_Threshold`, `Art12_Sum_Cent_In_General_Base` |
| `$25,000.00` | `Art12_Joint_A_Under` / `_At` / `_Over`, `Art12_Joint_A_Under_General_Only` / `_Over_General_Only` |
| `$27,000.00` | `Art12_Individual_B_Under` / `_At` / `_Over`, `Art12_Individual_B_Under_General_Only` / `_Over_General_Only`; `Art12octies_Individual_Under` / `_At` / `_Over` |
| `$36,000.00` | `Art12_Joint_B_Under` / `_At` / `_Over`, `Art12_Joint_B_Under_General_Only` / `_Over_General_Only`; `Art12octies_Joint_Under` / `_At` / `_Over` |
| `40 años` | `Art12_Age_Thirty_Nine` / `Art12_Age_Forty` / `Art12_Age_Forty_One` |
| `36 años` | `Art12octies_Age_Thirty_Five` / `_Age_Thirty_Six` / `_Age_Thirty_Seven` |
| `5.000 habitantes` | `Art12ter_Population_Under` / `_At_Five_Thousand` / `_Population_Over` |
| `15 %` | `Art12ter_Population_Under` (`0,15 × 10.000,00 = 1.500,00`) y `Art12octies_Individual_Under` (`0,15 × 1.000,00 = 150,00`) |

Cada frontera de las cuatro primeras filas se prueba además con la suma íntegra en la base general
y la del ahorro a `$0.00` (casos `*_General_Only`): el importe literal del punto (`$12,499.99`,
`$25,000.01`, …) queda así en el fichero sin depender de cómo se reparte la suma entre las dos
bases.

`$22,946.00` y `$31,485.00`, que el backlog de Castilla-La Mancha declara también en este ticket,
**no se prueban aquí**: son la base liquidable del art. 12 quater.1.a) (ticket `W2-CM-11`, línea 525
de la norma fijada) y ninguno de los tres scopes del art. 12, 12 ter y 12 octies los usa —el límite
de renta de estos artículos es la **base imponible** (general más ahorro), no la base liquidable, y
no hay entrada con esos importes—. Se anota en el cierre del ticket como umbral mal asignado en el
backlog.

Tampoco se prueban tramos de escala autonómica: los arts. 12, 12 ter y 12 octies no aprueban tarifa
alguna (la escala del art. 13 bis de la Ley 8/2013 es del ticket `W2-CM-01`). La única escalera de
este ticket es la de los topes del art. 12, letras a) y b), y su límite pertenece al tramo inferior
(ADR 003 §1.2): en `$12,500.00` exactos el tope es el de la letra a) (150,00) y solo el céntimo
siguiente baja a la letra b) (100,00), como fijan `Art12_Individual_A_At` y
`Art12_Individual_A_Over`.
