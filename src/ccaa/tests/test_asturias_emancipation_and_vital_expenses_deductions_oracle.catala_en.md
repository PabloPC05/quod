> Using Asturias_emancipation_and_vital_expenses_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-15 Emancipación de jóvenes y gastos vitales de los contribuyentes de hasta 35 años (arts. 14 terdecies y 14 sexdecies)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo **14 terdecies** (líneas 737-749) y artículo
**14 sexdecies** (líneas 765-791). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/asturias.json`, con huella
`133e7b8c6c5d2f59f5d4c96b1e93663c87d0f046c3dfc6c1441c29ee146918f9`.

## 0. Texto de los dos artículos (cita literal)

### Artículo 14 terdecies (líneas 737-749)

```text
###### Artículo 14 terdecies. Deducción por emancipación de jóvenes de hasta 35 años de edad.

1\. Los contribuyentes de hasta 35 años de edad que se emancipen durante el ejercicio impositivo podrán aplicar una deducción de hasta 1.000 euros.

2\. Se entenderá que se lleva a cabo la emancipación en el ejercicio en que el contribuyente deja de convivir con sus ascendientes y traslada su domicilio a una nueva vivienda habitual situada en el Principado de Asturias que ocupará en régimen de propiedad o arrendamiento. Se perderá el derecho de deducción en el supuesto en el que el contribuyente retorne al hogar familiar antes de que transcurran tres años.

3\. La deducción podrá aplicarse una única vez en el ejercicio en que se lleve a cabo la primera emancipación.

4\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta.

5\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

> <small>Se añade por el art. 38.18 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>
```

### Artículo 14 sexdecies (líneas 765-791)

```text
###### Artículo 14 sexdecies. Deducción por los gastos vitales en que incurran los contribuyentes de hasta 35 años.

1\. Los contribuyentes de hasta 35 años de edad cuya base imponible no resulte superior a 28.000 euros anuales, podrán deducirse el importe de las cantidades satisfechas en concepto de:

a) Gastos de vivienda y suministros asociados a la misma.

b) Gastos educativos.

c) Gastos de transporte y movilidad.

d) Gastos en tecnología.

e) Gastos deportivos.

f) Gastos culturales.

2\. El importe máximo de la deducción será de:

2.000 euros para los contribuyentes de hasta 25 años.

1.500 euros para los contribuyentes con edades comprendidas entre los 26 y los 30 años.

1.000 euros para los contribuyentes con edades comprendidas entre los 30 y los 35 años.

3\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

> <small>Se añade por el 39.6 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no resulte superior a» / «no resulte superior a … anuales» → `<= U`** (ADR 003 §1.1, fila
   «no supere U / no exceda U / sin exceder U / hasta U»). El valor exacto del umbral **da derecho**
   a la deducción y el céntimo de exceso lo retira: 35.000,00 y 45.000,00 cumplen el art. 14
   terdecies.4 y 28.000,00 cumple el art. 14 sexdecies.1; 35.000,01, 45.000,01 y 28.000,01 no.
2. **La «base imponible» del umbral es la suma de la base general y la del ahorro.** Los dos *scopes*
   reciben `general_tax_base` y `savings_tax_base` y no una sola base: la «base imponible» del IRPF
   es la suma de las dos (art. 48 LIRPF) y el ADR 007 §7 lo fija para el 28.000 del art. 14
   sexdecies.1 con las casillas [0435] y [0460] del Manual. Los casos de §5 y §10 comprueban además
   que **la suma es la que se compara**: dos bases cada una por debajo del umbral pueden superarlo y
   retirar la deducción.
3. **Los umbrales de renta del art. 14 terdecies.4 son excluyentes por modalidad.** 35.000 euros «en
   tributación individual» y 45.000 «en tributación conjunta»: el de la conjunta no sirve en la
   individual (§5.6 y §6.6) ni al revés (§6.7). El art. 14 sexdecies.1, en cambio, **no distingue**
   modalidad: el umbral de 28.000 es uno solo, por declaración, en individual y en conjunta
   (ADR 007 §7; §10.6 y §11 lo fijan).
4. **«de hasta 35 años de edad» → `completed_age <= 35`** («hasta U» → `<= U`, ADR 003 §1.1), con la
   edad en años cumplidos del contribuyente (`Fiscal_types.CompletedAge`, ADR 002 y ADR 003 §1.3).
   Quien tiene 35 años cumplidos entra; quien tiene 36 en la fecha que mide cada *scope*, no.
