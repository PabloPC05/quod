> Using Extremadura_relocation_deduction

# Tests (Oracle) — W2-EX-12 Deducción autonómica para contribuyentes que trasladen su residencia habitual a Extremadura

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículo **11 sexies**, líneas 593-620, más el
art. 61.3.ª LIRPF para la fecha de cómputo de la edad (que el módulo hereda de
`src/core/fiscal_types.catala_en.md`, `CompletedAge`). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/extremadura.json`, con huella
`69a44a9772fbda619c0ef1fe33a2c1562a6bd28029d890c8e942e5bc572f420e`: un único scope,
`Extremadura_relocation_deduction.ExtremaduraRelocationDeduction`, con cuatro entradas de hecho
(`regional_gross_tax`, `taxpayer_birth_date`, `accrual_date`, `relocation_requirements_met`) y una
salida (`relocation_deduction`).

## 0. Texto literal del artículo 11 sexies (cita del BOE, sin resumir)

### Artículo 11 sexies. Deducción autonómica para contribuyentes que trasladen su residencia habitual a Extremadura.

```text
1\. Los contribuyentes que trasladen su residencia habitual a Extremadura y la mantengan de manera continuada durante al menos tres años desde que se produzca el cambio, podrán deducirse el 50 % de la cuota íntegra autonómica en el periodo impositivo en el que se produzca el traslado y en los dos ejercicios siguientes siempre que el traslado obedezca a causas familiares, personales o profesionales o impliquen la realización de un gasto o una inversión de naturaleza no empresarial.

A estos efectos, se entenderá que se produce el traslado de la residencia habitual cuando el contribuyente pase a tener su residencia habitual en Extremadura en los términos previstos en el artículo 72 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o norma que la sustituya.

En caso de tributación conjunta, cuando los contribuyentes integrados en una unidad familiar tuvieran su residencia habitual en Comunidades Autónomas distintas, podrán aplicarse esta deducción siempre que se traslade a Extremadura el miembro de dicha unidad familiar con mayor base liquidable de acuerdo con las reglas de individualización de impuesto.

2\. Con el cumplimiento de los requisitos previstos en el apartado anterior, la deducción se elevará al 75 % de la cuota íntegra autonómica en el caso de contribuyentes que tengan menos de 36 años a la fecha del devengo.

En el caso de tributación conjunta, el requisito de edad deberá cumplirlo el contribuyente que traslade la residencia a Extremadura.

3\. En caso de incumplimiento de los requisitos establecidos, el contribuyente deberá proceder a la regularización de las deducciones previamente practicadas en los términos establecidos en la normativa vigente del Impuesto sobre la Renta de las Personas Físicas.
```

## 1. Regla que este fichero deduce a mano del BOE

El precepto tiene dos piezas y la `catala-metadata` congelada les da una correspondencia directa:

1. **El supuesto de hecho.** El apartado 1 exige tres cosas copulativas: el traslado de la residencia
   habitual a Extremadura (con el concepto del art. 72 LIRPF), su mantenimiento «de manera continuada
   durante al menos tres años» y que el traslado obedezca a causas familiares, personales o
   profesionales o implique un gasto o una inversión de naturaleza no empresarial. Las tres llegan ya
   resueltas del llamador en `relocation_requirements_met` (el ámbito temporal —el año del traslado y
   los dos siguientes— también lo controla el llamador, que solo pide la deducción en esos ejercicios).
2. **La cuantía.** «el 50 % de la cuota íntegra autonómica», elevada al «75 %» por el apartado 2. «Se
   elevará» no suma un tramo: sustituye el tipo. La cuota íntegra autonómica entra como
   `regional_gross_tax`, de modo que la deducción es `coeficiente × regional_gross_tax`, acotada en
   `$0`.

Fórmula deducida:

```text
si relocation_requirements_met = false  →  deducción = $0.00
si relocation_requirements_met = true   →  deducción = max($0.00, coeficiente × regional_gross_tax)
    coeficiente = 0,75 si completed_age(accrual_date) < 36
    coeficiente = 0,50 si completed_age(accrual_date) >= 36
