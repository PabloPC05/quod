> Using CastileLaMancha_disability_and_elderly_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CM-04 Deducciones por discapacidad del contribuyente (art. 4), de ascendientes o descendientes (art. 5) y para personas mayores de 75 años (art. 6)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Norma fijada: `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (BOE-A-2014-1368, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), artículos **4** (líneas 239-241), **5** (líneas 243-245) y
**6** (líneas 247-253), con las **normas comunes del artículo 13** (líneas 669-693): el apartado 2 fija
el límite de base imponible y el apartado 4, párrafo segundo, el prorrateo. La interfaz que se prueba
es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/castilla_la_mancha.json`, con
huella `e45627594e00261490a02db29a319b128f04aedf7a3cf04047550d1d8036d5db`.

## 0. Texto de los artículos (cita literal)

### Artículo 4

```text
###### Artículo 4. Deducción por discapacidad del contribuyente.

Los contribuyentes que tengan un grado de discapacidad acreditado igual o superior al 65 por ciento y tengan derecho a la aplicación del mínimo por discapacidad del contribuyente, previsto en la Ley 35/2006, de 28 de noviembre, podrán deducirse de la cuota íntegra autonómica la cantidad de 300 euros.
```

### Artículo 5

```text
###### Artículo 5. Deducción por discapacidad de ascendientes o descendientes.

Los contribuyentes podrán deducirse de la cuota íntegra autonómica la cantidad de 300 euros por cada ascendiente o descendiente, con un grado de discapacidad acreditado igual o superior al 65 por ciento, siempre que estos generen el derecho a la aplicación del mínimo por discapacidad de ascendientes o descendientes, respectivamente, establecido en la Ley 35/2006, de 28 de noviembre.
```

### Artículo 6

```text
###### Artículo 6. Deducciones para personas mayores de 75 años.

1\. Los contribuyentes mayores de 75 años podrán deducirse de la cuota íntegra autonómica la cantidad de 150 euros.

2\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica la cantidad de 150 euros por el cuidado de cada ascendiente mayor de 75 años, siempre que cause derecho a la aplicación del mínimo por ascendientes mayores de 75 años previsto en la Ley 35/2006, de 28 de noviembre.

3\. No procederán las deducciones previstas en los anteriores apartados cuando los mayores de 75 años que generen el derecho a las mismas residan, durante más de treinta días naturales del período impositivo en Centros Residenciales de Mayores de la Junta de Comunidades de Castilla-La Mancha o en plazas concertadas o subvencionadas por esta en otros centros, a excepción de las estancias temporales derivadas de convalecencias debidamente acreditadas por el Servicio de Salud de Castilla-La Mancha.
```

### Artículo 13.2 (límite de base imponible, línea 673)

```text
2\. La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis, 3 bis, 4, 5 y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.
```

### Artículo 13.4, párrafo segundo (prorrateo, línea 693)