5. **La edad del art. 14 terdecies se mide en la fecha de la emancipación, no en la del devengo**
   (precisión del Manual práctico de Renta 2025 recogida en la spec congelada: la deducción se aplica
   también en el ejercicio en que se cumplen los 36 años si la emancipación y los gastos son
   anteriores). Por eso el *scope* recibe `taxpayer_age_at_emancipation`: 35 a la emancipación da
   derecho aunque el contribuyente cumpla 36 dentro del ejercicio (§7.5) y 36 a la emancipación no lo
   da (§7.6).
6. **Los tramos del art. 14 sexdecies.2 se miden por la menor edad cumplida del período**
   (`youngest_completed_age_in_period`), y la escala de importes máximos queda así:

   | Menor edad cumplida | Texto del BOE | Importe máximo |
   | ---: | :--- | ---: |
   | 18 | «2.000 euros para los contribuyentes de hasta 25 años» | `$2,000.00` |
   | 25 | «hasta 25 años» (`<= 25`) | `$2,000.00` |
   | 26 | «entre los 26 y los 30 años» | `$1,500.00` |
   | 30 | solape de «entre los 26 y los 30» y «entre los 30 y los 35» | `$1,500.00` |
   | 31 | «entre los 30 y los 35 años» | `$1,000.00` |
   | 35 | «hasta 35 años» y «entre los 30 y los 35 años» (`<= 35`) | `$1,000.00` |
   | 36 | fuera de «de hasta 35 años de edad» (art. 14 sexdecies.1) | `$0.00` |

   «Entre los 26 y los 30 años» es un rango de enteros cerrado por los dos extremos (ADR 003 §1.1,
   fila «edad comprendida entre 18 y 35 años»). El año 30 pertenece a los dos tramos y la spec
   congelada aplica el importe máximo **de mayor cuantía**, de modo que 30 años → `$1,500.00` y no
   `$1,000.00` (§9.4). Es la duda D-AS-04 del Planner.
7. **La deducción es el importe de los gastos acotado por el máximo**, no el máximo en todo caso:
   `importe = min(gastos, máximo)` con suelo `$0` en cada sumando (ADR 003 §4.1). «podrán deducirse
   el importe de las cantidades satisfechas» (art. 14 sexdecies.1) y «una deducción de hasta 1.000
   euros» (art. 14 terdecies.1) son un techo, no una cuantía fija: 1.200,00 de gastos con tope de
   1.500,00 dan `$1,200.00` (§11.4), y 1.200,00 de gastos con tope de 1.000,00 dan `$1,000.00`
   (§4.4).
8. **Ningún caso depende de un redondeo.** Los únicos operandos de los dos *scopes* son un techo y un
   suelo sobre `money`, sin porcentajes, prorrateos ni divisiones: `min(gastos, techo)` con suelo
   `$0`. Todos los valores esperados son por eso exactos al céntimo y ninguna frontera se desplaza
   por redondeo (ADR 003 §3.d, redondeo único, se cumple con no haber ninguna operación que redondear).
9. **Suelo `$0` en la deducción** (ADR 003 §4.1): unos gastos negativos son un dato fuera de dominio
   y una deducción que minora la cuota no puede ser negativa (§8.3, §8.4, §13.4). Una base imponible
   negativa, en cambio, se suma con su signo y **no** anula la deducción, porque `-1.000,00` no es
   superior a 35.000,00 ni a 28.000,00 (§8.5, §13.5): es la misma lectura que el ADR 003 §1.1 aplica
   a todos los umbrales y no hay en el texto ninguna regla que convierta una base negativa en cero.
10. **Clases de entrada del ticket.** `negative_money` se cubre con gastos negativos (§8.3, §8.4,
    §13.4) y con bases negativas (§8.5, §13.5). `zero_divisor` se cubre con `$0.00` literal en
    `general_tax_base` (§8.1, §13.1 y §14.1), que es el campo que `scripts/check_boundaries.py`
    reconoce como divisor por su nombre (`…base`); ninguno de los dos *scopes* divide —no hay
    porcentaje, prorrateo ni cuota íntegra—, de modo que el cero se prueba además en el resto de
    campos de dinero (`$0.00` de gastos en §3.1, §12.1 y §14.2) y en el campo entero (`0` años,
    §9.8). Las clases `empty_and_singleton_list` y `boundary_dates` no están declaradas en el ticket
    y no pueden tener evidencia: la `catala-metadata` congelada no recibe ninguna lista ni ninguna
    fecha (la edad entra ya resuelta como entero, ADR 003 §1.3).