```

**Edad.** «menos de 36 años a la fecha del devengo» es `completed_age < 36` con el valor exacto
**fuera** del beneficio (ADR 003 §1.1, fila «menor que U»: `<` estricto). La edad se cuenta a la fecha
de devengo que entrega el llamador en `accrual_date` (art. 61.3.ª LIRPF, invocado por el chapeau del
propio precepto y fijado en `Fiscal_types.CompletedAge`): la edad se incrementa el día del aniversario
y el aniversario se recorta al último día del mes cuando el día de nacimiento no existe en el año de
referencia (nacidos el 29 de febrero: 28 de febrero en años no bisiestos, ADR 003 §2.2). Por eso el
contribuyente que **cumple** 36 años el mismo día del devengo ya cobra el 50 %, no el 75 %, y ese es
el caso que distingue un cómputo correcto de uno que incremente la edad al día siguiente.

**Por qué el 75 % no se aplica si faltan los requisitos.** El apartado 2 empieza «Con el cumplimiento
de los requisitos previstos en el apartado anterior»: la edad es una condición **adicional**, no
alternativa. Un contribuyente de 30 años cuyo traslado no responde a ninguna de las causas del
apartado 1 no deduce ni el 75 % ni el 50 %: no deduce nada. El apartado 3 lo confirma al hablar de
«regularización de las deducciones previamente practicadas» cuando los requisitos se incumplen.

**Redondeo.** El tipo se aplica en **una sola** operación sobre `regional_gross_tax` (nota de
redondeo del fragmento congelado, ADR 003 §3.d.1) y el resultado se redondea al céntimo con la mitad
alejándose de cero (`src/core/fiscal_types.catala_en.md` §4.2). Los casos de este fichero fijan esa
dirección en los empates exactos de medio céntimo: 6172,835 → `$6,172.84` y 0,025 → `$0.03`.

**Suelo `$0`.** Toda deducción en cuota es una minoración y su importe nunca es negativo (ADR 003
§4.1). Una cuota íntegra autonómica negativa está fuera del dominio del llamador y el módulo no la
regula, pero no puede fabricar una deducción negativa que **aumente** la cuota: la salida se acota en
`$0`.

**La tributación conjunta no prorratea.** El apartado 1 solo añade, para el caso de residencias
previas en comunidades distintas, qué miembro debe trasladarse (el de mayor base liquidable), y el
apartado 2 exige que el requisito de edad lo cumpla «el contribuyente que traslade la residencia»;
ninguno de los dos reparte el importe. El scope recibe una sola cuota íntegra autonómica y una sola
fecha de nacimiento, de modo que el porcentaje se aplica sobre la totalidad de la cuota íntegra
autonómica de la declaración (Manual práctico de Renta 2025, duda D-8 del fragmento congelado). No hay,
por tanto, ningún caso de prorrateo que probar en este fichero.

## 2. Fronteras del ticket

| Frontera | `u − 1` / `u − 0,01` | `u` | `u + 1` / `u + 0,01` |
| :--- | :--- | :--- | :--- |
| 36 años (art. 11 sexies.2) | 35 años cumplidos → «menos de 36» → 75 % ($750.00) | 36 años cumplidos el mismo día del devengo → **no** es «menos de 36» → 50 % ($500.00) | 37 años cumplidos → 50 % ($500.00) |
| 50 % (art. 11 sexies.1) | 50 % × $999.99 = 499,995 → $500.00 | 50 % exacto de $1,000.00 → $500.00 | 50 % × $1,000.01 = 500,005 → $500.01 |
| 75 % (art. 11 sexies.2) | 75 % × $999.99 = 749,9925 → $749.99 | 75 % exacto de $1,000.00 → $750.00 | 75 % × $1,000.01 = 750,0075 → $750.01 |
| $0.00 | $0.00 → $0.00 | — | $0.01 → $0.01 (75 % de 0,0075 y 50 % de 0,005 redondean ambos a un céntimo) |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `regional_gross_tax = -$1,234.56` (casos `Negative_Gross_Tax_Under_36`, `Negative_Gross_Tax_36_Or_Over`) y `regional_gross_tax = -$0.01` (caso `Negative_Gross_Tax_One_Cent`): el suelo `$0` absorbe las tres |
| `boundary_dates` | fin de año `\|2026-12-31\|`, `\|2024-12-31\|` y `\|2028-12-31\|`; fin de febrero `\|2026-02-28\|` y `\|2028-02-28\|`; 29 de febrero bisiesto como devengo (`\|2024-02-29\|`, `\|2028-02-29\|`) y como nacimiento (`\|1988-02-29\|`, `\|1992-02-29\|`, `\|2000-02-29\|`) |
| `zero_divisor` | no aplica: el fragmento congelado declara `zero_divisor_fields: []` y el scope no divide por ningún dato del llamador (no hay cotitulares ni prorrateo) |
| `empty_and_singleton_list` | no aplica: el scope no recibe ninguna lista |

## 3. Cuentas a mano

| Coeficiente | ¿Requisitos? | `regional_gross_tax` | Cadena exacta | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| 75 % | sí | $1,000.00 | 0,75 × 1.000,00 = 750,00 | $750.00 |
| 50 % | sí | $1,000.00 | 0,50 × 1.000,00 = 500,00 | $500.00 |
| ninguno | no | $1,000.00 | la cuota no se toca | $0.00 |
| 75 % | sí | $12,345.67 | 0,75 × 12.345,67 = 9.259,2525 → 9.259,25 | $9,259.25 |
| 50 % | sí | $12,345.67 | 0,50 × 12.345,67 = 6.172,835 → empate al alza → 6.172,84 | $6,172.84 |
| 50 % | sí | $999.99 | 0,50 × 999,99 = 499,995 → empate al alza → 500,00 | $500.00 |
| 50 % | sí | $1,000.01 | 0,50 × 1.000,01 = 500,005 → empate al alza → 500,01 | $500.01 |
| 75 % | sí | $1,000.01 | 0,75 × 1.000,01 = 750,0075 → 750,01 | $750.01 |
| 75 % | sí | $999.99 | 0,75 × 999,99 = 749,9925 → 749,99 | $749.99 |
| 75 % | sí | $0.01 | 0,75 × 0,01 = 0,0075 → un céntimo | $0.01 |
| 50 % | sí | $0.01 | 0,50 × 0,01 = 0,005 → empate al alza → un céntimo | $0.01 |
| 75 % | sí | $0.05 | 0,75 × 0,05 = 0,0375 → 0,04 | $0.04 |
| 50 % | sí | $0.05 | 0,50 × 0,05 = 0,025 → empate al alza → 0,03 | $0.03 |
| 75 % | sí | −$1,234.56 | 0,75 × (−1.234,56) = −925,92 → suelo | $0.00 |
| 50 % | sí | −$1,234.56 | 0,50 × (−1.234,56) = −617,28 → suelo | $0.00 |
| 75 % | sí | −$0.01 | 0,75 × (−0,01) = −0,0075 → −0,01 → suelo | $0.00 |

## 4. El supuesto de hecho manda — art. 11 sexies.1 frente al apartado 2

El apartado 2 no es una vía alternativa al apartado 1: es su elevación. Los cuatro primeros casos
fijan la cadena de excepciones con el mismo importe y las dos edades extremas, de modo que la única
diferencia entre ellos es `relocation_requirements_met`. Si el módulo dejara que la edad por sí sola
abriera la deducción, el caso de 30 años sin requisitos daría $750.00 y el de 46 años sin requisitos
$500.00: los dos fallan contra `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_No_Requirements_Under_36:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_No_Requirements_Under_36:
  # Art. 11 sexies.1: sin traslado cualificado no hay deducción, y el apartado 2 exige «el
  # cumplimiento de los requisitos previstos en el apartado anterior». Contribuyente de 26 años
  # (nacido el 01-01-2000, devengo 31-12-2026): la edad daría el 75 %, pero no hay requisitos →
  # 0,00 × 1.000,00 = 0,00 → $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |2000-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals false
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_No_Requirements_36_Or_Over:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_No_Requirements_36_Or_Over:
  # Contribuyente de 46 años (nacido el 01-01-1980, devengo 31-12-2026) sin requisitos del
  # apartado 1: tampoco cobra el 50 % → $0.00. El suelo no distingue edades: el supuesto de hecho
  # es el mismo.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals false
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Requirements_Under_36_75_Percent:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Requirements_Under_36_75_Percent:
  # Art. 11 sexies.2: requisitos cumplidos y 26 años al devengo → «se elevará al 75 %».
  # 0,75 × 1.000,00 = 750,00 → $750.00 (y no 500,00: la elevación sustituye el tipo).
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |2000-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Requirements_36_Or_Over_50_Percent:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Requirements_36_Or_Over_50_Percent:
  # Art. 11 sexies.1: requisitos cumplidos y 46 años al devengo → 0,50 × 1.000,00 = 500,00 →
  # $500.00. El apartado 2 solo eleva el tipo para quien tiene menos de 36 años.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $500.00
