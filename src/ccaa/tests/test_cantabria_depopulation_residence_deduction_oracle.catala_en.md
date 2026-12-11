> Using Cantabria_depopulation_residence_deduction

# Tests (Oracle) — W2-CB-15 Deducción por residencia habitual en un municipio afectado por riesgo de despoblamiento (art. 2.11.5)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), apartado **11.5** del artículo 2 (líneas 292-297). La
interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cantabria.json`, con huella
`e4a392be33fe8933df22dfe3981b527718dc6f8a2ee64a5161e18a349e6b2c1b`: un único scope,
`Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction`, con cuatro
entradas de hecho (`regional_gross_tax`, `taxpayer_birth_date`, `accrual_date`,
`resided_whole_year_in_depopulation_municipality`, `qualifying_contributors`) y una salida
(`depopulation_residence_deduction`).

## 0. Texto literal del artículo 2.11.5 (cita del BOE, sin resumir)

### Artículo 2.11.5 — Residencia habitual en municipio afectado por riesgo de despoblamiento (líneas 292-297)

```text
11.5 Por residencia habitual en un municipio afectado por riesgo de despoblamiento.

El contribuyente menor de 40 años con residencia habitual durante todo el año natural en un municipio afectado por riesgo de despoblamiento podrá deducirse de la cuota íntegra autonómica el 20 % de su importe hasta un límite de 500 euros.

En el supuesto de tributación conjunta, la cuantía de la deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos establecidos.

