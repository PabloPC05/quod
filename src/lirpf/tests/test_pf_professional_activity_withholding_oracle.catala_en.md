> Using Pf_professional_activity_withholding

# Tests (Oracle) — W4-PF-03 Retención sobre rendimientos de actividades profesionales: 15 por ciento y 7 por ciento de inicio (Modelo 111)

Oracle ciego del ticket `W4-PF-03` (arts. RIRPF 75.1.c) y RIRPF 95.1, con el apoyo de RIRPF 95.2 y
del art. 101.5.a) LIRPF). Los valores esperados de este fichero están deducidos **a mano** del texto
fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del
módulo (`AGENTS.md` §5.2). Ningún caso se ha ajustado a la implementación: si un valor no cuadra, se
escala con el cierre JSON.

Texto fijado:

- `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (BOE-A-2007-6820), art. 75.1.c) líneas 2207–2215,
  art. 95.1 líneas 2997–3013 y art. 95.2 líneas 3015–3027.
- `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` (BOE-A-2006-20764),
  art. 101.5.a) líneas 3830–3836.

Interfaz probada: la `catala-metadata` congelada en `docs/wave4_backlog/pagos_a_cuenta.json`
(huella `03eaecf51be4a89db815aac92b72781d1f5d05f81fc154677bcc6ff83abed921`, la del texto congelado
con su salto de línea final; el bloque de la valla del módulo es byte a byte ese texto con
`rstrip("\n")`), scope `PfProfessionalActivityWithholding`.

## 1. Regla de cálculo que fijan los casos

Los tres porcentajes del texto y su encadenamiento:

- **Art. 95.1, párrafo primero** (vía art. 101.5.a) LIRPF, párrafo primero): «El 15 por ciento, en el
  caso de los rendimientos de actividades profesionales establecidos en vía reglamentaria». Ese tipo
  llega en el input `withholding_rate`, que W1-18 (`Withholdings.FixedWithholdings`) ya publica con
  el 7 por ciento del párrafo cuarto aplicado y con la reducción del 60 por ciento del párrafo final
  cuando corresponde. Este ticket **no** lo recalcula: lo consume.
- **Art. 95.1, párrafo segundo**: «en el caso de contribuyentes que inicien el ejercicio de
  actividades profesionales, el tipo de retención será del 7 por ciento en el período impositivo de
  inicio de actividades y en los dos siguientes, siempre y cuando no hubieran ejercido actividad
  profesional alguna en el año anterior a la fecha de inicio de las actividades». Son tres
  condiciones **acumulativas**: (i) estar en el período de inicio o en los dos siguientes, (ii) no
  haber ejercido actividad profesional alguna el año anterior y (iii) comunicarlo al pagador
  («los contribuyentes deberán comunicar al pagador de los rendimientos la concurrencia de dicha
  circunstancia»).
- **Art. 101.5.a), párrafo tercero** (idéntico en el párrafo final del art. 95.1): «Estos porcentajes
  se reducirán en un 60 por ciento cuando los rendimientos tengan derecho a la deducción en la cuota
  prevista en el artículo 68.4». «Estos porcentajes» incluye el 7 por ciento de inicio, de modo que
  en Ceuta y Melilla el 7 por ciento de inicio queda en 7 % × 40 % = **2,8 por ciento**.

De ahí, con la nomenclatura de los `internal` de la spec congelada:

- `start_up_period_applies` = el índice de período está en el de inicio (0) o en los dos siguientes
  (1 y 2), es decir `0 ≤ tax_periods_since_activity_start ≤ 2`.
- `start_up_seven_percent_applies` = `start_up_period_applies` **y** no haber ejercido actividad
  profesional el año anterior **y** haber comunicado la circunstancia al pagador.
- `start_up_rate` = 0,07 si `start_up_seven_percent_applies`, y 0,028 si además
  `income_obtained_in_ceuta_or_melilla_with_deduction` (el 7 por ciento reducido en un 60 por
  ciento: 0,07 × 0,4 = 0,028).
- `applicable_withholding_rate` = `start_up_rate` si `start_up_seven_percent_applies`; en cualquier
  otro caso, `withholding_rate` tal como llega («No obstante lo dispuesto en el párrafo anterior»
  sustituye el tipo general solo cuando concurren las tres condiciones).
- `withholding_base` = `gross_income_paid`: el art. 95.1, párrafo primero, manda retener «sobre los
  ingresos íntegros satisfechos», sin minoración alguna. Una base negativa conserva su signo
  (ADR 023 §2).
- `withholding_amount` = `withholding_base` × `applicable_withholding_rate`, con **un solo**
  redondeo al céntimo (ADR 003 §3.d): el tipo se compone en `decimal` y el producto se convierte a
  `money` una vez. Prohibido `(base × 7 %) × 40 %` sobre `money`.

Los tipos se publican como fracción en `[0, 1]` (`7 %` = `0.07`), la unidad única del proyecto
(ADR 003 §3.e.2 y `rounding_notes` del ticket).

Lo que este ticket **no** calcula: el 7 por ciento del párrafo cuarto (supuestos de las letras a) a
d) del art. 95.1: recaudadores municipales, mediadores de seguros con auxiliares externos, delegados
comerciales de Loterías y Apuestas del Estado y actividades del IAE con el umbral de 15.000 euros y
el 75 por ciento) ni la reducción del 60 por ciento sobre el tipo que llega de W1-18: viajan dentro
de `withholding_rate`. El art. 95.2 (delimitación de qué es actividad profesional) y el art. 95.3
(las cantidades a sueldo de una empresa son rendimientos del trabajo) son calificaciones previas del
llamador, no cálculos: el art. 75.1.c) solo fija que los rendimientos de actividades profesionales
están sujetos a retención.

## 2. Umbrales y puntos probados

Los umbrales del backlog para este ticket son **porcentajes e índices de período**, no importes: el
ticket no declara ningún umbral en dinero (`boundary_thresholds` no trae ningún `$…`), de modo que
`check_boundaries.py` no tiene fronteras de dinero que exigir y las pruebas de importe de este
fichero son las de la base: `$0`, `$0.01` y un importe negativo literal.

| Umbral | Naturaleza | Puntos probados | Caso |
| --- | --- | --- | --- |
| 15 % | porcentaje exacto del párrafo primero | `0.15` aplicado | §3.1, §3.2, §3.3, §3.4, §4.4, §4.5, §4.6, §4.7 |
| 7 % | porcentaje exacto del párrafo segundo | `0.07` aplicado | §4.1, §4.2, §4.3, §4.8 |
| 2,8 % | `0,07 × 0,4` del párrafo final | `0.028` aplicado | §5.1, §5.2, §5.3, §5.4, §5.5 |
| índice 0 del período de inicio | primer punto del tramo | `0` | §4.1, §4.6, §5.1 |
| índice 1 del período de inicio | primer período siguiente | `1` | §4.2, §4.7, §5.3 |
| índice 2 del período de inicio | segundo y último período siguiente | `2` | §4.3, §5.4, §5.5 |
| índice 3 del período de inicio | primer punto fuera del tramo | `3` | §4.4 |
| índice −1 (anterior al inicio) | punto imposible, al otro lado del tramo | `-1` | §4.5 |

Un índice de período es un entero, así que su frontera no admite `u ± 0.01`: el par que la cubre es
el último índice dentro del tramo (§4.3, `2`) y el primero fuera (§4.4, `3`), más el `0` del §4.1 y
el `-1` del §4.5 por el lado inferior.

Clase de entrada: `negative_money` (la única declarada por el ticket, `edge_classes_strict: true`),
cubierta con dos importes negativos literales: `-$1,234.56` con el tipo general (§6.1) y con el 7 por
ciento de inicio (§6.2). El ticket no declara `zero_divisor`, `empty_and_singleton_list` ni
`boundary_dates` y la interfaz congelada no los admite: el scope no divide por ningún campo (no hay
base, divisor, meses, días, períodos contables ni cotitulares: `zero_divisor_fields` está vacío), no
tiene listas ni fechas entre sus entradas.

Todos los casos definen **las seis** entradas del scope, para que ninguno dependa de una entrada no
fijada: `gross_income_paid`, `withholding_rate`, `tax_periods_since_activity_start`,
`professional_activity_exercised_in_year_before_start`,
`start_up_conditions_communicated_to_payer` e
`income_obtained_in_ceuta_or_melilla_with_deduction`.

## 3. El 15 por ciento del párrafo primero y las fronteras de la base

### 3.1 Base de `$10,000.00` con el tipo general: 1.500,00 retenidos

Caso de control sin ningún supuesto de inicio: período 5 (fuera del tramo), sin comunicación y con
actividad profesional el año anterior. `applicable_withholding_rate = withholding_rate = 0.15`
(art. 95.1, párrafo primero); `withholding_base = $10,000.00`; `withholding_amount = $10,000.00 ×
0.15 = $1,500.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_General_Rate_Ten_Thousand:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_General_Rate_Ten_Thousand:
  # Ingresos íntegros satisfechos del art. 95.1, párrafo primero.
  definition result.gross_income_paid equals $10,000.00
  # Tipo del 15 por ciento que llega de W1-18 (art. 101.5.a, párrafo primero LIRPF).
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  # Sin supuesto de inicio el tipo es el del párrafo primero: 0,15.
  assertion result.applicable_withholding_rate = 0.15
  # Base = ingresos íntegros: $10,000.00.
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,15 = $1,500.00.
  assertion result.withholding_amount = $1,500.00