```

## 5. Frontera de los 36 años — `completed_age < 36`

Casos con `regional_gross_tax = $1,000.00` y requisitos cumplidos: 75 % → `$750.00` y 50 % →
`$500.00`, dos importes que no se confunden. El primer caso es `u − 1` (35 años), el segundo es `u`
exacto (36 años cumplidos **el mismo día** del devengo) y el tercero es `u + 1` (37 años). El cuarto
comprueba el día anterior al trigésimo sexto cumpleaños: el aniversario de 2026 aún no ha llegado,
luego son 35 años y el 75 % sigue vivo.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Age_35_Exact:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Age_35_Exact:
  # u − 1 año: nacido el 16-06-1990, el trigésimo sexto aniversario cae el 16-06-2026, que todavía
  # no ha llegado en el devengo 15-06-2026 → 35 años cumplidos < 36 → 0,75 × 1.000,00 → $750.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-16|
  definition result.accrual_date equals |2026-06-15|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Age_36_On_Accrual_Day:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Age_36_On_Accrual_Day:
  # u del umbral: el día exacto del trigésimo sexto cumpleaños coincide con el devengo
  # (15-06-2026 es fin de mes para el mes de junio). Ese mismo día la edad ya es 36 y «menos de
  # 36» es estricto → 0,50 × 1.000,00 → $500.00. Un cómputo que incrementara la edad al día
  # siguiente daría 35 y $750.00: el caso lo distingue.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Age_37_Exact:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Age_37_Exact:
  # u + 1 año: nacido el 15-06-1989, 37 años cumplidos en el devengo 15-06-2026 → 0,50 × 1.000,00
  # → $500.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1989-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Age_Day_Before_36:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Age_Day_Before_36:
  # El día anterior al trigésimo sexto cumpleaños (nacido el 15-06-1990, devengo 14-06-2026): el
  # aniversario de 2026 aún no ha llegado → 35 años < 36 → 0,75 × 1.000,00 → $750.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-06-14|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.00
```