```

## 1. Regla que este fichero deduce a mano del texto del BOE

El precepto tiene tres piezas y la `catala-metadata` congelada les da una correspondencia directa:

1. **El supuesto de hecho.** «El contribuyente menor de 40 años con residencia habitual durante todo
   el año natural en un municipio afectado por riesgo de despoblamiento». Son dos condiciones
   copulativas: la edad y la residencia. La residencia llega ya resuelta del llamador
   (`resided_whole_year_in_depopulation_municipality`, que acredita la delimitación de municipios y
   el art. 72 LIRPF del chapeau del art. 2.11; ADR 003 §4.2), mientras que la edad la calcula el
   módulo desde las dos fechas que recibe.
2. **La cuantía.** «el 20 % de su importe hasta un límite de 500 euros», donde «su importe» es la
   cuota íntegra autonómica, que entra como `regional_gross_tax`. El 20 % y el tope de 500 euros son
   dos acotaciones de la misma magnitud: la deducción por contribuyente con derecho es
   `min($500.00, 0.20 × regional_gross_tax)` mientras dura el supuesto de hecho y `$0.00` cuando no.
3. **La tributación conjunta.** «la cuantía de la deducción será aplicable por cada uno de los
   contribuyentes que cumpla los requisitos establecidos»: el tope de 500 euros y el 20 % se aplican
   contribuyente a contribuyente y el total es el producto por `qualifying_contributors`. La nota de
   redondeo del fragmento del Planner lo confirma: la cadena se compone en `decimal`, se acota al tope
   y se convierte a `money` una sola vez por contribuyente, y el producto por el número de
   contribuyentes es un entero y no vuelve a redondear (ADR 003 §3.d.1).

Fórmula deducida:

```text
si requirements_met entonces  deducción = max($0.00, min($500.00, 0.20 × regional_gross_tax)) × qualifying_contributors
si no                        deducción = $0.00
```

**Edad.** «menor de 40 años» es `completed_age < 40` (ADR 003 §1.1 y §1.3, que integran el ADR 002 en
sentido inverso), con la edad cumplida a la **fecha de devengo** que entrega el llamador en
`accrual_date` (art. 61.3.ª LIRPF; Manual 2025: «menor de 40 años a la fecha de devengo del
impuesto»). La edad se cuenta como en `Fiscal_types.CompletedAge`: se incrementa el día del
aniversario y el aniversario se recorta al último día del mes cuando el día de nacimiento no existe
en el año de referencia (nacidos el 29 de febrero: 28 de febrero en años no bisiestos, ADR 003 §2.2).
Por tanto el contribuyente que **cumple** 40 años el mismo día del devengo ya **no** deduce: ese día
el valor exacto del umbral queda fuera (`<` estricto).

**Redondeo.** El 20 % de un importe con dos decimales puede tener un tercer decimal, que se redondea
al céntimo más próximo con la mitad al alza (ADR 003 §3.d.1). En este porcentaje **no existe empate
de medio céntimo**: `0,20 × c` céntimos es `c / 5`, y ningún entero de céntimos dividido entre 5 da
exactamente `,5` céntimos (haría falta `c = 5m + 2,5`). Los casos de este fichero no dependen de la
dirección del empate; sí fijan que se redondea y que se redondea una sola vez.

**Suelo `$0`.** Toda deducción en cuota es una minoración y su importe nunca es negativo (ADR 003
§4.1, regla de las deducciones de la Oleada 2): una cuota íntegra autonómica negativa, que está fuera
del dominio del llamador, no puede fabricar una deducción negativa que aumente la cuota.

## 2. Frontera de los 40 años — `completed_age < 40`

Casos con `regional_gross_tax = $1,000.00`, residencia durante todo el año en `true` y
`qualifying_contributors = 1`. El 20 % de 1.000,00 es **200,00**, muy por debajo del tope, de modo que
la salida distingue el supuesto de hecho ($200.00) de su ausencia ($0.00) sin que el tope intervenga.
Devengo fijado en `|2026-12-31|`, salvo donde el caso diga otra cosa.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Age_39_Exact:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Age_39_Exact:
  # 39 años cumplidos: u - 1 año del umbral. Nacido el 15-06-1987, el aniversario de
  # 2026 (15-06-2026) ya pasó el 31-12-2026 → edad 2026 - 1987 = 39 < 40: deduce.
  # 20 % × 1.000,00 = 200,00 y el tope de 500 no muerde → $200.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1987-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Age_40_Exact:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Age_40_Exact:
  # u del umbral de edad: 40 años cumplidos. Nacido el 15-06-1986, cumplió 40 el
  # 15-06-2026, antes del devengo → edad 40, y «menor de 40» es < estricto (ADR 003
  # §1.1): el valor exacto queda fuera y no hay deducción → $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Age_40_On_Accrual_Day:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Age_40_On_Accrual_Day:
  # El día exacto del aniversario coincide con el devengo: nacido el 31-12-1986,
  # el 31-12-2026 es su cuadragésimo cumpleaños (31-12-2026 existe y es fin de mes).
  # Ese mismo día la edad ya es 40 → $0.00. Un cómputo que incrementara la edad al
  # día siguiente del aniversario daría 39 y $200.00: el caso lo distingue.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Age_Day_Before_40:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Age_Day_Before_40:
  # El día anterior al cuadragésimo cumpleaños (31-12-1986 → devengo 30-12-2026): el
  # aniversario de 2026 aún no ha llegado, luego son 39 años cumplidos y deduce.
  # 20 % × 1.000,00 = 200,00 → $200.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Age_39_On_Accrual_Day:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Age_39_On_Accrual_Day:
  # El día del trigésimo noveno cumpleaños (nacido el 31-12-1987, devengo
  # 31-12-2026): 2026 - 1987 = 39 y el aniversario ya ha llegado → deduce → $200.00.
  # Junto con el caso anterior fija los dos lados del aniversario que cae en fin de
  # año.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1987-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Age_Day_After_40:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Age_Day_After_40:
  # El día siguiente al cuadragésimo cumpleaños con el devengo ya en 2027 (nacido el
  # 31-12-1986, devengo 01-01-2027): el aniversario de 2027 no ha llegado, luego
  # 2027 - 1986 - 1 = 40 años → no es menor de 40 → $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2027-01-01|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Age_41:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Age_41:
  # Un año más allá del umbral: nacido el 01-01-1985 → edad 41 al devengo 31-12-2026
  # → $0.00 (y no $200.00, que es lo que daría un módulo que no mirase la edad).
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Age_25_Well_Inside:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Age_25_Well_Inside:
  # Contribuyente de 25 años, muy por debajo del umbral: el precepto no pone edad
  # mínima ni ningún otro requisito de edad, luego deduce igual → $200.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |2001-03-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

## 3. Clase `boundary_dates`: fin de mes y 29 de febrero bisiesto

La edad se apoya en una fecha de aniversario, así que las dos trampas del cómputo civil (ADR 003
§2.2) se prueban aquí: el aniversario que cae en el último día de un mes de 31 días y el nacido el 29
de febrero. En los dos casos el importe es el mismo ($200.00 cuando deduce, $0.00 cuando no): lo que
cambia es la edad, y es la salida la que la revela.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_End_Of_Month_Day_Before:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_End_Of_Month_Day_Before:
  # Aniversario en el último día de un mes de 31 días: nacido el 31-01-1986 y devengo
  # el 30-01-2026. El aniversario de 2026 es el 31-01-2026, que todavía no ha
  # llegado → 39 años cumplidos → $200.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1986-01-31|
  definition result.accrual_date equals |2026-01-30|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_End_Of_Month_On_Anniversary:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_End_Of_Month_On_Anniversary:
  # El mismo contribuyente un día después: devengo 31-01-2026, el aniversario de 2026
  # ya ha llegado → 40 años cumplidos → $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1986-01-31|
  definition result.accrual_date equals |2026-01-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Leap_Birth_Non_Leap_Year:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Leap_Birth_Non_Leap_Year:
  # Nacido el 29-02-1988 y devengo el 31-12-2026: 2026 no es bisiesto, así que el
  # aniversario de 2026 se recorta al 28-02-2026 (ADR 003 §2.2) y ya ha llegado →
  # 2026 - 1988 = 38 años → $200.00. No depende del recorte para el resultado, pero
  # fija que el recorte no rompe el cómputo ni lanza un error de fecha.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Leap_Anniversary_Eve_In_Leap_Year:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Leap_Anniversary_Eve_In_Leap_Year:
  # Nacido el 29-02-1988 con devengo el 28-02-2028. 2028 SÍ es bisiesto: el
  # aniversario de 2028 es el 29-02-2028 y el 28-02-2028 todavía no lo alcanza →
  # 2028 - 1988 - 1 = 39 años → $200.00. Un módulo que recortase siempre el
  # aniversario al 28 de febrero daría 40 años y $0.00; este caso lo distingue.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2028-02-28|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Leap_Anniversary_40th:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Leap_Anniversary_40th:
  # El mismo contribuyente el día del aniversario: 29-02-2028 es su cuadragésimo
  # cumpleaños (2028 es bisiesto y el 29 de febrero existe) → edad 40 el mismo día
  # del devengo → «menor de 40» queda fuera → $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Leap_Birth_After_40th:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Leap_Birth_After_40th:
  # Un día después del cuadragésimo cumpleaños del nacido el 29-02-1988: devengo
  # 01-03-2028 → edad 40 → $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2028-03-01|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

## 4. El 20 % de la cuota íntegra autonómica

Contribuyente de 36 años (nacido el `|1990-06-15|`), devengo `|2026-12-31|`, residencia `true` y un
solo contribuyente. Todos los casos quedan lejos del tope (la cuota íntegra no llega a 2.500 euros),
de modo que lo único que se mueve es el porcentaje y su redondeo al céntimo.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_1234_56:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_1234_56:
  # 20 % × 1.234,56 = 246,912 → al céntimo más próximo, $246.91. Un 10 % daría
  # $123.46 y un 25 % daría $308.64: el caso fija el tipo del precepto.
  definition result.regional_gross_tax equals $1,234.56
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_1000_02:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_1000_02:
  # Tercer decimal por debajo de medio céntimo: 20 % × 1.000,02 = 200,004 → $200.00.
  definition result.regional_gross_tax equals $1,000.02
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_1000_03:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_1000_03:
  # Un céntimo más de base y el tercer decimal supera el medio céntimo:
  # 20 % × 1.000,03 = 200,006 → $200.01, y no $200.00. Los dos sentidos del
  # redondeo del porcentaje quedan fijados con los dos casos.
  definition result.regional_gross_tax equals $1,000.03
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_999_99:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_999_99:
  # Una base un céntimo por debajo de 1.000,00 no da una deducción un céntimo por
  # debajo de 200,00: 20 % × 999,99 = 199,998 → $200.00. La deducción es exactamente
  # 200,00 con las dos bases.
  definition result.regional_gross_tax equals $999.99
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_Zero_Base:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_Zero_Base:
  # Suelo en $0: cuota íntegra autonómica 0,00 → 20 % × 0,00 = 0,00 → $0.00, aunque
  # los dos requisitos se cumplan. No hay deducción que no tenga cuota que minorar.
  definition result.regional_gross_tax equals $0.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_Zero_Base_Plus_Cent:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_Zero_Base_Plus_Cent:
  # El vecino de $0: base 0,01 → 20 % × 0,01 = 0,002 → $0.00. El porcentaje no
  # inventa un céntimo de deducción donde la multiplicación no lo alcanza.
  definition result.regional_gross_tax equals $0.01
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_First_Visible_Cent:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_First_Visible_Cent:
  # La base más pequeña que produce una deducción visible es 0,05:
  # 20 % × 0,05 = 0,01 exactos → $0.01.
  definition result.regional_gross_tax equals $0.05
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_012:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_012:
  # 20 % × 0,12 = 0,024 → $0.02 (tercer decimal 4, por debajo del medio céntimo).
  definition result.regional_gross_tax equals $0.12
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Pct_013:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Pct_013:
  # 20 % × 0,13 = 0,026 → $0.03 (tercer decimal 6, por encima del medio céntimo).
  definition result.regional_gross_tax equals $0.13
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.03
```