```text
No obstante, cuando dos o más contribuyentes tengan derecho a la aplicación de las deducciones previstas en los artículos 1, 2, 5 y 6.2 de esta ley, respecto de los mismos ascendientes, descendientes o personas mayores de 75 años, y alguno de ellos no cumpla el requisito establecido en el apartado 2 de este artículo, el importe de la deducción para los demás contribuyentes quedará reducido a la proporción que resulte de la aplicación de las normas para el prorrateo del mínimo por descendientes, ascendientes y discapacidad previstas en la Ley 35/2006, de 28 de noviembre.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no sea superior a U»** (art. 13.2) → `<= U` (ADR 003 §1.1): el valor exacto del umbral **cumple**
   y `u + 0,01` **no cumple**. Son dos umbrales, uno por modalidad de tributación: `$27,000.00` en
   individual y `$36,000.00` en conjunta.
2. **La magnitud limitada es la suma, no cada base.** El art. 13.2 dice «la base imponible,
   entendiendo como tal la suma de la base imponible general y la del ahorro»: `$18,000.00 + $9,000.00
   = $27,000.00` cumple el umbral individual aunque ninguna de las dos bases llegue sola, y `$27,000.00
   + $0.01` no lo cumple. La suma es algebraica: una base negativa compensa a la otra (§8).
3. **«igual o superior al 65 por ciento»** (arts. 4 y 5) → `Fiscal_types.DisabilityLevel.AtLeast65`.
   `Between33And65` (del 33 % al 64 %) **no** cumple el umbral del 65 % y `None` tampoco. Es una
   frontera de enumeración, no de importe: el tipo no lleva el grado numérico, así que no existe un
   «64,99 %» que probar (§4).
4. **«los contribuyentes mayores de 75 años»** (art. 6.1) → `taxpayer_age >= 75`, criterio del ADR 002
   («mayor de N años» = `completed_age >= N`) y del comentario de la spec congelada, con la edad
   cumplida a la fecha de devengo que calcula `Fiscal_types.CompletedAge`. Frontera en años enteros:
   74, 75 y 76 (§9). «Cada ascendiente mayor de 75 años» del art. 6.2 llega ya contado en
   `ascendants_over_75_generating_deduction`, así que el scope no vuelve a aplicar el umbral de edad
   sobre esa cifra.
5. **«durante más de treinta días naturales»** (art. 6.3) → la exclusión opera con
   `taxpayer_days_in_residential_care_home > 30` (ADR 003 §1.1: «más de» deja fuera el valor exacto).
   Frontera en días naturales enteros: 29, 30 y 31, con los tres valores probados (§10).
6. **Las cuantías son fijas: `$300.00` (arts. 4 y 5) y `$150.00` (art. 6).** Los artículos 4 y 5 se
   multiplican por un contador entero de personas y, cuando el art. 13.4 párrafo segundo lo manda, por
   la fracción de prorrateo. La cadena se compone en `decimal` y se convierte a `money` **una sola vez**
   (ADR 003 §3.d.1 y `rounding_notes` del ticket): `300 × n × share` y `150 × n × share` con un único
   redondeo final. Los casos de §7 y §12 dejan fijada esa diferencia con un valor que distingue el
   redondeo único del encadenado.
7. **La fracción de prorrateo se acota en `[0, 1]`** (ADR 003 §3.e.2): `share = 1.5` produce el mismo
   resultado que `share = 1.0` y `share = -0.5` el mismo que `share = 0.0`, que es `$0.00`. Es el
   prorrateo del art. 61.1.ª LIRPF, por partes iguales, que el llamador entrega ya resuelto
   (`proration_share`).
8. **El suelo `$0` se aplica a cada deducción** (ADR 003 §4.1) y una cuantía fija nunca es negativa;
   las bases sí pueden ser negativas y entran en la suma con su signo (ADR 003 §4.4).
9. **Las incompatibilidades del art. 13.3.d) y e) no viven en estos scopes.** Ninguno de los tres
   recibe la deducción de otro y ninguno lleva entrada que identifique «la misma persona»: la
   prelación la resuelve el llamador (ADR 004 §2 y `incompatibilities` del fragmento). Los casos de §13
   lo fijan: los scopes devuelven su importe legal completo a la vez y ninguno elige ni abre un
   `Conflict`.
10. **El art. 4 exige dos hechos y la spec los reduce a uno.** «Un grado de discapacidad acreditado
    igual o superior al 65 por ciento **y** tengan derecho a la aplicación del mínimo por
    discapacidad del contribuyente»: bajo el art. 60.1 y 60.1.2.º LIRPF el mínimo por discapacidad del
    contribuyente alcanza a toda persona con grado igual o superior al 33 %, así que el 65 % ya
    arrastra el derecho y `taxpayer_requirement_met` se resuelve con la enumeración. No hay caso que
    probar con el grado del 65 % y sin derecho al mínimo: es una combinación que la ley estatal no
    produce (se anota en el cierre, no se inventa una entrada).

## 2. Aritmética a mano de los tres artículos

| Artículo | Deducción | Fórmula con las entradas congeladas |
| :--- | :--- | :--- |
| 4 | `taxpayer_disability_deduction` | `$300.00` si `taxpayer_disability_level = AtLeast65` **y** `general_tax_base + savings_tax_base <= $27,000.00` (individual) o `<= $36,000.00` (conjunta); `$0.00` en otro caso |
| 5 | `dependent_disability_deduction` | `300 × dependents_with_disability_at_least_65 × clamp(proration_share, 0, 1)` en `decimal`, una sola conversión a `money`, suelo `$0`, **y** el límite del art. 13.2 cumplido; `$0.00` si el límite falla |
| 6.1 | `taxpayer_over_75_deduction` | `$150.00` si `taxpayer_age >= 75` **y** no se cumple la exclusión del art. 6.3 **y** el límite del art. 13.2 se cumple; `$0.00` en otro caso |
| 6.2 | `elderly_care_deduction` | `150 × ascendants_over_75_generating_deduction × clamp(proration_share, 0, 1)` en `decimal`, una sola conversión a `money`, suelo `$0`, **y** el límite del art. 13.2 cumplido; `$0.00` si el límite falla |

La exclusión del art. 6.3 se cumple cuando `taxpayer_days_in_residential_care_home > 30` **y**
`taxpayer_temporary_stay_for_convalescence` es `false`: la convalecencia acreditada por el SESCAM es la
excepción que el texto hace prevalecer sobre la exclusión, y por eso los casos de §10 prueban las dos
ramas del booleano con el mismo número de días.

Los tres scopes devuelven `$0.00` —y no una deducción reducida— cuando falla el límite del art. 13.2:
el texto dice que «la aplicación de las deducciones … sólo podrá realizarse» por quien no supera el
umbral, no que el importe se module.

## 3. Límite del art. 13.2 en tributación individual: `$27,000.00`

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Individual_Limit_Under:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Individual_Limit_Under:
  # u - 0,01 del umbral de 27.000,00 (individual), repartido entre las dos bases:
  # 20.000,00 + 6.999,99 = 26.999,99 <= 27.000,00. La cuantía del art. 4 es fija:
  # 300,00 aunque la base no llegue al umbral.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Individual_Limit_At:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Individual_Limit_At:
  # u del umbral de 27.000,00: 27.000,00 + 0,00 = 27.000,00. «no sea superior a» es
  # <= (ADR 003 §1.1), así que el valor exacto SÍ cumple: 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Individual_Limit_Over:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Individual_Limit_Over:
  # u + 0,01 del umbral de 27.000,00: 27.000,01 > 27.000,00. El art. 13.2 no se cumple
  # y la deducción es 0,00, no una deducción reducida.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Individual_Limit_Sum_Reaches:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Individual_Limit_Sum_Reaches:
  # Ninguna base llega sola al umbral y la suma lo toca exactamente:
  # 18.000,00 + 9.000,00 = 27.000,00 <= 27.000,00 (art. 13.2). 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $9,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

## 4. Frontera del 65 % y bases en `$0.00` y `$0.01` (art. 4)

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Disability_None:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Disability_None:
  # Frontera inferior de la enumeración: sin grado acreditado (DisabilityLevel.None).
  # Con 10.000,00 de bases el art. 13.2 se cumple, pero falta el requisito del art. 4
  # y no hay deducción: 0,00.
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Disability_Between33And65:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Disability_Between33And65:
  # Escalón inmediatamente inferior al umbral del art. 4: el grado del 33 % al 64 %
  # no llega al «igual o superior al 65 por ciento». 0,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Bases_At_Zero:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Bases_At_Zero:
  # El valor exacto del 65 % (AtLeast65) con las dos bases a 0,00: 0,00 + 0,00 = 0,00
  # <= 27.000,00. La cuantía fija no se reduce con bases pequeñas: 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Bases_At_One_Cent:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Bases_At_One_Cent:
  # El escalón justo por encima del cero en la base del ahorro: 1,00 + 0,01 = 1,01
  # <= 27.000,00. 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $1.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

## 5. Límite del art. 13.2 en tributación conjunta: `$36,000.00`

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Joint_Limit_Under:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Joint_Limit_Under:
  # u - 0,01 del umbral de 36.000,00 (conjunta): 20.000,00 + 15.999,99 = 35.999,99.
  # Cumple; 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,999.99
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Joint_Limit_At:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Joint_Limit_At:
  # u del umbral de 36.000,00: 20.000,00 + 16.000,00 = 36.000,00. El valor exacto
  # cumple el «no sea superior a» de la conjunta: 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $16,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Joint_Limit_Over:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Joint_Limit_Over:
  # u + 0,01 del umbral de 36.000,00: 20.000,00 + 16.000,01 = 36.000,01 > 36.000,00.
  # No hay deducción: 0,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $16,000.01
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Joint_Above_Individual_Limit:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Joint_Above_Individual_Limit:
  # 27.000,01 en tributación conjunta: por encima del umbral individual y por debajo
  # del de la conjunta, así que sí aplica. Prueba que la rama usa los 36.000,00 del
  # art. 13.2 cuando filing_mode es Joint. 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Individual_No_Joint_Extension:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Individual_No_Joint_Extension:
  # 30.000,00 en tributación individual: el umbral de la conjunta NO se extiende a la
  # individual, así que el art. 13.2 no se cumple: 0,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

## 6. Art. 5 — contador de personas y límite del art. 13.2

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Single_Dependent:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Single_Dependent:
  # Un ascendiente o descendiente: 300 × 1 × 1,0 = 300,00. Bases 10.000,00 + 0,00
  # = 10.000,00 <= 27.000,00.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Two_Dependents:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Two_Dependents:
  # «la cantidad de 300 euros por cada ascendiente o descendiente»: 300 × 2 × 1,0
  # = 600,00.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Zero_Dependents:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Zero_Dependents:
  # Ningún ascendiente ni descendiente que cumpla el art. 5: 300 × 0 × 1,0 = 0,00.
  # Es el «vacío» sobre el contador entero (el módulo no reparte 300 entre cero
  # personas porque no divide por el contador).
  definition result.dependents_with_disability_at_least_65 equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Zero_Dependents_Any_Bases:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Zero_Dependents_Any_Bases:
  # El contador a cero deja la deducción en 0,00 aunque el límite del art. 13.2 se
  # cumpla con holgura: 0,00 + 0,00 = 0,00 <= 27.000,00.
  definition result.dependents_with_disability_at_least_65 equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Limit_At_Individual:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Limit_At_Individual:
  # u del umbral individual de 27.000,00: 20.000,00 + 7.000,00 = 27.000,00 <= 27.000,00.
  # Tres personas: 300 × 3 × 1,0 = 900,00.
  definition result.dependents_with_disability_at_least_65 equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Limit_Over_Individual:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Limit_Over_Individual:
  # u + 0,01 del umbral individual: 20.000,00 + 7.000,01 = 27.000,01 > 27.000,00.
  # Falla el art. 13.2 y la deducción de las tres personas es 0,00, no 899,99.
  definition result.dependents_with_disability_at_least_65 equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Limit_At_Joint:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Limit_At_Joint:
  # u del umbral de la conjunta de 36.000,00: 20.000,00 + 16.000,00 = 36.000,00.
  # Dos personas: 300 × 2 × 1,0 = 600,00.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $16,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Limit_Over_Joint:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Limit_Over_Joint:
  # u + 0,01 del umbral de la conjunta: 20.000,00 + 16.000,01 = 36.000,01.
  # Falla el art. 13.2: 0,00.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $16,000.01
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $0.00
```