```

### 3.2 Frontera `$0` de la base: la retención es nula

`gross_income_paid = $0.00` con el tipo general. La base conserva el importe satisfecho
(`$0.00`) y `$0.00 × 0.15 = $0.00`: no hay suelo ni umbral que active nada, el art. 95.1 retiene
sobre lo satisfecho y no se satisface nada.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Base_Zero:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Base_Zero:
  definition result.gross_income_paid equals $0.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $0.00
  # $0.00 x 0,15 = $0.00.
  assertion result.withholding_amount = $0.00
```

### 3.3 Frontera `$0.01` de la base: un céntimo que no llega a retenerse

`gross_income_paid = $0.01`: `$0.01 × 0.15 = $0.0015`, que redondeado una sola vez al céntimo es
`$0.00`. La base no se redondea a cero —es el importe satisfecho— pero la retención sí.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Base_One_Cent:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Base_One_Cent:
  definition result.gross_income_paid equals $0.01
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $0.01
  # $0.01 x 0,15 = $0.0015 -> $0.00.
  assertion result.withholding_amount = $0.00
```

### 3.4 Un solo redondeo en la base grande: `$99,999.99` al 15 por ciento

`$99,999.99 × 0.15 = $14,999.9985`, que al céntimo es `$15,000.00`. El caso distingue el redondeo
único (ADR 003 §3.d) del doble: si el tipo se descompusiera en dos productos sucesivos sobre
`money` el céntimo final podría perderse.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_General_Rate_Single_Rounding:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_General_Rate_Single_Rounding:
  definition result.gross_income_paid equals $99,999.99
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 7
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $99,999.99
  # $99,999.99 x 0,15 = $14,999.9985 -> $15,000.00.
  assertion result.withholding_amount = $15,000.00
```