## 6. Los dos tipos sobre importes con céntimos — un solo redondeo

El tipo se aplica en una sola operación (ADR 003 §3.d.1) y `money` redondea al céntimo alejándose de
cero (`src/core/fiscal_types.catala_en.md` §4.2). Los empates exactos de medio céntimo fijan la
dirección: 6.172,835 → `$6,172.84`, 499,995 → `$500.00`, 500,005 → `$500.01` y 0,025 → `$0.03`.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_75_Percent_Quarter_Cent_Down:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_75_Percent_Quarter_Cent_Down:
  # 0,75 × 12.345,67 = 9.259,2525: el tercer decimal es 2, luego baja a 9.259,25 → $9,259.25.
  # 27 años (nacido el 01-01-1999, devengo 31-12-2026) → 75 %.
  definition result.regional_gross_tax equals $12,345.67
  definition result.taxpayer_birth_date equals |1999-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $9,259.25
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_50_Percent_Half_Cent_Up:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_50_Percent_Half_Cent_Up:
  # 0,50 × 12.345,67 = 6.172,835: empate exacto de medio céntimo, que se resuelve alejándose de
  # cero → 6.172,84 → $6,172.84. 40 años (nacido el 01-01-1986) → 50 %.
  definition result.regional_gross_tax equals $12,345.67
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $6,172.84
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_50_Percent_999_99:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_50_Percent_999_99:
  # 0,50 × 999,99 = 499,995: empate al alza → 500,00 → $500.00. Es `u − 0,01` del tipo del 50 %
  # sobre mil euros y coincide con el importe del caso `$1,000.00`: el esperado lo fija el tipo,
  # no el redondeo.
  definition result.regional_gross_tax equals $999.99
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_50_Percent_1000_01:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_50_Percent_1000_01:
  # 0,50 × 1.000,01 = 500,005: empate al alza → 500,01 → $500.01. Es `u + 0,01` del tipo del
  # 50 %.
  definition result.regional_gross_tax equals $1,000.01
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $500.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_75_Percent_999_99:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_75_Percent_999_99:
  # 0,75 × 999,99 = 749,9925 → 749,99 → $749.99. Es `u − 0,01` del tipo del 75 % sobre mil euros.
  definition result.regional_gross_tax equals $999.99
  definition result.taxpayer_birth_date equals |1999-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $749.99
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_75_Percent_1000_01:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_75_Percent_1000_01:
  # 0,75 × 1.000,01 = 750,0075 → 750,01 → $750.01. Es `u + 0,01` del tipo del 75 %.
  definition result.regional_gross_tax equals $1,000.01
  definition result.taxpayer_birth_date equals |1999-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_75_Percent_Five_Cents:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_75_Percent_Five_Cents:
  # 0,75 × 0,05 = 0,0375 → 0,04 → $0.04. Un importe con un solo céntimo significativo no colapsa
  # en cero bajo el tipo del 75 %.
  definition result.regional_gross_tax equals $0.05
  definition result.taxpayer_birth_date equals |1999-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.04
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_50_Percent_Five_Cents:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_50_Percent_Five_Cents:
  # 0,50 × 0,05 = 0,025: empate exacto de medio céntimo al alza → 0,03 → $0.03.
  definition result.regional_gross_tax equals $0.05
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.03
```

## 7. Frontera de `$0` — `$0.00` y `$0.01`

Una cuota íntegra autonómica de cero no genera deducción y un céntimo de cuota genera un céntimo de
deducción en los dos tipos: 0,75 × 0,01 = 0,0075 y 0,50 × 0,01 = 0,005 redondean ambos a `$0.01`.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Zero_Gross_Tax_75:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Zero_Gross_Tax_75:
  # $0 de cuota íntegra autonómica con requisitos y 26 años: 0,75 × 0,00 = 0,00 → $0.00.
  definition result.regional_gross_tax equals $0.00
  definition result.taxpayer_birth_date equals |2000-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_One_Cent_Gross_Tax_75:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_One_Cent_Gross_Tax_75:
  # $0.01 de cuota con 26 años → 0,75 × 0,01 = 0,0075 → $0.01.
  definition result.regional_gross_tax equals $0.01
  definition result.taxpayer_birth_date equals |2000-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_One_Cent_Gross_Tax_50:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_One_Cent_Gross_Tax_50:
  # $0.01 de cuota con 46 años → 0,50 × 0,01 = 0,005: empate al alza → $0.01.
  definition result.regional_gross_tax equals $0.01
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Zero_Gross_Tax_No_Requirements:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Zero_Gross_Tax_No_Requirements:
  # Sin requisitos y con cuota cero: 0,00 × 0,00 = 0,00 → $0.00. El suelo y el supuesto de hecho
  # coinciden aquí a propósito, para que el cero no dependa de una sola causa.
  definition result.regional_gross_tax equals $0.00
  definition result.taxpayer_birth_date equals |2000-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals false
  assertion result.relocation_deduction = $0.00
```