11. **No hay escala autonómica en estos dos artículos y por eso no se prueba ninguna.** Los arts. 14
    terdecies y 14 sexdecies son deducciones sobre bases imponibles, no sobre una cuota íntegra: el
    módulo no recibe cuota íntegra ni tramos de base liquidable y no le corresponde la coherencia de
    la columna «Cuota íntegra» de ninguna tabla del BOE. La escala del Principado (art. 12) es de
    W2-AS-01 (`Asturias_scale`) y la cuota íntegra autonómica, de W2-AS-20 (`Asturias_tax_liability`);
    la frontera «el límite pertenece al tramo inferior» (ADR 003 §1.2) no tiene aquí ningún tramo
    sobre el que aplicarse.
12. **No hay `label` ni `exception` que encadenar.** Los requisitos de los dos artículos son
    acumulativos —edad, umbral de renta y hecho de la emancipación— y ninguno prevalece sobre otro:
    el orden en que fallen no cambia el resultado, que es `$0.00` en todos los casos. La prueba de que
    el modelo no inventa una prelación es que cada caso con un requisito fallido lo falla **en
    solitario** y con los demás cumplidos (§5.5, §6.5, §7.6, §9.7, §10.5).
13. **Hechos que acredita el llamador y que la *metadata* congelada no recibe como entrada.** Que la
    emancipación se haya producido en el ejercicio, que el domicilio esté en el Principado de
    Asturias, que no haya retorno al hogar familiar antes de tres años (art. 14 terdecies.2), que sea
    la primera emancipación y se aplique una única vez (art. 14 terdecies.3), que los gastos sean de
    las letras a) a f) del art. 14 sexdecies.1 y que haya factura (arts. 14 terdecies.5 y 14
    sexdecies.3) son hechos constitutivos: quien invoca el *scope* afirma que concurren (ADR 003
    §4.4). No hay campo donde hacerlos fallar y este fichero no los prueba.

## 2. Aritmética a mano de los dos artículos

| Scope | Fórmula | Techo | Suelo |
| :--- | :--- | ---: | ---: |
| `AsturiasEmancipationDeduction` | `min(emancipation_expenses, $1,000.00)` si `suma <= 35.000` (individual) o `<= 45.000` (conjunta) **y** `taxpayer_age_at_emancipation <= 35`; si no, `$0.00` | `$1,000.00` | `$0.00` |
| `AsturiasVitalExpensesDeduction` | `min(vital_expenses, máximo(menor edad))` si `suma <= 28.000`; si no, `$0.00` | `$2,000.00` / `$1,500.00` / `$1,000.00` según tramo | `$0.00` |

donde `suma = general_tax_base + savings_tax_base` y `máximo(menor edad)` es la tabla de §1.6.

## 3. Art. 14 terdecies.1 — techo de `$1,000.00` (frontera `u − 0,01`, `u`, `u + 0,01`)

Base imponible muy por debajo del umbral (10.000,00 + 0,00 = 10.000,00) y 30 años a la emancipación:
el único límite que actúa es el techo del art. 14 terdecies.1.

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Cap_Under_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Cap_Under_By_One_Cent:
  # u - 0,01 del techo de 1.000: gastos 999,99; 10.000,00 + 0,00 = 10.000,00 cumple
  # el umbral de 35.000 en individual y 30 años <= 35. min(999,99; 1.000,00) = 999,99.
  definition result.emancipation_expenses equals $999.99
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Cap_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Cap_At:
  # u del techo de 1.000: gastos 1.000,00; min(1.000,00; 1.000,00) = 1.000,00.
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Cap_Over_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Cap_Over_By_One_Cent:
  # u + 0,01 del techo: gastos 1.000,01; el techo muerde y la deducción es 1.000,00,
  # no 1.000,01.
  definition result.emancipation_expenses equals $1,000.01
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Cap_Biting_Far_Above:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Cap_Biting_Far_Above:
  # Gastos de 6.000,00 con techo de 1.000,00: la deducción es 1.000,00 y no el 100 %
  # de los gastos. «una deducción de hasta 1.000 euros».
  definition result.emancipation_expenses equals $6,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Below_Cap_Not_Rounded_Up:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Below_Cap_Not_Rounded_Up:
  # Gastos de 1.234,56 con techo de 1.000,00: 1.000,00. El caso existe para que la
  # frontera del techo se vea con un importe que no es múltiplo de 100.
  definition result.emancipation_expenses equals $1,234.56
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