### 3.5 Un tipo de entrada nulo se propaga sin inventar el 15 por ciento

`withholding_rate = 0.00` fuera del tramo de inicio: «No obstante lo dispuesto en el párrafo
anterior» solo actúa cuando concurren las tres condiciones del párrafo segundo, y aquí no concurren
ninguna, de modo que el tipo aplicable es el que entrega el llamador, cero, y la retención es nula.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Input_Rate_Zero_Pass_Through:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Input_Rate_Zero_Pass_Through:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.00
  definition result.tax_periods_since_activity_start equals 4
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.00
  assertion result.withholding_base = $1,000.00
  # $1,000.00 x 0,00 = $0.00.
  assertion result.withholding_amount = $0.00
```

## 4. El 7 por ciento del período de inicio y el tramo de los tres períodos

El párrafo segundo del art. 95.1 enumera «el período impositivo de inicio de actividades y los dos
siguientes»: el tramo es `0`, `1` y `2`, y en los tres el tipo es 0,07 **siempre que** no se hubiera
ejercido actividad profesional alguna el año anterior y se comunique la circunstancia al pagador.

### 4.1 Índice `0`, el período impositivo de inicio: 7 por ciento

`tax_periods_since_activity_start = 0`, sin ejercicio previo y con comunicación: concurren las tres
condiciones. `applicable_withholding_rate = 0.07` (sustituye al 0,15 de entrada);
`withholding_amount = $10,000.00 × 0.07 = $700.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Period_Index_Zero:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Period_Index_Zero:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 0
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  # Período de inicio de actividades: 7 por ciento (art. 95.1, párrafo segundo).
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,07 = $700.00.
  assertion result.withholding_amount = $700.00