## 8. Una cuota íntegra autonómica negativa no fabrica una deducción negativa

Una cuota negativa está fuera del dominio del llamador (la cuota íntegra autonómica del art. 73 LIRPF
no puede serlo) y el precepto no la regula; el suelo `$0` de ADR 003 §4.1 impide que la deducción
minore la cuota en sentido contrario, es decir, que la **aumente**. La prueba se hace con los dos
tipos, porque el producto negativo es mayor en valor absoluto con el 75 %.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Negative_Gross_Tax_Under_36:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Negative_Gross_Tax_Under_36:
  # negative_money: 0,75 × (−1.234,56) = −925,92, acotado en el suelo → $0.00.
  definition result.regional_gross_tax equals -$1,234.56
  definition result.taxpayer_birth_date equals |2000-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Negative_Gross_Tax_36_Or_Over:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Negative_Gross_Tax_36_Or_Over:
  # negative_money: 0,50 × (−1.234,56) = −617,28, acotado en el suelo → $0.00.
  definition result.regional_gross_tax equals -$1,234.56
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Negative_Gross_Tax_One_Cent:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Negative_Gross_Tax_One_Cent:
  # negative_money en el extremo más pequeño: 0,75 × (−0,01) = −0,0075 → el producto en money es
  # −0,01 y el suelo lo lleva a $0.00. Ningún signo se propaga a la cuota íntegra autonómica.
  definition result.regional_gross_tax equals -$0.01
  definition result.taxpayer_birth_date equals |2000-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.00