## 5. El tope de 500 euros

El tope muerde cuando 20 % × cuota íntegra autonómica supera 500,00, es decir a partir de una cuota de
2.500,00 euros. La frontera del tope se fija en la deducción: 499,99 / 500,00 / 500,00 recortado.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Cap_499_99:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Cap_499_99:
  # u - 0,01 del tope: 20 % × 2.499,95 = 499,99 exactos → $499.99. Todavía por
  # debajo de los 500 euros del precepto y, por tanto, sin recorte.
  definition result.regional_gross_tax equals $2,499.95
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Cap_500_00:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Cap_500_00:
  # u del tope: 20 % × 2.500,00 = 500,00 exactos → $500.00. El tope es «hasta un
  # límite de 500 euros», de modo que el valor exacto cabe (ADR 003 §1.1, fila
  # «hasta U» → <=).
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Cap_500_01:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Cap_500_01:
  # u + 0,01 del tope: 20 % × 2.500,05 = 500,01, esto es $500.01 sin tope → el tope
  # recorta a $500.00 y el céntimo de más no se deduce.
  definition result.regional_gross_tax equals $2,500.05
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Cap_Rounding_Reaches_It:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Cap_Rounding_Reaches_It:
  # El redondeo del porcentaje toca el tope sin superarlo: 20 % × 2.499,99 = 499,998
  # → $500.00 por redondeo, no por recorte. La deducción es 500,00 igual que en los
  # dos casos anteriores, pero por otra razón.
  definition result.regional_gross_tax equals $2,499.99
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Cap_3000:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Cap_3000:
  # 20 % × 3.000,00 = 600,00 → el tope lo recorta a $500.00 (no $600.00).
  definition result.regional_gross_tax equals $3,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Cap_50000:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Cap_50000:
  # 20 % × 50.000,00 = 10.000,00 → tope de $500.00. El tope no crece con la cuota.
  definition result.regional_gross_tax equals $50,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $500.00