## 7. Art. 5 y 13.4 — el prorrateo del mínimo y su acotación en `[0, 1]`

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Proration_Half:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Proration_Half:
  # Dos contribuyentes con derecho y uno de ellos sin cumplir el art. 13.2: el
  # prorrateo del art. 61.1.ª LIRPF deja la mitad. 300 × 2 × 0,5 = 300,00.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.dependent_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Proration_Third_Exact:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Proration_Third_Exact:
  # Tres contribuyentes con derecho a la misma persona: 0,3333 (la fracción exacta
  # 1/3 no es representable en decimal). 300 × 1 × 0,3333 = 99,99, sin redondeo que
  # decidir.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.3333
  assertion result.dependent_disability_deduction = $99.99
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Proration_Third_Two_Dependents:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Proration_Third_Two_Dependents:
  # 300 × 2 × 0,3333 = 199,98 exacto. El prorrateo se aplica a la cuantía ya
  # multiplicada por el número de personas, no persona a persona.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.3333
  assertion result.dependent_disability_deduction = $199.98
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Single_Rounding_Half_Cent:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Single_Rounding_Half_Cent:
  # Redondeo único (ADR 003 §3.d.1): 300 × 1 × 0,33335 = 100,005 → 100,01, el medio
  # céntimo se redondea alejándose de cero (Fiscal_types §4.2). Una implementación
  # que truncara daría 100,00.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.33335
  assertion result.dependent_disability_deduction = $100.01
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Single_Rounding_Two_Dependents:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Single_Rounding_Two_Dependents:
  # Redondeo único frente a redondeo por persona: 300 × 2 × 0,33335 = 600 × 0,33335
  # = 200,01. Redondear primero los 100,005 de una persona y duplicar daría 200,02;
  # el ADR 003 §3.d.1 manda una sola conversión a money, así que 200,01.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.33335
  assertion result.dependent_disability_deduction = $200.01
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Proration_Zero:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Proration_Zero:
  # Fracción de prorrateo a 0,0: 300 × 2 × 0,0 = 0,00. Es la evidencia de
  # zero_divisor del ticket: `proration_share` es el único campo de la composición
  # que haría de denominador, y se lleva a cero.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0
  assertion result.dependent_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Proration_Clamp_Above:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Proration_Clamp_Above:
  # Fracción fuera de dominio por arriba: 1,5 se acota a 1,0 (ADR 003 §3.e.2), así
  # que 300 × 2 × 1,0 = 600,00 y no 900,00.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.5
  assertion result.dependent_disability_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Proration_Clamp_Below:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Proration_Clamp_Below:
  # Fracción fuera de dominio por abajo: -0,5 se acota a 0,0 (ADR 003 §3.e.2), así
  # que 300 × 2 × 0,0 = 0,00 y nunca una deducción negativa (ADR 003 §4.1).
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals -0.5
  assertion result.dependent_disability_deduction = $0.00