## 4. Art. 14 terdecies.1 — gastos por debajo del techo: `min(gastos, techo)` no es el techo

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Expenses_Below_Cap_Exact:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Expenses_Below_Cap_Exact:
  # Gastos 800,00 < 1.000,00: la deducción es el importe satisfecho, 800,00, no el techo.
  definition result.emancipation_expenses equals $800.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Expenses_Below_Cap_Cents:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Expenses_Below_Cap_Cents:
  # Gastos 750,25 < 1.000,00: se deducen los céntimos también, 750,25.
  definition result.emancipation_expenses equals $750.25
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $750.25
```

## 5. Art. 14 terdecies.4 — umbral de `$35,000.00` en tributación individual

La suma se reparte entre las dos bases (30.000,00 + la base del ahorro) para probar que el módulo
suma las dos, y luego se concentra en un solo campo.

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Individual_Limit_Under:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Individual_Limit_Under:
  # u - 0,01 del umbral de 35.000: 30.000,00 + 4.999,99 = 34.999,99, no es superior
  # a 35.000, así que el requisito se cumple. Gastos 2.000,00 con techo 1.000,00 =
  # 1.000,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Individual_Limit_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Individual_Limit_At:
  # u del umbral de 35.000: 30.000,00 + 5.000,00 = 35.000,00 exacto. «No resulte
  # superior a» es <= (ADR 003 §1.1), así que cumple. Deducción 1.000,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Individual_Limit_Over:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Individual_Limit_Over:
  # u + 0,01 del umbral de 35.000: 30.000,00 + 5.000,01 = 35.000,01 sí es superior.
  # Mismos gastos y misma edad que los dos casos anteriores, deducción 0,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Individual_Sum_Under_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Individual_Sum_Under_One_Cent:
  # Suma en un solo campo: 34.999,99 + 0,00 = 34.999,99, un céntimo por debajo del
  # umbral. Deducción 1.000,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Individual_Sum_Exact:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Individual_Sum_Exact:
  # Suma en un solo campo: 35.000,00 + 0,00 = 35.000,00 exacto, que sí cumple.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Individual_Sum_Over_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Individual_Sum_Over_One_Cent:
  # Suma en un solo campo: 35.000,01 + 0,00 = 35.000,01, un céntimo por encima del
  # umbral de la individual. Deducción 0,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Individual_Sum_Two_Bases_Over:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Individual_Sum_Two_Bases_Over:
  # Cada base por debajo del umbral, la suma por encima: 20.000,00 + 15.000,01 =
  # 35.000,01. Prueba que se compara la suma y no cada base. Deducción 0,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

## 6. Art. 14 terdecies.4 — umbral de `$45,000.00` en tributación conjunta y exclusividad por modalidad

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Joint_Limit_Under:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Joint_Limit_Under:
  # u - 0,01 del umbral de 45.000: 40.000,00 + 4.999,99 = 44.999,99. Deducción
  # 1.000,00 (gastos 2.000,00 acotados por el techo).
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Joint_Limit_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Joint_Limit_At:
  # u del umbral de 45.000: 40.000,00 + 5.000,00 = 45.000,00 exacto, que sí cumple.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Joint_Limit_Over:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Joint_Limit_Over:
  # u + 0,01 del umbral de 45.000: 40.000,00 + 5.000,01 = 45.000,01 no cumple.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Joint_Sum_Under_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Joint_Sum_Under_One_Cent:
  # Suma en un solo campo: 44.999,99 + 0,00 = 44.999,99. Deducción 1.000,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Joint_Sum_Exact:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Joint_Sum_Exact:
  # Suma en un solo campo: 45.000,00 + 0,00 = 45.000,00 exacto, que sí cumple.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Joint_Sum_Over_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Joint_Sum_Over_One_Cent:
  # Suma en un solo campo: 45.000,01 + 0,00 = 45.000,01, un céntimo por encima del
  # umbral de la conjunta. Deducción 0,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Individual_No_Joint_Extension:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Individual_No_Joint_Extension:
  # 40.000,00 + 0,00 = 40.000,00 en declaración INDIVIDUAL: por encima de 35.000 y por
  # debajo de 45.000. El umbral de la conjunta no se extiende a la individual: 0,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Joint_Uses_Joint_Threshold:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Joint_Uses_Joint_Threshold:
  # 30.000,01 + 0,00 = 30.000,01 en CONJUNTA: por encima del umbral individual y muy
  # por debajo del de la conjunta, así que la rama Joint aplica el de 45.000 y la
  # deducción es 1.000,00.
  definition result.emancipation_expenses equals $2,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.emancipation_deduction = $1,000.00
```