```

## 6. El párrafo segundo: la cuantía se repite por cada contribuyente con derecho

«la cuantía de la deducción será aplicable por cada uno de los contribuyentes que cumpla los
requisitos establecidos». La cuantía que se repite es la **ya acotada** por el tope y por el 20 %,
contribuyente a contribuyente, y el total es el producto por `qualifying_contributors` (nota de
redondeo del fragmento del Planner y ADR 003 §3.d.1: el producto por un entero no vuelve a
redondear). Casos con 36 años (nacido el `|1990-06-15|`), devengo `|2026-12-31|` y residencia `true`.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Count_Zero:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Count_Zero:
  # Ningún contribuyente con derecho en la unidad familiar: 200,00 × 0 = $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 0
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Count_Two:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Count_Two:
  # Dos contribuyentes que cumplen los requisitos y una cuota de 1.000,00:
  # 20 % × 1.000,00 = 200,00 por contribuyente → 200,00 × 2 = $400.00. Un módulo que
  # dedujera una sola vez daría $200.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 2
  assertion result.depopulation_residence_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Count_Three:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Count_Three:
  # Tres contribuyentes con cuota 1.000,00: 20 % × 1.000,00 = 200,00 cada uno →
  # 200,00 × 3 = $600.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 3
  assertion result.depopulation_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Count_Two_Capped:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Count_Two_Capped:
  # El tope es por contribuyente, no del total: con cuota 5.000,00 el 20 % es
  # 1.000,00, que se acota a 500,00 por cada uno → 500,00 × 2 = $1.000.00. Si el
  # tope fuera del total, saldría $500.00.
  definition result.regional_gross_tax equals $5,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 2
  assertion result.depopulation_residence_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Count_Three_Capped:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Count_Three_Capped:
  # Cuota 2.500,00: el 20 % es justo 500,00, luego no hay recorte y el producto es
  # 500,00 × 3 = $1.500.00.
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 3
  assertion result.depopulation_residence_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Count_Five_Equals_Quota:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Count_Five_Equals_Quota:
  # Cuota 2.000,00 → 20 % = 400,00 por contribuyente, sin tocar el tope. Con cinco
  # contribuyentes el total es 400,00 × 5 = 2.000,00, exactamente la cuota íntegra
  # autonómica que se minora: $2,000.00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 5
  assertion result.depopulation_residence_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Count_Six_Exceeds_Quota:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Count_Six_Exceeds_Quota:
  # La lectura literal del párrafo segundo no acota el total a la cuota: seis
  # contribuyentes con 400,00 cada uno dan 400,00 × 6 = $2,400.00 sobre una cuota
  # íntegra autonómica de 2.000,00. Se espera el producto del fragmento congelado
  # (nota de redondeo: «el producto por el número de contribuyentes con derecho es un
  # entero y no vuelve a redondear») y la duda queda abierta en el cierre JSON del
  # ticket, porque el art. 2.11.5 no trae el límite que el 2.11.3 sí escribe.
  definition result.regional_gross_tax equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 6
  assertion result.depopulation_residence_deduction = $2,400.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Count_Two_No_Requirements:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Count_Two_No_Requirements:
  # El párrafo segundo repite la cuantía «por cada uno de los contribuyentes que
  # cumpla los requisitos», no por cada declarante: si el único hecho probado es que
  # no se cumple el supuesto (40 años, nacido el 15-06-1986), el producto es
  # 0,00 × 2 = $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 2
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Closing_All_Requirements:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Closing_All_Requirements:
  # Caso de cierre con todas las piezas del precepto a la vez: 39 años (nacido el
  # 15-06-1987, devengo 31-12-2026), residencia durante todo el año natural en un
  # municipio de la delimitación, cuota íntegra autonómica 2.500,00 y dos
  # contribuyentes con derecho. 20 % × 2.500,00 = 500,00, que es justo el tope
  # (no lo supera) → 500,00 × 2 = $1,000.00.
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1987-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 2
  assertion result.depopulation_residence_deduction = $1,000.00
```