```

### 4.2 Índice `1`, el primero de «los dos siguientes»: sigue el 7 por ciento

`tax_periods_since_activity_start = 1` con las otras dos condiciones: el párrafo segundo dice «y en
los dos siguientes», así que el primero de ellos mantiene el 0,07. `$10,000.00 × 0.07 = $700.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Period_Index_One:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Period_Index_One:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,07 = $700.00.
  assertion result.withholding_amount = $700.00
```

### 4.3 Índice `2`, el segundo y último de «los dos siguientes»: 7 por ciento

Último período del tramo: `tax_periods_since_activity_start = 2`.
`$10,000.00 × 0.07 = $700.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Period_Index_Two_Last:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Period_Index_Two_Last:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 2
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,07 = $700.00.
  assertion result.withholding_amount = $700.00
```

### 4.4 Frontera del tramo, índice `3`: vuelve el 15 por ciento

Tercer período siguiente al de inicio. «En los dos siguientes» agota el 7 por ciento en el índice 2,
de modo que en el índice 3 vuelve el tipo del párrafo primero: `withholding_rate = 0.15`, aunque las
otras dos condiciones del párrafo segundo sigan concurriendo. `$10,000.00 × 0.15 = $1,500.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Period_Index_Three_Out:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Period_Index_Three_Out:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 3
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  # Fuera de «el período impositivo de inicio y los dos siguientes».
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,15 = $1,500.00.
  assertion result.withholding_amount = $1,500.00
```

### 4.5 Frontera inferior del tramo, índice `−1`: no es un período de inicio

Un índice negativo describe un período anterior al de inicio de la actividad, que no es «el período
impositivo de inicio de actividades» ni ninguno de «los dos siguientes». El 7 por ciento no puede
aplicarse antes de que exista el inicio: `applicable_withholding_rate = 0.15`.
`$10,000.00 × 0.15 = $1,500.00`. El caso fija que el tramo tiene los dos extremos acotados
(`0 ≤ índice ≤ 2`) y no solo el superior.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Period_Index_Minus_One:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Period_Index_Minus_One:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals -1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $10,000.00
  assertion result.withholding_amount = $1,500.00
```

### 4.6 Primera condición incumplida: ejerció actividad profesional el año anterior

Período de inicio (`0`) y comunicación al pagador, pero «hubieran ejercido actividad profesional
alguna en el año anterior a la fecha de inicio»: la condición del párrafo segundo es acumulativa y
no se cumple, luego el tipo es el general. `$10,000.00 × 0.15 = $1,500.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Exercised_Before:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Exercised_Before:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 0
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,15 = $1,500.00.
  assertion result.withholding_amount = $1,500.00
```

### 4.7 Segunda condición incumplida: no se comunicó al pagador