## 7. Art. 14 terdecies.1 — frontera de edad `35 / 36 años`

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Age_35_At_Emancipation:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Age_35_At_Emancipation:
  # 35 años cumplidos a la emancipación: «de hasta 35 años de edad» es <= 35, así que
  # entra. Gastos 1.500,00 con techo 1.000,00 = 1.000,00.
  definition result.emancipation_expenses equals $1,500.00
  definition result.taxpayer_age_at_emancipation equals 35
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Age_34_At_Emancipation:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Age_34_At_Emancipation:
  # 34 años a la emancipación, un año por debajo de la frontera: entra. Gastos
  # 400,00 < 1.000,00 = 400,00.
  definition result.emancipation_expenses equals $400.00
  definition result.taxpayer_age_at_emancipation equals 34
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Age_36_At_Emancipation:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Age_36_At_Emancipation:
  # 36 años CUMPLIDOS A LA EMANCIPACIÓN, un año por encima de la frontera: fuera de
  # «de hasta 35 años de edad». Mismos gastos y misma base que §7.1 y 0,00.
  definition result.emancipation_expenses equals $1,500.00
  definition result.taxpayer_age_at_emancipation equals 36
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Age_36_Far_Above:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Age_36_Far_Above:
  # 40 años a la emancipación y una base mínima: el requisito que falla es solo el de
  # edad, y la deducción es 0,00.
  definition result.emancipation_expenses equals $900.00
  definition result.taxpayer_age_at_emancipation equals 40
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Age_35_Manual_Year_Of_36:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Age_35_Manual_Year_Of_36:
  # Precisión del Manual práctico de Renta 2025 (spec congelada): la deducción se aplica
  # en el ejercicio en que el contribuyente cumple 36 años si la emancipación y los gastos
  # son anteriores. Con la edad medida a la emancipación, el campo vale 35 y con gastos
  # 1.200,00 la deducción es 1.000,00: el cumplimiento de los 36 dentro del ejercicio no
  # la retira.
  definition result.emancipation_expenses equals $1,200.00
  definition result.taxpayer_age_at_emancipation equals 35
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