## 7. El requisito de residencia (`resided_whole_year_in_depopulation_municipality`)

«con residencia habitual durante todo el año natural en un municipio afectado por riesgo de
despoblamiento». El dato llega resuelto del llamador (ADR 003 §4.2: la delimitación de municipios es
una orden administrativa y el concepto de residencia habitual es el art. 72 LIRPF, ninguno de los dos
modulable aquí); lo que el módulo debe hacer es apagar la deducción cuando no se acredita.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Residence_False:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Residence_False:
  # La edad se cumple (36 años) pero no la residencia durante todo el año natural:
  # 20 % × 1.000,00 = 200,00 que no se deduce → $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals false
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Residence_False_With_Cap:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Residence_False_With_Cap:
  # Sin residencia acreditada el tope tampoco se aplica: cuota 5.000,00 y dos
  # contribuyentes darían 500,00 × 2 = 1.000,00 si el requisito se cumpliera; sin
  # residencia la salida es $0.00 (no $1,000.00 ni $500.00).
  definition result.regional_gross_tax equals $5,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals false
  definition result.qualifying_contributors equals 2
  assertion result.depopulation_residence_deduction = $0.00
```

## 8. Clase `negative_money`: suelo `$0` de la deducción

Una cuota íntegra autonómica negativa está fuera del dominio del llamador (`AGENTS.md`/ADR 003 §4.4),
pero la regla de las deducciones de la Oleada 2 es que la salida nunca es negativa (ADR 003 §4.1): el
suelo se aplica a **cada sumando**, de modo que un contribuyente con base negativa no resta a los
demás.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Negative_Quota:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Negative_Quota:
  # Cuota íntegra autonómica -1.000,00: 20 % × (-1.000,00) = -200,00, que el suelo
  # acota a $0.00. Sin suelo, la deducción negativa aumentaría la cuota.
  definition result.regional_gross_tax equals -$1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Negative_Cent:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Negative_Cent:
  # El negativo más pequeño: -0,01 → 20 % = -0,002 → $0.00 (y no -$0.00 ni un error
  # de redondeo hacia -1 céntimo).
  definition result.regional_gross_tax equals -$0.01
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Negative_Quota_Two_Contributors:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Negative_Quota_Two_Contributors:
  # El suelo es de cada sumando y no del total: con -10.000,00 de cuota y dos
  # contribuyentes, el producto 0,00 × 2 = $0.00. Sumar primero y acotar después
  # daría -4.000,00 y el test lo distingue.
  definition result.regional_gross_tax equals -$10,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 2
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB15_Negative_Contributors:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_Oracle_Cantabria_CB15_Negative_Contributors:
  # Un número de contribuyentes negativo está fuera de la precondición del llamador
  # (`qualifying_contributors >= 0`), pero la salida sigue siendo una deducción y no
  # puede ser negativa (ADR 003 §4.1): 200,00 × (-1) = -200,00 → $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals -1
  assertion result.depopulation_residence_deduction = $0.00
```