Período `1` sin ejercicio previo, pero sin la comunicación que exige el párrafo segundo («los
contribuyentes deberán comunicar al pagador de los rendimientos la concurrencia de dicha
circunstancia, quedando obligado el pagador a conservar la comunicación debidamente firmada»): sin
comunicación no hay 7 por ciento. `$10,000.00 × 0.15 = $1,500.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Not_Communicated:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Not_Communicated:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,15 = $1,500.00.
  assertion result.withholding_amount = $1,500.00
```

### 4.8 El 7 por ciento del párrafo cuarto que llega de W1-18 se consume tal cual

`withholding_rate = 0.07` es el tipo de los supuestos de las letras a) a d) del párrafo cuarto
(recaudadores municipales, mediadores de seguros con auxiliares externos, delegados comerciales de
Loterías y Apuestas del Estado y actividades del IAE con el umbral de 15.000 euros y el 75 por
ciento), que este ticket no recalcula. Fuera del tramo de inicio el tipo aplicable es ese 0,07:
`$10,000.00 × 0.07 = $700.00`. El caso prueba que el scope no impone el 15 por ciento por su cuenta.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Paragraph_Four_Rate_Pass_Through:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Paragraph_Four_Rate_Pass_Through:
  definition result.gross_income_paid equals $10,000.00
  # El 7 por ciento del párrafo cuarto, ya calculado por W1-18.
  definition result.withholding_rate equals 0.07
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,07 = $700.00.
  assertion result.withholding_amount = $700.00
```

## 5. El 2,8 por ciento: el 7 por ciento de inicio reducido en un 60 por ciento

«Estos porcentajes se reducirán en un 60 por ciento cuando los rendimientos tengan derecho a la
deducción en la cuota prevista en el artículo 68.4» alcanza al 7 por ciento de inicio, porque es uno
de «estos porcentajes» del art. 101.5.a) (párrafo tercero), transcrito idéntico en el párrafo final
del art. 95.1. `0,07 × (1 − 0,60) = 0,07 × 0,40 = 0,028`.

### 5.1 Inicio de actividad en Ceuta o Melilla con derecho a la deducción: 2,8 por ciento

Concurren las tres condiciones del párrafo segundo y además
`income_obtained_in_ceuta_or_melilla_with_deduction = true`:
`applicable_withholding_rate = 0.028`. `withholding_base = $10,000.00`;
`withholding_amount = $10,000.00 × 0.028 = $280.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Ceuta_Melilla_Ten_Thousand:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Ceuta_Melilla_Ten_Thousand:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 0
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  # 0,07 x (1 - 0,60) = 0,028.
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,028 = $280.00.
  assertion result.withholding_amount = $280.00
```

### 5.2 Sin supuesto de inicio, la reducción ya viene dentro del tipo de entrada

Período 5 fuera del tramo con `withholding_rate = 0.028`: es el 7 por ciento del párrafo cuarto ya
reducido por W1-18. El scope lo consume sin volver a reducirlo (si lo redujera otra vez, el tipo
sería 0,0112 y la retención `$112.00`). `$10,000.00 × 0.028 = $280.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Ceuta_Melilla_Rate_Pass_Through:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Ceuta_Melilla_Rate_Pass_Through:
  definition result.gross_income_paid equals $10,000.00
  # 7 por ciento reducido en un 60 por ciento que ya entrega W1-18.
  definition result.withholding_rate equals 0.028
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,028 = $280.00.
  assertion result.withholding_amount = $280.00
```

### 5.3 Un solo redondeo también en la reducción: `$0.21` al 2,8 por ciento

El caso distingue la conversión única del ADR 003 §3.d del encadenamiento prohibido. Con el tipo
compuesto en `decimal` el producto exacto es `$0.21 × 0.028 = $0.00588`, que al céntimo es
`$0.01`. Con dos redondeos sobre `money` —`$0.21 × 0.07 = $0.0147 → $0.01`, y luego
`$0.01 × 0.40 = $0.004 → $0.00`— la retención saldría `$0.00`: la diferencia es el hallazgo.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Ceuta_Single_Rounding:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Ceuta_Single_Rounding:
  definition result.gross_income_paid equals $0.21
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = $0.21
  # $0.21 x 0,028 = $0.00588 -> $0.01 (y no $0.00 del doble redondeo).
  assertion result.withholding_amount = $0.01
```