```

## 8. Bases negativas (clase `negative_money`)

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Negative_Bases:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Negative_Bases:
  # Las dos bases negativas entran en la suma con su signo: -1.000,00 + -2.000,00
  # = -3.000,00 <= 27.000,00, así que el art. 13.2 se cumple. La deducción sigue
  # siendo la cuantía legal íntegra, nunca un importe negativo: 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Negative_Base_Compensates_At:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Negative_Base_Compensates_At:
  # La suma es algebraica: -10.000,00 + 37.000,00 = 27.000,00, exactamente el umbral
  # individual, así que cumple y la deducción es 300,00 aunque la base del ahorro
  # por sí sola supere el umbral.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $37,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art4_Negative_Base_Compensates_Over:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art4_Negative_Base_Compensates_Over:
  # El céntimo que rompe el umbral con una base negativa: -10.000,00 + 37.000,01
  # = 27.000,01 > 27.000,00. 0,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $37,000.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art5_Negative_Bases:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art5_Negative_Bases:
  # Con bases negativas (-1.000,00 + -2.000,00 = -3.000,00) el límite se cumple y
  # la cuantía por persona no se altera: 300 × 1 × 1,0 = 300,00.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Negative_Bases:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Negative_Bases:
  # Contribuyente de 80 años sin estancia en centro residencial y con bases
  # negativas: -1.000,00 + -2.000,00 = -3.000,00 <= 27.000,00. Las dos cuantías del
  # art. 6 se devuelven íntegras: 150,00 por el apartado 1 y 150 × 1 × 1,0 = 150,00
  # por el apartado 2 (un ascendiente).
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $150.00
```