## 9. Lo que este ticket no tiene: escala, cuota íntegra y cadena de excepciones

- **Escala autonómica y columna «cuota íntegra» (ADR 003 §1.2).** El art. 2.11.5 no trae tramos,
  tipos marginales ni tabla: la deducción se aplica sobre una magnitud que ya está calculada, la cuota
  íntegra autonómica del art. 73 LIRPF, que entra como `regional_gross_tax` desde
  `Cantabria_scale.CantabriaGrossTax` (`consumes` del fragmento del backlog). La coherencia de la
  columna «cuota íntegra» del cuadro del BOE y el reparto del límite entre tramos contiguos se prueban
  en el ticket de la escala, no aquí; en este fichero la cuota íntegra es un dato y los casos del §2 a
  §8 la recorren de $0,00 a $50.000,00 para fijar el 20 % y el tope en toda la horquilla relevante.
- **Cadena de excepciones.** La `catala-metadata` congelada no publica ningún `label` ni
  `exception`, y el texto del 2.11.5 no declara incompatibilidad alguna con otras deducciones: no hay
  cadena de prelación que probar dentro del scope. Las incompatibilidades del art. 2.11 (2.11.1 con
  2.1, 2.11.2 con el 2.8) son de otros apartados y de otros tickets.

## 10. Trazabilidad de los casos

| Elemento del BOE | Casos | Valores probados |
| :--- | :--- | :--- |
| «menor de 40 años» (art. 2.11.5) | §2 | 39 años ($200.00), 40 años exactos ($0.00), 41 años ($0.00), 25 años ($200.00), el día del aniversario ($0.00), el día anterior ($200.00), el día siguiente ($0.00) |
| `boundary_dates` | §3 | fin de mes con aniversario el 30-01 y el 31-01; nacido el 29-02-1988 con devengo 31-12-2026, 28-02-2028, 29-02-2028 y 01-03-2028 |
| «el 20 % de su importe» | §4 | 246,91 / 200,00 / 200,01 / 200,00 / 0,00 / 0,00 / 0,01 / 0,02 / 0,03 |
| «hasta un límite de 500 euros» | §5 | 499,99 / 500,00 / 500,00 (recorte de 500,01) / 500,00 (por redondeo) / 500,00 / 500,00 |
| «por cada uno de los contribuyentes que cumpla los requisitos» (párrafo segundo) | §6 | 0, 1, 2, 3, 5 y 6 contribuyentes; tope por contribuyente ($1.000.00 con dos y cuota 5.000,00) |
| «con residencia habitual durante todo el año natural» | §7 | `false` con y sin tope → $0.00 |
| `negative_money` (suelo `$0`, ADR 003 §4.1) | §8 | -$1,000.00, -$0.01, -$10,000.00 con dos contribuyentes, -1 contribuyente |