## 8. Suelo `$0`, clases de entrada y cero de los divisores (scope de emancipación)

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Two_Zero_Bases_Zero_Divisor:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Two_Zero_Bases_Zero_Divisor:
  # zero_divisor: 0,00 + 0,00 = 0,00 no es superior a 35.000, así que el requisito se
  # cumple sin ninguna división de por medio. Gastos 750,00 con techo 1.000,00 = 750,00.
  definition result.emancipation_expenses equals $750.00
  definition result.taxpayer_age_at_emancipation equals 28
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Savings_Zero_Only:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Savings_Zero_Only:
  # Base del ahorro a 0,00 con la general en 12.000,00: 12.000,00 cumple el umbral y la
  # deducción es el importe íntegro de los gastos, 1.000,00.
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 29
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Negative_Expenses_Floor:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Negative_Expenses_Floor:
  # negative_money: gastos de -500,00, dato fuera de dominio. Una deducción que minora la
  # cuota no puede ser negativa (ADR 003 §4.1): min(-500,00; 1.000,00) acotado en 0,00.
  definition result.emancipation_expenses equals -$500.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Negative_Expenses_One_Cent_Floor:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Negative_Expenses_One_Cent_Floor:
  # negative_money en el otro extremo de la frontera del suelo: gastos de -0,01 dan 0,00.
  definition result.emancipation_expenses equals -$0.01
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Zero_Expenses:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Zero_Expenses:
  # Gastos de 0,00 con todos los requisitos cumplidos: no hay cantidad satisfecha que
  # deducir, 0,00.
  definition result.emancipation_expenses equals $0.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_One_Cent_Expenses:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_One_Cent_Expenses:
  # El punto superior de la frontera del 0: 0,01 de gastos da 0,01 de deducción.
  definition result.emancipation_expenses equals $0.01
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Negative_Base_Keeps_Deduction:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Negative_Base_Keeps_Deduction:
  # Base general negativa (-1.000,00) y base del ahorro a 0,00: -1.000,00 no es superior a
  # 35.000, así que el requisito se cumple y la deducción es min(1.200,00; 1.000,00) =
  # 1.000,00. Una base negativa fuera de dominio no anula la deducción (ADR 003 §1.1).
  definition result.emancipation_expenses equals $1,200.00
  definition result.taxpayer_age_at_emancipation equals 33
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_terdecies_Both_Requirements_Fail:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_Oracle_Asturias_14_terdecies_Both_Requirements_Fail:
  # Los dos requisitos fallan a la vez —36 años a la emancipación y 60.000,00 de base
  # individual— y la deducción sigue siendo 0,00: no hay prelación entre ellos ni
  # conflicto que resolver.
  definition result.emancipation_expenses equals $2,500.00
  definition result.taxpayer_age_at_emancipation equals 36
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.emancipation_deduction = $0.00
```

## 9. Art. 14 sexdecies.2 — tramos de edad y su importe máximo

Gastos altos (3.000,00) en todos los casos, para que el importe máximo de cada tramo sea el que
decide el resultado.

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_17_Under_25:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_17_Under_25:
  # 17 años: «2.000 euros para los contribuyentes de hasta 25 años» (<= 25). Gastos
  # 3.000,00 acotados en 2.000,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 17
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_25_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_25_At:
  # 25 años exactos: el tramo «hasta 25 años» es cerrado por arriba (<= 25), máx.
  # 2.000,00. Gastos 3.000,00 acotados en 2.000,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 25
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_26_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_26_At:
  # 26 años exactos: primer año de «entre los 26 y los 30 años», máx. 1.500,00. Gastos
  # 3.000,00 acotados en 1.500,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 26
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_29_Last_Of_Tramo:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_29_Last_Of_Tramo:
  # 29 años, un año antes del solape: máx. 1.500,00 y gastos 3.000,00 → 1.500,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 29
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_30_Overlap_Greater_Amount:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_30_Overlap_Greater_Amount:
  # 30 años: el BOE lo incluye en los dos tramos («entre los 26 y los 30» y «entre los 30
  # y los 35»). La lectura congelada da el importe máximo de mayor cuantía, 1.500,00: los
  # 3.000,00 de gastos se acotan en 1.500,00 y no en 1.000,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 30
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_31_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_31_At:
  # 31 años: ya solo el tramo «entre los 30 y los 35 años», máx. 1.000,00. Gastos
  # 3.000,00 acotados en 1.000,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 31
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_35_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_35_At:
  # 35 años exactos: último año de «hasta 35 años» y de «entre los 30 y los 35 años»,
  # máx. 1.000,00. Gastos 3.000,00 acotados en 1.000,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 35
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_36_Out_Of_Range:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_36_Out_Of_Range:
  # 36 años: fuera de «los contribuyentes de hasta 35 años de edad» del art. 14
  # sexdecies.1 y fuera del último tramo. Mismos gastos y misma base que §9.7 y 0,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 36
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Age_Zero_Integer:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Age_Zero_Integer:
  # El cero del campo entero (`definition … equals 0`) con gastos de 500,00: la menor edad
  # cumplida del período es 0 y el tramo «hasta 25 años» acota en 2.000,00, de modo que se
  # deducen los 500,00 íntegros. Es el cero del campo que no es divisor: el módulo no
  # divide por la edad.
  definition result.vital_expenses equals $500.00
  definition result.youngest_completed_age_in_period equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $500.00
```

## 10. Art. 14 sexdecies.1 — umbral de `$28,000.00` (uno solo, por declaración)

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Limit_Under_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Limit_Under_By_One_Cent:
  # u - 0,01 del umbral de 28.000: 26.000,00 + 1.999,99 = 27.999,99, no es superior.
  # Gastos 1.200,00 con tope del tramo 26-30 (27 años) de 1.500,00 = 1.200,00.
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $1,999.99
  assertion result.vital_expenses_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Limit_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Limit_At:
  # u del umbral de 28.000: 26.000,00 + 2.000,00 = 28.000,00 exacto, que sí cumple.
  # Deducción 1.200,00.
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $2,000.00
  assertion result.vital_expenses_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Limit_Over_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Limit_Over_By_One_Cent:
  # u + 0,01 del umbral de 28.000: 26.000,01 + 2.000,00 = 28.000,01 no cumple. Mismos
  # gastos y misma edad que los dos casos anteriores y deducción 0,00.
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $26,000.01
  definition result.savings_tax_base equals $2,000.00
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Sum_Under_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Sum_Under_One_Cent:
  # Suma en un solo campo: 27.999,99 + 0,00 = 27.999,99. Deducción 1.200,00.
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $27,999.99
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Sum_Exact:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Sum_Exact:
  # Suma en un solo campo: 28.000,00 + 0,00 = 28.000,00 exacto, que sí cumple.
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $28,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Sum_Over_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Sum_Over_One_Cent:
  # Suma en un solo campo: 28.000,01 + 0,00 = 28.000,01, un céntimo por encima. Deducción
  # 0,00.
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $28,000.01
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Sum_Two_Bases_Over:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Sum_Two_Bases_Over:
  # Dos bases cada una por debajo del umbral, la suma por encima: 20.000,00 + 8.000,01 =
  # 28.000,01. Deducción 0,00.
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $8,000.01
  assertion result.vital_expenses_deduction = $0.00