```

## 9. Fechas de frontera — fin de mes, fin de año y 29 de febrero bisiesto

«A la fecha del devengo» es el 31 de diciembre del ejercicio (art. 12.2 LIRPF, `TaxPeriod`) y el
cómputo de la edad es el civil: se incrementa el día del aniversario y el aniversario se recorta al
último día del mes cuando el día de nacimiento no existe en ese año (`Fiscal_types.CompletedAge`, ADR
003 §2.2). Los casos de este bloque fijan las dos cosas en las fechas donde el cómputo se rompe.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Accrual_Year_End_36_Exact:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Accrual_Year_End_36_Exact:
  # boundary_dates: devengo de fin de año |2026-12-31| y nacimiento de fin de año |1990-12-31|.
  # El trigésimo sexto cumpleaños cae exactamente en el devengo → 36 años, «menos de 36» es
  # estricto → 0,50 × 1.000,00 → $500.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Accrual_Year_End_35_Exact:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Accrual_Year_End_35_Exact:
  # boundary_dates: nacido el |1991-12-31|, el devengo |2026-12-31| es el trigésimo quinto
  # cumpleaños → 35 < 36 → 0,75 × 1.000,00 → $750.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Accrual_Leap_Day_32:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Accrual_Leap_Day_32:
  # boundary_dates: devengo el 29 de febrero bisiesto |2024-02-29| y nacimiento el 29 de febrero
  # de 1992 (bisiesto). 2024 − 1992 = 32 años cumplidos ese mismo día → 0,75 × 1.000,00 →
  # $750.00. El aniversario existe porque 2024 también es bisiesto.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Leap_Day_Day_Before_28_Feb_35:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Leap_Day_Day_Before_28_Feb_35:
  # boundary_dates: nacido el 29-02-1992 y devengo de fin de febrero |2028-02-28|. 2028 es
  # bisiesto, así que el aniversario es el 29-02-2028 y **no** se recorta: el 28 de febrero la
  # edad todavía es 2028 − 1992 − 1 = 35 → 0,75 × 1.000,00 → $750.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-28|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Leap_Day_Threshold_29_Feb_36:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Leap_Day_Threshold_29_Feb_36:
  # boundary_dates: el mismo contribuyente, un día después (devengo |2028-02-29|, que existe
  # porque 2028 es bisiesto): trigésimo sexto cumpleaños exacto en el devengo → «menos de 36» es
  # estricto → 0,50 × 1.000,00 → $500.00. Con el caso anterior fija el salto de la edad entre el
  # 28 y el 29 de febrero de un año bisiesto.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Leap_Birth_Clipped_Anniversary_50:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Leap_Birth_Clipped_Anniversary_50:
  # boundary_dates: nacido el 29-02-1988 (bisiesto) y devengo de fin de febrero |2026-02-28|.
  # 2026 no es bisiesto, así que el aniversario se recorta al 28-02-2026 y ya ha llegado ese día:
  # 2026 − 1988 = 38 años → 0,50 × 1.000,00 → $500.00. Este caso fija que el aniversario de un
  # nacido el 29 de febrero cae el 28 en los años no bisiestos (y no el 01-03: con el 01-03 la
  # edad del devengo sería 37, que también da el 50 %, de modo que el recorte no cambia el tipo
  # aquí; el coeficiente no puede distinguirlo porque un nacido el 29 de febrero solo alcanza los
  # 36 años en un año bisiesto, donde el aniversario no se recorta).
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Leap_Birth_Young_24:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Leap_Birth_Young_24:
  # boundary_dates: nacido el 29 de febrero de 2000 (año bisiesto) con devengo el 29-02-2024 (año
  # bisiesto): el aniversario existe ese año → 24 años cumplidos → 0,75 × 1.000,00 → $750.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |2000-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Year_End_2024_36_Exact:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Year_End_2024_36_Exact:
  # boundary_dates: primer ejercicio de la ventana (devengo |2024-12-31|) con nacimiento de fin de
  # año |1988-12-31|: trigésimo sexto cumpleaños el mismo día del devengo → 36 años → 0,50 ×
  # 2.000,00 = 1.000,00 → $1,000.00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.taxpayer_birth_date equals |1988-12-31|
  definition result.accrual_date equals |2024-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Year_End_2024_35_Exact:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Year_End_2024_35_Exact:
  # boundary_dates: mismo devengo y nacimiento un año más tarde (|1989-12-31|) → 35 años → 0,75 ×
  # 2.000,00 = 1.500,00 → $1,500.00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.taxpayer_birth_date equals |1989-12-31|
  definition result.accrual_date equals |2024-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $1,500.00
```