### 5.4 La base grande del 2,8 por ciento

`gross_income_paid = $12,345.67` en el índice 2 del tramo, en Ceuta o Melilla con derecho a la
deducción: `$12,345.67 × 0.028 = $345.67876 → $345.68`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Ceuta_Twelve_Thousand:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Ceuta_Twelve_Thousand:
  definition result.gross_income_paid equals $12,345.67
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 2
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = $12,345.67
  # $12,345.67 x 0,028 = $345.67876 -> $345.68.
  assertion result.withholding_amount = $345.68
```

### 5.5 Un tipo de entrada de 0,028 en el tramo de inicio no sube al 7 por ciento

Caso de control del encadenamiento de excepciones: en el índice 2 con las tres condiciones
concurrentes y en Ceuta o Melilla, el resultado es el mismo tanto si el scope sustituye el tipo de
entrada por el 7 por ciento y luego lo reduce (0,07 × 0,40 = 0,028) como si mantiene el 0,028 que ya
llega reducido de W1-18. Se fija el valor común para que la duda no cambie ningún resultado:
`applicable_withholding_rate = 0.028`, `withholding_amount = $10,000.00 × 0.028 = $280.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Start_Up_Ceuta_Input_Already_Reduced:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Start_Up_Ceuta_Input_Already_Reduced:
  definition result.gross_income_paid equals $10,000.00
  definition result.withholding_rate equals 0.028
  definition result.tax_periods_since_activity_start equals 2
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = $10,000.00
  # $10,000.00 x 0,028 = $280.00.
  assertion result.withholding_amount = $280.00
```

## 6. Clase `negative_money`: ingresos íntegros negativos

El art. 95.1, párrafo primero, manda retener «el tipo de retención del 15 por ciento sobre los
ingresos íntegros satisfechos» y **no contiene ninguna cláusula de no negatividad**: no dice «no
podrá ser negativo», ni «sin que pueda resultar negativa», ni «en todo caso será cero». El ADR 003
§4.1 tasa el recorte a `$0` en los arts. 20, 32.2.4.º, 50 y 64 LIRPF y en las deducciones en cuota, y
concluye: «Fuera de esos casos el signo se conserva y se ve». El art. 95.1 no es ninguno de ellos, y
la nota del Planner sobre `gross_income_paid` en `docs/wave4_backlog/pagos_a_cuenta.json` lo llama
«base de la retención de la actividad profesional», sin acotación alguna. De ahí, con el ADR 023 §2,
que la base y el importe conserven el signo del importe satisfecho.

Las dos aserciones de `withholding_base` de esta sección (§6.1 y §6.2) son las únicas que la
verificación ciega del ticket marca en rojo, y por eso su resultado es 18 de 20 casos en los tres
backends. Los valores no se tocan: salen del art. 95.1 y de los ADR 003 §4.1 y 023 §2, no de ninguna
ejecución (AGENTS.md §5.2), y la discrepancia va como duda de severidad alta con `needs_adr` en
`docs/ticket_reports/W4-PF-03__oracle.json`. Si el ADR que la cierre decide que la base se acota, el
suelo tendrá que aplicarse a los dos `output` a la vez —`withholding_base` y `withholding_amount`,
porque el importe es la base por el tipo— y los esperados de §6.1 y §6.2 pasarán a `$0.00` / `$0.00`;
mientras no lo decida, el esperado es el signo del importe satisfecho, que es lo que el texto fija.

### 6.1 Importe negativo con el tipo general

`gross_income_paid = -$1,234.56` con `withholding_rate = 0.15`:
`-$1,234.56 × 0.15 = -$185.184 → -$185.18`. La base conserva el signo.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Negative_Income_General_Rate:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Negative_Income_General_Rate:
  definition result.gross_income_paid equals -$1,234.56
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  # La base conserva el signo del importe satisfecho.
  assertion result.withholding_base = -$1,234.56
  # -$1,234.56 x 0,15 = -$185.184 -> -$185.18.
  assertion result.withholding_amount = -$185.18
```