```

## 11. Art. 14 sexdecies.1 — umbral único por declaración: sin par 35.000 / 45.000

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_No_Joint_Relief_40k:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_No_Joint_Relief_40k:
  # Caso de control del ADR 007 §7: declaración conjunta con bases agregadas de
  # 40.000,00 (la del miembro de 27 años más la del de 40). El precepto no fija ningún
  # umbral de 45.000 para la conjunta, así que 40.000,00 > 28.000,00 retira la deducción
  # de toda la declaración: 0,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_ADR_Control_Case:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_ADR_Control_Case:
  # Caso de control numérico del ADR 007 §7, al céntimo: base general 26.000,00 y del
  # ahorro 2.000,00 (suma 28.000,00, justo en el límite), gastos 3.000,00 y 27 años → tope
  # del tramo 26-30 de 1.500,00; min(3.000,00; 1.500,00) = 1.500,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $2,000.00
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_ADR_Control_Over_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_ADR_Control_Over_One_Cent:
  # Frontera superior del mismo caso de control: base general 26.000,01 y del ahorro
  # 2.000,00 → 28.000,01, un céntimo por encima: 0,00.
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $26,000.01
  definition result.savings_tax_base equals $2,000.00
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Expenses_Not_Cap:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Expenses_Not_Cap:
  # Gastos 1.200,00 con tope de 1.500,00 (27 años): la deducción es el importe satisfecho,
  # 1.200,00, y no el tope. Misma base que el caso de control del ADR.
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $2,000.00
  assertion result.vital_expenses_deduction = $1,200.00
```

## 12. Art. 14 sexdecies.2 — frontera de cada importe máximo

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_2000_Under_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_2000_Under_By_One_Cent:
  # u - 0,01 del máximo de 2.000 (edad 25): gastos 1.999,99 → 1.999,99.
  definition result.vital_expenses equals $1,999.99
  definition result.youngest_completed_age_in_period equals 25
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_2000_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_2000_At:
  # u del máximo de 2.000: gastos 2.000,00 → 2.000,00.
  definition result.vital_expenses equals $2,000.00
  definition result.youngest_completed_age_in_period equals 25
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_2000_Over_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_2000_Over_By_One_Cent:
  # u + 0,01 del máximo de 2.000: gastos 2.000,01 acotados en 2.000,00.
  definition result.vital_expenses equals $2,000.01
  definition result.youngest_completed_age_in_period equals 25
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_1500_Under_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_1500_Under_By_One_Cent:
  # u - 0,01 del máximo de 1.500 (28 años): gastos 1.499,99 → 1.499,99.
  definition result.vital_expenses equals $1,499.99
  definition result.youngest_completed_age_in_period equals 28
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,499.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_1500_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_1500_At:
  # u del máximo de 1.500: gastos 1.500,00 → 1.500,00.
  definition result.vital_expenses equals $1,500.00
  definition result.youngest_completed_age_in_period equals 28
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_1500_Over_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_1500_Over_By_One_Cent:
  # u + 0,01 del máximo de 1.500: gastos 1.500,01 acotados en 1.500,00.
  definition result.vital_expenses equals $1,500.01
  definition result.youngest_completed_age_in_period equals 28
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_1000_Under_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_1000_Under_By_One_Cent:
  # u - 0,01 del máximo de 1.000 (33 años): gastos 999,99 → 999,99.
  definition result.vital_expenses equals $999.99
  definition result.youngest_completed_age_in_period equals 33
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_1000_At:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_1000_At:
  # u del máximo de 1.000: gastos 1.000,00 → 1.000,00.
  definition result.vital_expenses equals $1,000.00
  definition result.youngest_completed_age_in_period equals 33
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Cap_1000_Over_By_One_Cent:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Cap_1000_Over_By_One_Cent:
  # u + 0,01 del máximo de 1.000: gastos 1.000,01 acotados en 1.000,00.
  definition result.vital_expenses equals $1,000.01
  definition result.youngest_completed_age_in_period equals 33
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,000.00
```

## 13. Suelo `$0`, clases de entrada y cero de los divisores (scope de gastos vitales)

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Two_Zero_Bases_Zero_Divisor:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Two_Zero_Bases_Zero_Divisor:
  # zero_divisor: 0,00 + 0,00 = 0,00 no es superior a 28.000 y el módulo no divide por
  # ninguna de las dos bases. Gastos 500,00 con tope 1.500,00 (30 años) = 500,00.
  definition result.vital_expenses equals $500.00
  definition result.youngest_completed_age_in_period equals 30
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Zero_Expenses:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Zero_Expenses:
  # Gastos de 0,00 con todos los requisitos cumplidos: 0,00.
  definition result.vital_expenses equals $0.00
  definition result.youngest_completed_age_in_period equals 24
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_One_Cent_Expenses:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_One_Cent_Expenses:
  # El punto superior de la frontera del 0: 0,01 de gastos da 0,01 de deducción.
  definition result.vital_expenses equals $0.01
  definition result.youngest_completed_age_in_period equals 24
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Negative_Expenses_Floor:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Negative_Expenses_Floor:
  # negative_money: gastos de -300,00, dato fuera de dominio. La deducción se acota en
  # 0,00 (ADR 003 §4.1).
  definition result.vital_expenses equals -$300.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Negative_Base_Keeps_Deduction:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Negative_Base_Keeps_Deduction:
  # Base general negativa (-2.000,00): no es superior a 28.000, así que el requisito se
  # cumple y min(2.500,00; 1.500,00) = 1.500,00 con 26 años.
  definition result.vital_expenses equals $2,500.00
  definition result.youngest_completed_age_in_period equals 26
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_sexdecies_Both_Requirements_Fail:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_Oracle_Asturias_14_sexdecies_Both_Requirements_Fail:
  # Falla la edad (36 años) y falla la renta (30.000,00 + 0,00 = 30.000,00 > 28.000): la
  # deducción es 0,00 sin que importe el orden en que fallen los requisitos.
  definition result.vital_expenses equals $2,500.00
  definition result.youngest_completed_age_in_period equals 36
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.vital_expenses_deduction = $0.00
```