## 9. Art. 6.1 — frontera de los 75 años

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Age_74:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Age_74:
  # Un año por debajo del umbral: 74 años. «mayores de 75 años» se modela como edad
  # cumplida >= 75 (ADR 002), así que con 74 no procede el apartado 1: 0,00. Sin
  # ascendientes, el apartado 2 también queda en 0,00.
  definition result.taxpayer_age equals 74
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Age_75_Exact:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Age_75_Exact:
  # El valor exacto del umbral: 75 años cumplidos a la fecha de devengo. El ADR 002
  # lee «mayor de 75 años» como >= 75, así que SÍ procede: 150,00.
  definition result.taxpayer_age equals 75
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Age_76:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Age_76:
  # Por encima del umbral: 76 años, 150,00. La cuantía no crece con la edad.
  definition result.taxpayer_age equals 76
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Age_75_Bases_At_Zero:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Age_75_Bases_At_Zero:
  # 75 años exactos con las dos bases a 0,00: 0,00 + 0,00 = 0,00 <= 27.000,00 y la
  # cuantía fija del art. 6.1 no se reduce: 150,00. Es también el escalón $0 de la
  # clase de importes del ticket.
  definition result.taxpayer_age equals 75
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```

## 10. Art. 6.3 — «más de treinta días naturales» y su excepción

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Days_29:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Days_29:
  # u - 1 día del umbral de 30 días naturales: 29 días de residencia en un Centro
  # Residencial de Mayores no son «más de treinta»: 150,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 29
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Days_30:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Days_30:
  # El valor exacto del umbral: 30 días naturales. «durante más de treinta días» es
  # > 30 (ADR 003 §1.1), así que 30 días no excluyen: 150,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 30
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Days_31:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Days_31:
  # u + 1 día: 31 días naturales ya son «más de treinta» y el art. 6.3 excluye la
  # deducción del apartado 1 cuando no hay convalecencia acreditada: 0,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 31
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Days_31_Convalescence:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Days_31_Convalescence:
  # La excepción del art. 6.3 prevalece sobre la exclusión: 31 días, pero estancia
  # temporal por convalecencia acreditada por el SESCAM, así que la deducción
  # procede: 150,00. Mismo número de días que el caso anterior y distinto resultado.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 31
  definition result.taxpayer_temporary_stay_for_convalescence equals true
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Days_90_Convalescence:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Days_90_Convalescence:
  # La excepción no tiene tope de días en el texto: 90 días de estancia temporal por
  # convalecencia acreditada siguen sin romper el derecho: 150,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 90
  definition result.taxpayer_temporary_stay_for_convalescence equals true
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Days_365:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Days_365:
  # Todo el período impositivo en el centro residencial sin convalecencia: supera
  # los treinta días con holgura y el art. 6.3 excluye: 0,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 365
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Age_75_Days_31:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Age_75_Days_31:
  # Las dos fronteras a la vez: 75 años exactos (cumple el apartado 1) y 31 días sin
  # convalecencia (el art. 6.3 excluye). Manda la exclusión: 0,00.
  definition result.taxpayer_age equals 75
  definition result.taxpayer_days_in_residential_care_home equals 31
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
```