### 6.2 Importe negativo con el 7 por ciento de inicio

`gross_income_paid = -$1,234.56` en el período de inicio con las tres condiciones:
`-$1,234.56 × 0.07 = -$86.4192 → -$86.42`.

```catala
#[test]
declaration scope Test_Oracle_W4PF03_Negative_Income_Start_Up_Rate:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Oracle_W4PF03_Negative_Income_Start_Up_Rate:
  definition result.gross_income_paid equals -$1,234.56
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 0
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = -$1,234.56
  # -$1,234.56 x 0,07 = -$86.4192 -> -$86.42.
  assertion result.withholding_amount = -$86.42
```

## 7. Resumen de casos

| # | Caso | Tipo aplicable | Base | Retención |
| --- | --- | --- | --- | --- |
| 1 | `General_Rate_Ten_Thousand` | 0,15 | $10,000.00 | $1,500.00 |
| 2 | `Base_Zero` | 0,15 | $0.00 | $0.00 |
| 3 | `Base_One_Cent` | 0,15 | $0.01 | $0.00 |
| 4 | `General_Rate_Single_Rounding` | 0,15 | $99,999.99 | $15,000.00 |
| 5 | `Input_Rate_Zero_Pass_Through` | 0,00 | $1,000.00 | $0.00 |
| 6 | `Start_Up_Period_Index_Zero` | 0,07 | $10,000.00 | $700.00 |
| 7 | `Start_Up_Period_Index_One` | 0,07 | $10,000.00 | $700.00 |
| 8 | `Start_Up_Period_Index_Two_Last` | 0,07 | $10,000.00 | $700.00 |
| 9 | `Start_Up_Period_Index_Three_Out` | 0,15 | $10,000.00 | $1,500.00 |
| 10 | `Start_Up_Period_Index_Minus_One` | 0,15 | $10,000.00 | $1,500.00 |
| 11 | `Start_Up_Exercised_Before` | 0,15 | $10,000.00 | $1,500.00 |
| 12 | `Start_Up_Not_Communicated` | 0,15 | $10,000.00 | $1,500.00 |
| 13 | `Paragraph_Four_Rate_Pass_Through` | 0,07 | $10,000.00 | $700.00 |
| 14 | `Start_Up_Ceuta_Melilla_Ten_Thousand` | 0,028 | $10,000.00 | $280.00 |
| 15 | `Ceuta_Melilla_Rate_Pass_Through` | 0,028 | $10,000.00 | $280.00 |
| 16 | `Start_Up_Ceuta_Single_Rounding` | 0,028 | $0.21 | $0.01 |
| 17 | `Start_Up_Ceuta_Twelve_Thousand` | 0,028 | $12,345.67 | $345.68 |
| 18 | `Start_Up_Ceuta_Input_Already_Reduced` | 0,028 | $10,000.00 | $280.00 |
| 19 | `Negative_Income_General_Rate` | 0,15 | -$1,234.56 | -$185.18 |
| 20 | `Negative_Income_Start_Up_Rate` | 0,07 | -$1,234.56 | -$86.42 |

Lo que este fichero **no** prueba, porque la interfaz congelada no lo expone ni el ticket lo
alcanza: la escala del IRPF (este ticket no aplica ninguna escala ni tramo de base liquidable, de
modo que no hay columna «cuota íntegra» que comprobar), el umbral de 15.000 euros y el 75 por ciento
de la letra d) del párrafo cuarto (viajan como hecho en `withholding_rate` desde W1-18), el art. 95.2
(calificación previa) y el art. 95.3 (rendimientos del trabajo).