## 14. Recuento y recálculo a mano

| Frontera | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | ---: | ---: | ---: | :--- |
| Techo `$1,000.00` (14 terdecies.1) | `$999.99` | `$1,000.00` | `$1,000.01` → `$1,000.00` | §3.1-§3.3 |
| Umbral `$35,000.00` individual (14 terdecies.4) | cumple | cumple | `$0.00` | §5.1-§5.3, §5.4-§5.6 |
| Umbral `$45,000.00` conjunta (14 terdecies.4) | cumple | cumple | `$0.00` | §6.1-§6.3, §6.4-§6.6 |
| Edad `35 / 36 años` (14 terdecies.1) | 34 entra | 35 entra | 36 → `$0.00` | §7.1-§7.4 |
| Edad `35 / 36 años` (14 sexdecies.1) | — | 35 → `$1,000.00` | 36 → `$0.00` | §9.7, §9.8 |
| Umbral `$28,000.00` (14 sexdecies.1) | cumple | cumple | `$0.00` | §10.1-§10.3, §10.4-§10.6 |
| Máximo `$2,000.00` (14 sexdecies.2) | `$1,999.99` | `$2,000.00` | `$2,000.00` | §12.1-§12.3 |
| Máximo `$1,500.00` (14 sexdecies.2) | `$1,499.99` | `$1,500.00` | `$1,500.00` | §12.4-§12.6 |
| Máximo `$1,000.00` (14 sexdecies.2) | `$999.99` | `$1,000.00` | `$1,000.00` | §12.7-§12.9 |
| Edad `25 / 26 años` (14 sexdecies.2) | 17 → `$2,000.00` | 25 → `$2,000.00` | 26 → `$1,500.00` | §9.1-§9.3 |
| Edad `30 / 31 años` (14 sexdecies.2) | 29 → `$1,500.00` | 30 → `$1,500.00` | 31 → `$1,000.00` | §9.4-§9.6 |

Recálculo ciego: las dos fórmulas de §2 reproducen al céntimo los 70 valores esperados de este
fichero, incluidos los tres casos de control del ADR 007 §7 (`$1,500.00`, `$0.00` y `$0.00`) y las
seis fronteras de dinero del backlog (`$1,000.00`, `$35,000.00`, `$45,000.00`, `$28,000.00`,
`$2,000.00`, `$1,500.00`). Ningún valor se ha ajustado a lo que devuelve el módulo.