## 11. Art. 6.1 — el límite del art. 13.2

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Individual_Limit_Under:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Individual_Limit_Under:
  # u - 0,01 del umbral individual: 20.000,00 + 6.999,99 = 26.999,99. Cumple: 150,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Individual_Limit_At:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Individual_Limit_At:
  # u del umbral individual: 27.000,00 + 0,00 = 27.000,00 <= 27.000,00. Cumplen las
  # dos cuantías del art. 6: 150,00 del apartado 1 y 150 × 2 × 1,0 = 300,00 del 2.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Individual_Limit_Over:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Individual_Limit_Over:
  # u + 0,01 del umbral individual: 27.000,00 + 0,01 = 27.000,01. Falla el art. 13.2
  # y caen las DOS cuantías del art. 6: 0,00, también la del apartado 2.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Joint_Limit_Under:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Joint_Limit_Under:
  # u - 0,01 del umbral de la conjunta: 20.000,00 + 15.999,99 = 35.999,99. Cumple:
  # 150,00 y 150 × 1 × 1,0 = 150,00.
  definition result.taxpayer_age equals 76
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,999.99
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Joint_Limit_At:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Joint_Limit_At:
  # u del umbral de la conjunta: 20.000,00 + 16.000,00 = 36.000,00. Cumple: 150,00
  # del apartado 1 y 150,00 del apartado 2.
  definition result.taxpayer_age equals 76
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $16,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Joint_Limit_Over:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Joint_Limit_Over:
  # u + 0,01 del umbral de la conjunta: 36.000,01 > 36.000,00. 0,00 en las dos.
  definition result.taxpayer_age equals 76
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $16,000.01
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Joint_Above_Individual_Limit:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Joint_Above_Individual_Limit:
  # 27.000,01 en tributación conjunta: por encima del umbral individual y por debajo
  # del de la conjunta, así que aplica: 150,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```