## 10. La edad se mide en cada ejercicio de la ventana

El art. 11 sexies.1 da la deducción «en el periodo impositivo en el que se produzca el traslado y en
los dos ejercicios siguientes» y el apartado 2 mide la edad «a la fecha del devengo». La misma persona
puede cobrar el 75 % el primer año y el 50 % en el tercero, con la misma cuota: el módulo no congela
el coeficiente del ejercicio del traslado. Los dos casos siguientes son la misma contribuyente (nacida
el 15-06-1991) en 2026 (35 años) y en 2028 (37 años).

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Same_Taxpayer_First_Year_75:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Same_Taxpayer_First_Year_75:
  # Ejercicio del traslado, devengo |2026-12-31|: 35 años → 0,75 × 2.000,00 = 1.500,00 → $1,500.00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX12_Same_Taxpayer_Third_Year_50:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_Oracle_Extremadura_W2EX12_Same_Taxpayer_Third_Year_50:
  # Tercer ejercicio de la ventana, devengo |2028-12-31|: la misma contribuyente tiene 37 años →
  # 0,50 × 2.000,00 = 1.000,00 → $1,000.00. El requisito de edad se cumple «en cada uno de los
  # ejercicios en que se practique la deducción».
  definition result.regional_gross_tax equals $2,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2028-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $1,000.00
```

## 11. Qué no se aserta, y por qué

- **`taxpayer_age`, `age_requirement_met` y `coefficient` son `internal`.** Catala 1.3.2 rechaza
  `result.coefficient` en un test («is not a declared output»), así que el tipo aplicado se comprueba
  solo por el importe: cada caso elige una cuota cuyo 50 % y cuyo 75 % son distintos. Un caso que
  asertara el `decimal` sería una prueba del nombre interno, no del precepto.
- **No hay prorrateo que probar.** El scope no recibe número de cotitulares ni reparte el importe: la
  tributación conjunta del art. 11 sexies.1 y 2 se agota en elegir qué cuota y qué fecha de nacimiento
  entrega el llamador (duda D-8 del fragmento congelado).
- **No hay escala ni columna «cuota íntegra» que contrastar.** El art. 11 sexies no trae tramos: la
  cuota íntegra autonómica llega ya calculada por `regional_gross_tax` (ticket `W2-EX-01`), de modo
  que la comprobación de la columna «cuota íntegra» del cuadro del BOE (ADR 003 §1.2) no se aplica
  aquí y en su lugar se comprueban los tres puntos de la frontera de edad, los dos tipos exactos y el
  suelo `$0` con `$0.01`.