## 12. Art. 6.2 — cuidado de ascendientes: cuantía por persona y prorrateo

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Two_Ascendants_Young_Taxpayer:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Two_Ascendants_Young_Taxpayer:
  # El apartado 2 no exige que el contribuyente sea mayor de 75: un contribuyente de
  # 40 años con dos ascendientes que causan derecho cobra 150 × 2 × 1,0 = 300,00 y
  # nada por el apartado 1: 0,00.
  definition result.taxpayer_age equals 40
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Single_Ascendant:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Single_Ascendant:
  # Un solo ascendiente: 150 × 1 × 1,0 = 150,00.
  definition result.taxpayer_age equals 40
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.elderly_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Zero_Ascendants:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Zero_Ascendants:
  # Ningún ascendiente que cause derecho: 150 × 0 × 1,0 = 0,00. El contribuyente se
  # pone en la frontera de los 75 años para que solo pueda fallar la cuantía del 6.2.
  definition result.taxpayer_age equals 75
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Proration_Half:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Proration_Half:
  # Prorrateo del art. 13.4, párrafo segundo, que nombra expresamente el art. 6.2:
  # con la mitad de la proporción, 150 × 1 × 0,5 = 75,00.
  definition result.taxpayer_age equals 40
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.elderly_care_deduction = $75.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Proration_Third_Three:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Proration_Third_Three:
  # 150 × 3 × 0,3333 = 149,985 → 149,99 con el redondeo único y el medio céntimo
  # alejándose de cero (ADR 003 §3.d.1 y Fiscal_types §4.2).
  definition result.taxpayer_age equals 40
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 3
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.3333
  assertion result.elderly_care_deduction = $149.99
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Proration_Third_Two:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Proration_Third_Two:
  # 150 × 2 × 0,3333 = 99,99 exacto, sin redondeo que decidir.
  definition result.taxpayer_age equals 40
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.3333
  assertion result.elderly_care_deduction = $99.99
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Proration_Zero:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Proration_Zero:
  # Fracción a 0,0: 150 × 2 × 0,0 = 0,00. Segunda evidencia de la clase
  # zero_divisor, sobre el otro scope que prorratea.
  definition result.taxpayer_age equals 40
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0
  assertion result.elderly_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Proration_Clamp_Above:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Proration_Clamp_Above:
  # Fracción 2,0 acotada a 1,0 (ADR 003 §3.e.2): 150 × 1 × 1,0 = 150,00 y no 300,00.
  definition result.taxpayer_age equals 40
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 2.0
  assertion result.elderly_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art6_Care_Proration_Clamp_Below:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Oracle_Art6_Care_Proration_Clamp_Below:
  # Fracción -0,5 acotada a 0,0: 150 × 2 × 0,0 = 0,00, nunca un importe negativo.
  definition result.taxpayer_age equals 40
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals -0.5
  assertion result.elderly_care_deduction = $0.00
```

## 13. Las incompatibilidades del art. 13.3.d) y e) son del llamador

El art. 13.3.d) declara incompatibles las deducciones de los arts. 4 y 5 «respecto de una misma
persona» y el art. 13.3.e) las del art. 6 con las de los arts. 4 y 5 «respecto de la misma persona
mayor de 75 años». Ninguna de esas identidades está en la interfaz congelada: los scopes reciben
cuantías, edades y contadores, no personas. La prelación la resuelve el llamador entregando cero en la
deducción que cede (ADR 004 §2 y `incompatibilities` del fragmento), y estos dos casos fijan que el
módulo devuelve el importe legal completo de cada scope a la vez, sin `Conflict` y sin elegir.

```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art13_3d_Both_Computed:
  output taxpayer scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
  output dependent scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Oracle_Art13_3d_Both_Computed:
  # Art. 13.3.d): un contribuyente con grado del 65 % y un descendiente con grado del
  # 65 % dan 300,00 por el art. 4 y 300 × 1 × 1,0 = 300,00 por el art. 5. La
  # incompatibilidad «respecto de una misma persona» no puede aplicarse aquí: son
  # personas distintas, y en ningún caso la decide el scope.
  definition taxpayer.taxpayer_disability_level equals AtLeast65
  definition taxpayer.general_tax_base equals $10,000.00
  definition taxpayer.savings_tax_base equals $0.00
  definition taxpayer.filing_mode equals Individual
  definition dependent.dependents_with_disability_at_least_65 equals 1
  definition dependent.general_tax_base equals $10,000.00
  definition dependent.savings_tax_base equals $0.00
  definition dependent.filing_mode equals Individual
  definition dependent.proration_share equals 1.0
  assertion taxpayer.taxpayer_disability_deduction = $300.00
  assertion dependent.dependent_disability_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CM04_Oracle_Art13_3e_Elderly_And_Disability_Computed:
  output elderly scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
  output taxpayer scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Oracle_Art13_3e_Elderly_And_Disability_Computed:
  # Art. 13.3.e): una persona de 80 años con grado del 65 % que es contribuyente. El
  # scope de mayores devuelve 150,00 del apartado 1 (0 días de residencia en centro)
  # y el del art. 4 devuelve 300,00; el art. 13.3.e) reserva al llamador la elección
  # cuando es «la misma persona mayor de 75 años», y el scope no la hace.
  definition elderly.taxpayer_age equals 80
  definition elderly.taxpayer_days_in_residential_care_home equals 0
  definition elderly.taxpayer_temporary_stay_for_convalescence equals false
  definition elderly.ascendants_over_75_generating_deduction equals 0
  definition elderly.general_tax_base equals $10,000.00
  definition elderly.savings_tax_base equals $0.00
  definition elderly.filing_mode equals Individual
  definition elderly.proration_share equals 1.0
  definition taxpayer.taxpayer_disability_level equals AtLeast65
  definition taxpayer.general_tax_base equals $10,000.00
  definition taxpayer.savings_tax_base equals $0.00
  definition taxpayer.filing_mode equals Individual
  assertion elderly.taxpayer_over_75_deduction = $150.00
  assertion elderly.elderly_care_deduction = $0.00
  assertion taxpayer.taxpayer_disability_deduction = $300.00
```

## 14. Lo que este ticket no prueba, y por qué

1. **Escala autonómica y columna «Cuota íntegra».** Los artículos 4, 5 y 6 son cuantías fijas (300 y
   150 euros) que se restan de la cuota íntegra autonómica (art. 77.1.b LIRPF): el ticket no contiene
   ninguna escala, así que no hay tramos que probar en sus límites ni columna del BOE que cerrar. Esa
   comprobación es del ticket de la escala de Castilla-La Mancha
   (`test_castilelamancha_scale_oracle.catala_en.md`, art. 13 bis).
2. **`empty_and_singleton_list` y `boundary_dates`** no se declaran en este ticket y no hay en los tres
   scopes ninguna entrada de tipo lista ni de tipo `date`: las entradas son un grado de discapacidad,
   una edad y un número de días (enteros), tres importes, una modalidad de tributación, un booleano y
   una fracción. El «vacío» y el «uno» se prueban igual sobre los contadores de personas (§6 y §12:
   `0` y `1`), sin lista que construir.
3. **`zero_divisor` sin divisor explícito.** Ningún artículo divide: la cuantía se multiplica por un
   contador entero y por la fracción de prorrateo, y el llamador entrega la fracción ya resuelta, no
   un número de contribuyentes por el que dividir. La clase se cubre por donde el cero podría colarse
   en la composición: `proration_share = 0.0` en los dos scopes que prorratean (§7 y §12) y los
   contadores de personas a `0` (§6 y §12), que es lo que un reparto por persona habría usado como
   denominador.
4. **El prorrateo del art. 13.4 no se recalcula.** El texto remite a las normas del art. 61.1.ª LIRPF y
   la fracción llega como `proration_share`; el módulo no cuenta contribuyentes ni decide quién cumple
   el art. 13.2 de los demás. Lo que sí se prueba es que la fracción se acota en `[0, 1]` y que la
   cadena se redondea una sola vez.
5. **La interacción entre `taxpayer_days_in_residential_care_home` y la cuantía del art. 6.2 no se fija
   aquí.** El art. 6.3 habla de la residencia de «los mayores de 75 años que generen el derecho», que
   en el apartado 2 son los ascendientes, mientras que la única entrada de días de la spec es la del
   contribuyente; el fragmento resuelve el caso del ascendiente por la vía del contador
   (`ascendants_over_75_generating_deduction`, que ya excluye a los residentes). Los casos del art. 6.2
   se escriben con `taxpayer_days_in_residential_care_home = 0` para no forzar una lectura que la
   interfaz congela de forma ambigua: queda como duda abierta en el cierre, sin aserción sobre el
   contribuyente residente con un ascendiente a su cargo.
6. **El art. 4 exige también el derecho al mínimo por discapacidad del contribuyente** y la spec no lo
   recibe como entrada. Bajo el art. 60.1 y 60.1.2.º LIRPF ese derecho acompaña siempre al grado del
   33 % o superior, así que el 65 % ya lo arrastra y no hay combinación legal que probar sin él
   (§1.10).
