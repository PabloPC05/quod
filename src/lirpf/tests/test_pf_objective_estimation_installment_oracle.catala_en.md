> Using Pf_objective_estimation_installment

# Tests (Oracle) — W4-PF-01 Pago fraccionado trimestral en estimación objetiva (Modelo 131)

Oracle ciego del ticket `W4-PF-01` de la Oleada 4 (`docs/wave4_backlog/pagos_a_cuenta.json`), sobre
el scope `PfObjectiveEstimationInstallment` del módulo `Pf_objective_estimation_installment`. Cada
valor esperado de este fichero está deducido **a mano** del texto legal fijado y de la spec
congelada, con la aritmética escrita al lado de cada caso; **no** procede de ninguna ejecución del
módulo ni de la lectura del código del Coder o de sus tests (`AGENTS.md` §2 y §5.2). Ningún caso se
ha ajustado a la implementación: si un valor no cuadra, se escala con el cierre JSON.

Texto fijado: `sources/lirpf_35_2006/2026/pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md`
(BOE-A-2007-6820, instantánea `RIRPF_439_2007_PRE2027_A`), artículos 110.1.b), 110.2, 110.3.b).1.º,
110.3.c) y 111.1. Interfaz probada: la `catala-metadata` congelada por el Planner, huella
`8fc9e4a7b31ff730194a752eced28f5951e71a41702562339f79e2a0455eafbf`. Todos los escenarios se
declaran con el prefijo `Test_W4PF01_`.

## 0. Texto fijado que se aplica

```text
b) Por las actividades que estuvieran en el método de estimación objetiva, el 4 por ciento de los rendimientos netos resultantes de la aplicación de dicho método en función de los datos-base del primer día del año a que se refiere el pago fraccionado o, en caso de inicio de actividades, del día en que éstas hubiesen comenzado.

No obstante, en el supuesto de actividades que tengan sólo una persona asalariada el porcentaje anterior será el 3 por ciento, y en el supuesto de que no disponga de personal asalariado dicho porcentaje será el 2 por ciento.

Cuando alguno de los datos-base no pudiera determinarse el primer día del año, se tomará, a efectos del pago fraccionado, el correspondiente al año inmediato anterior. En el supuesto de que no pudiera determinarse ningún dato-base, el pago fraccionado consistirá en el 2 por ciento del volumen de ventas o ingresos del trimestre.

2\. Los porcentajes señalados en el apartado anterior se reducirán en un 60 por ciento para las actividades económicas que tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de la Ley del Impuesto.

3\. De la cantidad resultante por aplicación de lo dispuesto en los apartados anteriores, se podrán deducir, en su caso:

b) Las retenciones practicadas y los ingresos a cuenta efectuados conforme a lo dispuesto en los artículos 95 y 104 de este Reglamento correspondientes al trimestre, cuando se trate de:

1.º Actividades económicas que determinen su rendimiento neto por el método de estimación objetiva. No obstante, cuando el importe de las retenciones e ingresos a cuenta soportados en el trimestre sea superior a la cantidad resultante por aplicación de lo dispuesto en las letras b) y c) del apartado 1 anterior, así como, en su caso, de lo dispuesto en el apartado 2 anterior, podrá deducirse dicha diferencia en cualquiera de los siguientes pagos fraccionados correspondientes al mismo período impositivo cuyo importe positivo lo permita y hasta el límite máximo de dicho importe.

c) Cuando la cuantía de los rendimientos netos de actividades económicas del ejercicio anterior sea igual o inferior a 12.000 euros, el importe que resulte del siguiente cuadro:

|  |  |
| --- | --- |
| Cuantía de los rendimientos netos del ejercicio anterior – Euros | Importe de la minoración – Euros |
| Igual o inferior a 9.000 | 100 |
| Entre 9.000,01 y 10.000 | 75 |
| Entre 10.000,01 y 11.000 | 50 |
| Entre 11.000,01 y 12.000 | 25 |

Cuando el importe de la minoración prevista en esta letra sea superior a la cantidad resultante por aplicación de lo dispuesto en los apartados anteriores y en las letras a) y b) de este apartado, la diferencia podrá deducirse en cualquiera de los siguientes pagos fraccionados correspondientes al mismo período impositivo cuyo importe positivo lo permita y hasta el límite máximo de dicho importe.

4\. Los contribuyentes podrán aplicar en cada uno de los pagos fraccionados porcentajes superiores a los indicados.

Cuando de la aplicación de lo dispuesto en el artículo anterior no resultasen cantidades a ingresar, los contribuyentes presentarán una declaración negativa.
```

## 1. La cadena de cálculo que fijan los casos

1. `staff_based_percentage` — art. 110.1.b), párrafos primero y segundo: con `salaried_workers_count
   = 0` no hay personal asalariado y el porcentaje es el 2 por ciento; con `= 1` la actividad tiene
   «sólo una persona asalariada» y es el 3 por ciento; con `>= 2` rige el tipo general del 4 por
   ciento. Los cortes son exactos porque el texto enumera los dos supuestos especiales sin horquilla.
2. `statutory_percentage` — art. 110.1.b), párrafo tercero, segunda frase: si no puede determinarse
   «ningún dato-base», el pago fraccionado «consistirá en el 2 por ciento del volumen de ventas o
   ingresos del trimestre». La regla especial del párrafo tercero prevalece sobre el porcentaje por
   personal asalariado. En todo lo demás, `statutory_percentage` es `staff_based_percentage`.
3. `percentage_after_ceuta_or_melilla_reduction` — art. 110.2: los porcentajes **del apartado 1** se
   reducen en un 60 por ciento, es decir se multiplican por el 40 por ciento, cuando la actividad
   tiene derecho a la deducción en la cuota del art. 68.4 LIRPF. El 2 por ciento del párrafo tercero
   es también un porcentaje del apartado 1, así que la reducción le alcanza igual.
4. `applicable_percentage` — art. 110.4: el contribuyente «podrá aplicar … porcentajes superiores a
   los indicados», de modo que el tipo aplicable es el máximo entre el que fija la ley (ya reducido,
   si procede, por el art. 110.2) y el voluntario. Un porcentaje voluntario inferior no rebaja el
   legal.
5. `installment_base` — art. 110.1.b), párrafo primero: los «rendimientos netos resultantes de la
   aplicación de dicho método en función de los datos-base del primer día del año», que el llamador
   entrega ya cuantificados en `objective_estimation_net_income`; sin dato-base, el «volumen de
   ventas o ingresos del trimestre» de `quarter_sales_or_income_volume`.
6. `installment_before_deductions` = `installment_base` × `applicable_percentage`, con un solo
   redondeo al céntimo (ADR 003 §3.d: el porcentaje se arrastra en `decimal` y se aplica una sola vez
   sobre la base).
7. `retentions_deduction` = mín(`retentions_and_payments_on_account_for_quarter`,
   `installment_before_deductions`), con suelo en cero; `retentions_excess_carried_forward` = el
   exceso que el art. 110.3.b).1.º permite arrastrar a los pagos siguientes del mismo período.
8. `deduction_ceiling` = `installment_before_deductions` − `retentions_deduction`, que es exactamente
   «la cantidad resultante por aplicación de lo dispuesto en los apartados anteriores y en las letras
   a) y b) de este apartado» contra la que el art. 110.3.c) mide su minoración.
9. `prior_year_income_minoracion` — art. 110.3.c): 100 con rendimientos del ejercicio anterior
   `<= $9,000.00`; 75 entre `$9,000.01` y `$10,000.00`; 50 entre `$10,000.01` y `$11,000.00`; 25 entre
   `$11,000.01` y `$12,000.00`; 0 por encima de `$12,000.00`. Los tramos son cerrados porque el cuadro
   los cierra por las dos columnas («Igual o inferior a 9.000», «Entre 9.000,01 y 10.000»…) y `money`
   tiene dos decimales: el límite pertenece al tramo inferior (ADR 003 §1.2).
10. `prior_year_minoracion_deduction` = mín(`prior_year_income_minoracion`, `deduction_ceiling`) y
    `prior_year_minoracion_carried_forward` = el resto.
11. `installment_payment` = `deduction_ceiling` − `prior_year_minoracion_deduction`, con suelo en
    `$0.00`: art. 111.1, párrafo segundo, «cuando … no resultasen cantidades a ingresar, los
    contribuyentes presentarán una declaración negativa», de modo que el importe a ingresar nunca es
    negativo.

Entradas neutras en todos los casos que no prueban esa rama: `quarter_sales_or_income_volume =
$0.00` cuando hay dato-base (para que el caso no dependa de qué base elige el módulo),
`income_obtained_in_ceuta_or_melilla_with_deduction = false`, `voluntary_higher_percentage = Absent`,
`retentions_and_payments_on_account_for_quarter = $0.00` y `prior_year_net_income = $30,000.00`
(por encima de 12.000, sin minoración).

## 2. Umbrales y puntos probados

| Umbral del backlog | Artículo | Puntos que se prueban |
| --- | --- | --- |
| `4 %` | art. 110.1.b), párrafo primero | valor exacto con 2 y con 10 personas asalariadas |
| `3 %` | art. 110.1.b), párrafo segundo | valor exacto con una única persona asalariada |
| `2 %` | art. 110.1.b), párrafos segundo y tercero | valor exacto con cero personas asalariadas y como tipo del párrafo tercero sin dato-base |
| `$9,000.00` | art. 110.3.c), primera fila | `$8,999.99`, `$9,000.00` y `$9,000.01` |
| `$10,000.00` | art. 110.3.c), segunda fila | `$9,999.99`, `$10,000.00` y `$10,000.01` |
| `$11,000.00` | art. 110.3.c), tercera fila | `$10,999.99`, `$11,000.00` y `$11,000.01` |
| `$12,000.00` | art. 110.3.c), cuarta fila y encabezado | `$11,999.99`, `$12,000.00` y `$12,000.01` |
| `$0` | art. 111.1, párrafo segundo | `$0.00` y `$0.01` en la base y en el volumen |

El cuadro del art. 110.3.c) no es una escala con «cuota íntegra»: es una lista de cuatro importes
fijos cerrada por las dos columnas del BOE, de modo que no hay columna de cuota íntegra que
comprobar. Lo que sí se verifica es la coherencia del cuadro —tramos contiguos sin hueco ni solape
(9.000 | 9.000,01-10.000 | 10.000,01-11.000 | 11.000,01-12.000), importes decrecientes 100 > 75 > 50 >
25 y ausencia de minoración por encima de 12.000— y que cada frontera cae en el tramo inferior.

Clase de entrada declarada por el ticket: `negative_money`, que se cubre con rendimiento neto
negativo (§10), volumen de ventas negativo (§10), rendimientos del ejercicio anterior negativos (§8)
y retenciones negativas (§7.7). El ticket no declara `zero_divisor`, `empty_and_singleton_list` ni
`boundary_dates`: el scope no divide por ningún campo ni recorre listas ni maneja fechas, así que no
hay evidencia que aportar de esas tres clases.

## 3. Porcentaje según el personal asalariado (art. 110.1.b), párrafos primero y segundo)

### 3.1 Sin personal asalariado: el 2 por ciento

`salaried_workers_count = 0` → «no disponga de personal asalariado dicho porcentaje será el 2 por
ciento». Base `$10,000.00`; `installment_before_deductions = $10,000.00 × 2 % = $200.00`; sin
retenciones ni minoración → `installment_payment = $200.00`.

```catala
#[test]
declaration scope Test_W4PF01_No_Workers_Two_Percent:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_No_Workers_Two_Percent:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $10,000.00 × 2 % = $200.00
  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $200.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 3.2 Una única persona asalariada: el 3 por ciento

`salaried_workers_count = 1` → «actividades que tengan sólo una persona asalariada el porcentaje
anterior será el 3 por ciento». `$10,000.00 × 3 % = $300.00` → `installment_payment = $300.00`.

```catala
#[test]
declaration scope Test_W4PF01_One_Worker_Three_Percent:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_One_Worker_Three_Percent:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 1
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $10,000.00 × 3 % = $300.00
  assertion result.applicable_installment_percentage = 3%
  assertion result.installment_payment = $300.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 3.3 Dos personas asalariadas: el tipo general del 4 por ciento

`salaried_workers_count = 2` no es ninguno de los dos supuestos especiales (ni «sólo una» ni
«ninguna»), así que rige el 4 por ciento. `$10,000.00 × 4 % = $400.00`.

```catala
#[test]
declaration scope Test_W4PF01_Two_Workers_Four_Percent:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Two_Workers_Four_Percent:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $10,000.00 × 4 % = $400.00
  assertion result.applicable_installment_percentage = 4%
  assertion result.installment_payment = $400.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 3.4 Diez personas asalariadas: el 4 por ciento no tiene techo superior

El texto no fija ningún tramo por encima de dos personas asalariadas, de modo que el tipo sigue
siendo el 4 por ciento. `$10,000.00 × 4 % = $400.00`.

```catala
#[test]
declaration scope Test_W4PF01_Ten_Workers_Four_Percent:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Ten_Workers_Four_Percent:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 10
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $10,000.00 × 4 % = $400.00
  assertion result.applicable_installment_percentage = 4%
  assertion result.installment_payment = $400.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

## 4. Excepción del párrafo tercero: sin dato-base, el 2 por ciento del volumen del trimestre

### 4.1 Sin dato-base con dos personas asalariadas: la base es el volumen y el tipo el 2 por ciento

`objective_estimation_data_base_available = false`; el rendimiento neto `$10,000.00` **no** se usa
(aplicarle el 4 por ciento daría `$400.00`, que es justo lo que este caso descarta);
`quarter_sales_or_income_volume = $5,000.00` → `$5,000.00 × 2 % = $100.00`. El tipo del párrafo
tercero prevalece sobre el 4 por ciento que correspondería a dos personas asalariadas.

```catala
#[test]
declaration scope Test_W4PF01_No_Data_Base_Two_Workers:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_No_Data_Base_Two_Workers:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals false
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $5,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $5,000.00 × 2 % = $100.00
  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $100.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 4.2 Sin dato-base y sin personal asalariado: coinciden el párrafo segundo y el tercero

Sin personal asalariado el párrafo segundo ya da el 2 por ciento y el tercero también, de modo que el
resultado no depende de cuál de los dos preceptos se aplique: `$5,000.00 × 2 % = $100.00`.

```catala
#[test]
declaration scope Test_W4PF01_No_Data_Base_No_Workers:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_No_Data_Base_No_Workers:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals false
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $5,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $5,000.00 × 2 % = $100.00
  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $100.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 4.3 Frontera `$0`: volumen del trimestre nulo

`$0.00 × 2 % = $0.00`; sin cantidad a ingresar, el art. 111.1 obliga a declaración negativa y el
importe es `$0.00`.

```catala
#[test]
declaration scope Test_W4PF01_No_Data_Base_Volume_Zero:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_No_Data_Base_Volume_Zero:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals false
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $0.00 × 2 % = $0.00
  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 4.4 Frontera `$0.01`: el céntimo de volumen no llega al céntimo de cuota

`$0.01 × 2 % = $0.0002`, que redondeado al céntimo es `$0.00`: el importe a ingresar es `$0.00` y se
presenta declaración negativa (art. 111.1).

```catala
#[test]
declaration scope Test_W4PF01_No_Data_Base_Volume_One_Cent:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_No_Data_Base_Volume_One_Cent:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals false
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.01
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $0.01 × 2 % = $0.0002 → $0.00 al céntimo
  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

## 5. Reducción del 60 por ciento del art. 110.2

### 5.1 Actividad con derecho a la deducción del art. 68.4: el 4 por ciento se queda en el 1,6

`4 % × 40 % = 1,6 %` (la reducción «en un 60 por ciento» deja el 40 por ciento del tipo). La cadena
se compone en `decimal` y se aplica una sola vez sobre la base: `$10,000.00 × 1,6 % = $160.00`.

```catala
#[test]
declaration scope Test_W4PF01_Ceuta_Four_Percent_Reduced:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Ceuta_Four_Percent_Reduced:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # 4 % × 40 % = 1,6 %; $10,000.00 × 1,6 % = $160.00
  assertion result.applicable_installment_percentage = 1.6%
  assertion result.installment_payment = $160.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 5.2 El 2 por ciento del párrafo segundo también se reduce: 0,8 por ciento

`2 % × 40 % = 0,8 %`; `$10,000.00 × 0,8 % = $80.00`. La reducción alcanza a todos los porcentajes del
apartado 1, no solo al tipo general.

```catala
#[test]
declaration scope Test_W4PF01_Ceuta_Two_Percent_Reduced:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Ceuta_Two_Percent_Reduced:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # 2 % × 40 % = 0,8 %; $10,000.00 × 0,8 % = $80.00
  assertion result.applicable_installment_percentage = 0.8%
  assertion result.installment_payment = $80.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 5.3 El 2 por ciento del párrafo tercero, sin dato-base, también se reduce

Sin dato-base el 2 por ciento es un porcentaje del apartado 1; con derecho a la deducción del
art. 68.4 se queda en `0,8 %`: `$5,000.00 × 0,8 % = $40.00`.

```catala
#[test]
declaration scope Test_W4PF01_Ceuta_No_Data_Base_Reduced:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Ceuta_No_Data_Base_Reduced:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals false
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $5,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # 2 % × 40 % = 0,8 %; $5,000.00 × 0,8 % = $40.00
  assertion result.applicable_installment_percentage = 0.8%
  assertion result.installment_payment = $40.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

## 6. Porcentajes superiores del art. 110.4

### 6.1 Un porcentaje voluntario del 6 por ciento sube el tipo por encima del 4

«Podrán aplicar … porcentajes superiores a los indicados»: el 6 por ciento es superior al 4 y es el
que se aplica. `$10,000.00 × 6 % = $600.00`.

```catala
#[test]
declaration scope Test_W4PF01_Voluntary_Six_Percent_Above:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Voluntary_Six_Percent_Above:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Present content 6%
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $10,000.00 × 6 % = $600.00
  assertion result.applicable_installment_percentage = 6%
  assertion result.installment_payment = $600.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 6.2 Un porcentaje voluntario igual al legal no lo mueve

`voluntary_higher_percentage = 4 %` con el tipo legal del 4 por ciento: el máximo es 4 por ciento y
la cuota sigue siendo `$400.00`.

```catala
#[test]
declaration scope Test_W4PF01_Voluntary_Four_Percent_Equal:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Voluntary_Four_Percent_Equal:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Present content 4%
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # max(4 %, 4 %) = 4 %; $10,000.00 × 4 % = $400.00
  assertion result.applicable_installment_percentage = 4%
  assertion result.installment_payment = $400.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 6.3 Un porcentaje voluntario inferior no rebaja el tipo legal

El art. 110.4 permite porcentajes **superiores** a los indicados; un 1 por ciento voluntario no
desplaza al 4 por ciento legal, que es el que se aplica: `$10,000.00 × 4 % = $400.00`.

```catala
#[test]
declaration scope Test_W4PF01_Voluntary_One_Percent_Below:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Voluntary_One_Percent_Below:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Present content 1%
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # max(4 %, 1 %) = 4 %; $10,000.00 × 4 % = $400.00
  assertion result.applicable_installment_percentage = 4%
  assertion result.installment_payment = $400.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 6.4 Con la reducción del art. 110.2 y un voluntario por debajo del tipo reducido

Caso de control de la composición de los dos apartados: con derecho a la deducción del art. 68.4 el
4 por ciento queda en 1,6 por ciento, y un voluntario del 1 por ciento no lo supera, así que el tipo
es 1,6 por ciento y la cuota `$10,000.00 × 1,6 % = $160.00`. Se elige un voluntario que no supera el
tipo reducido para que el caso no dependa del orden en que se compongan la reducción y el máximo
(duda D-1 del cierre JSON).

```catala
#[test]
declaration scope Test_W4PF01_Ceuta_With_Lower_Voluntary:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Ceuta_With_Lower_Voluntary:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.voluntary_higher_percentage equals Present content 1%
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # 4 % × 40 % = 1,6 %; max(1,6 %, 1 %) = 1,6 % → $10,000.00 × 1,6 % = $160.00
  assertion result.applicable_installment_percentage = 1.6%
  assertion result.installment_payment = $160.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

## 7. Retenciones e ingresos a cuenta del trimestre (art. 110.3.b).1.º)

En todos los casos de esta sección la cantidad de partida es `$10,000.00 × 4 % = $400.00` (dos
personas asalariadas, sin Ceuta y Melilla, sin minoración).

### 7.1 Retenciones menores que la cantidad resultante: se deducen íntegras

`retentions_and_payments_on_account_for_quarter = $150.00 < $400.00` → se deducen 150,00 y queda
`$400.00 − $150.00 = $250.00` a ingresar. No hay exceso que arrastrar.

```catala
#[test]
declaration scope Test_W4PF01_Retentions_Below_Amount:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Retentions_Below_Amount:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $150.00
  definition result.prior_year_net_income equals $30,000.00
  # $400.00 − $150.00 = $250.00
  assertion result.installment_payment = $250.00
  assertion result.retentions_excess_carried_forward = $0.00
```

### 7.2 Retenciones iguales a la cantidad resultante: no queda nada a ingresar

`$400.00 = $400.00` → la deducción es 400,00, el importe a ingresar `$0.00` y no hay diferencia que
arrastrar. Es el límite exacto del «superior a la cantidad resultante» del precepto.

```catala
#[test]
declaration scope Test_W4PF01_Retentions_Equal_Amount:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Retentions_Equal_Amount:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $400.00
  definition result.prior_year_net_income equals $30,000.00
  # $400.00 − $400.00 = $0.00; exceso $0.00
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
```

### 7.3 Retenciones un céntimo por encima: nace la diferencia arrastrable

`$400.01 > $400.00` → se deducen 400,00 (que es todo lo que cabe), el importe a ingresar es `$0.00` y
el exceso de `$0.01` queda para los pagos siguientes del mismo período impositivo.

```catala
#[test]
declaration scope Test_W4PF01_Retentions_One_Cent_Above:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Retentions_One_Cent_Above:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $400.01
  definition result.prior_year_net_income equals $30,000.00
  # $400.01 − $400.00 = $0.01 arrastrables
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.01
```

### 7.4 Sin retenciones: la cantidad resultante se ingresa íntegra

`$400.00 − $0.00 = $400.00`.

```catala
#[test]
declaration scope Test_W4PF01_Retentions_Zero:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Retentions_Zero:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $400.00 − $0.00 = $400.00
  assertion result.installment_payment = $400.00
  assertion result.retentions_excess_carried_forward = $0.00
```

### 7.5 Frontera `$0.01` de retenciones

`$400.00 − $0.01 = $399.99`.

```catala
#[test]
declaration scope Test_W4PF01_Retentions_One_Cent:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Retentions_One_Cent:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.01
  definition result.prior_year_net_income equals $30,000.00
  # $400.00 − $0.01 = $399.99
  assertion result.installment_payment = $399.99
  assertion result.retentions_excess_carried_forward = $0.00
```

### 7.6 Retenciones muy superiores: el exceso se arrastra entero

`$1,000.00 − $400.00 = $600.00` de diferencia, que el precepto permite deducir «en cualquiera de los
siguientes pagos fraccionados … hasta el límite máximo de dicho importe». El pago del trimestre es
`$0.00`.

```catala
#[test]
declaration scope Test_W4PF01_Retentions_Far_Above:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Retentions_Far_Above:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $1,000.00
  definition result.prior_year_net_income equals $30,000.00
  # $1,000.00 − $400.00 = $600.00 arrastrables
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $600.00
```

### 7.7 Retenciones negativas: un importe negativo no puede aumentar la cuota (`negative_money`)

Una retención «practicada» es una cantidad positiva; un importe negativo es un error del llamador
(ADR 003 §4.4) que no puede convertirse en una deducción negativa que incremente el pago. La
deducción es `$0.00`, el importe a ingresar `$400.00` y no hay exceso que arrastrar.

```catala
#[test]
declaration scope Test_W4PF01_Retentions_Negative:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Retentions_Negative:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals -$50.00
  definition result.prior_year_net_income equals $30,000.00
  # max(0, −$50.00) = $0.00 de deducción; $400.00 − $0.00 = $400.00
  assertion result.installment_payment = $400.00
  assertion result.retentions_excess_carried_forward = $0.00
```

## 8. Minoración por los rendimientos del ejercicio anterior (art. 110.3.c)

Cuadro del precepto, con el importe a ingresar de partida `$10,000.00 × 4 % = $400.00` y sin
retenciones (para que la minoración no compita con la letra b)):

| Rendimientos del ejercicio anterior | Minoración | Importe a ingresar |
| --- | --- | --- |
| Igual o inferior a 9.000 | $100.00 | $300.00 |
| Entre 9.000,01 y 10.000 | $75.00 | $325.00 |
| Entre 10.000,01 y 11.000 | $50.00 | $350.00 |
| Entre 11.000,01 y 12.000 | $25.00 | $375.00 |
| Más de 12.000 | $0.00 | $400.00 |

Cada frontera se prueba en `u − 0.01`, `u` y `u + 0.01`: el límite del cuadro pertenece al tramo
inferior («Igual o inferior a 9.000» incluye los 9.000,00 exactos, y la fila siguiente empieza en
9.000,01), de modo que `$9,000.00` da 100 y `$9,000.01` da 75, y así en las tres fronteras restantes.

### 8.1 `$0.00`: la primera fila no tiene suelo

`$0.00 <= $9,000.00` → `$400.00 − $100.00 = $300.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_Zero:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_Zero:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $0.00
  # $400.00 − $100.00 = $300.00
  assertion result.installment_payment = $300.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.2 `$0.01`: sigue en la primera fila

`$400.00 − $100.00 = $300.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_One_Cent:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_One_Cent:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $0.01
  # $400.00 − $100.00 = $300.00
  assertion result.installment_payment = $300.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.3 Rendimientos negativos: la primera fila los absorbe (`negative_money`)

`-$500.00` es «igual o inferior a 9.000» → minoración `$100.00`; `$400.00 − $100.00 = $300.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_Negative:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_Negative:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals -$500.00
  # -$500.00 <= $9,000.00 → $100.00; $400.00 − $100.00 = $300.00
  assertion result.installment_payment = $300.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.4 Frontera `$9,000.00 − 0.01 = $8,999.99`

Todavía en «Igual o inferior a 9.000» → `$400.00 − $100.00 = $300.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_8999_99:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_8999_99:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $8,999.99
  # $400.00 − $100.00 = $300.00
  assertion result.installment_payment = $300.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.5 Frontera `$9,000.00`: el límite es de la primera fila

«Igual o inferior a 9.000» incluye el importe exacto → `$100.00`; `$400.00 − $100.00 = $300.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_9000:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_9000:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $9,000.00
  # $400.00 − $100.00 = $300.00
  assertion result.installment_payment = $300.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.6 Frontera `$9,000.00 + 0.01 = $9,000.01`: entra la segunda fila

«Entre 9.000,01 y 10.000» → `$75.00`; `$400.00 − $75.00 = $325.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_9000_01:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_9000_01:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $9,000.01
  # $400.00 − $75.00 = $325.00
  assertion result.installment_payment = $325.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.7 Frontera `$10,000.00 − 0.01 = $9,999.99`

Segunda fila → `$75.00`; `$400.00 − $75.00 = $325.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_9999_99:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_9999_99:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $9,999.99
  # $400.00 − $75.00 = $325.00
  assertion result.installment_payment = $325.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.8 Frontera `$10,000.00`: el límite es de la segunda fila

Segunda fila → `$75.00`; `$400.00 − $75.00 = $325.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_10000:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_10000:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $10,000.00
  # $400.00 − $75.00 = $325.00
  assertion result.installment_payment = $325.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.9 Frontera `$10,000.00 + 0.01 = $10,000.01`: entra la tercera fila

«Entre 10.000,01 y 11.000» → `$50.00`; `$400.00 − $50.00 = $350.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_10000_01:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_10000_01:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $10,000.01
  # $400.00 − $50.00 = $350.00
  assertion result.installment_payment = $350.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.10 Frontera `$11,000.00 − 0.01 = $10,999.99`

Tercera fila → `$50.00`; `$400.00 − $50.00 = $350.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_10999_99:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_10999_99:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $10,999.99
  # $400.00 − $50.00 = $350.00
  assertion result.installment_payment = $350.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.11 Frontera `$11,000.00`: el límite es de la tercera fila

Tercera fila → `$50.00`; `$400.00 − $50.00 = $350.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_11000:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_11000:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $11,000.00
  # $400.00 − $50.00 = $350.00
  assertion result.installment_payment = $350.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.12 Frontera `$11,000.00 + 0.01 = $11,000.01`: entra la cuarta fila

«Entre 11.000,01 y 12.000» → `$25.00`; `$400.00 − $25.00 = $375.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_11000_01:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_11000_01:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $11,000.01
  # $400.00 − $25.00 = $375.00
  assertion result.installment_payment = $375.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.13 Frontera `$12,000.00 − 0.01 = $11,999.99`

Cuarta fila → `$25.00`; `$400.00 − $25.00 = $375.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_11999_99:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_11999_99:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $11,999.99
  # $400.00 − $25.00 = $375.00
  assertion result.installment_payment = $375.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.14 Frontera `$12,000.00`: «igual o inferior» alcanza el último importe del cuadro

La minoración de `$25.00` sigue siendo aplicable; `$400.00 − $25.00 = $375.00`. Después del 12.000 no
hay minoración: el cuadro se agota.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_12000:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_12000:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $12,000.00
  # $400.00 − $25.00 = $375.00
  assertion result.installment_payment = $375.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 8.15 Frontera `$12,000.00 + 0.01 = $12,000.01`: fuera del cuadro, sin minoración

El supuesto de hecho del art. 110.3.c) es «rendimientos … igual o inferior a 12.000 euros», así que un
céntimo más deja la minoración en `$0.00` y el importe a ingresar en `$400.00`.

```catala
#[test]
declaration scope Test_W4PF01_Prior_Year_12000_01:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Prior_Year_12000_01:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $12,000.01
  # $12,000.01 > $12,000.00 → sin minoración; $400.00
  assertion result.installment_payment = $400.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

## 9. Límite de la minoración y arrastre a pagos posteriores

### 9.1 La minoración cabe entera en la cantidad resultante

Base `$10,000.00` con cero personas asalariadas: `$10,000.00 × 2 % = $200.00`. Rendimientos del
ejercicio anterior `$5,000.00` → minoración `$100.00 <= $200.00`, se deduce entera:
`$200.00 − $100.00 = $100.00` a ingresar, sin arrastre.

```catala
#[test]
declaration scope Test_W4PF01_Minoracion_Fits:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Minoracion_Fits:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $5,000.00
  # $10,000.00 × 2 % = $200.00; minoración $100.00; $200.00 − $100.00 = $100.00
  assertion result.installment_payment = $100.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 9.2 La minoración excede la cantidad resultante: se deduce lo que cabe y el resto se arrastra

Base `$1,000.00` al 2 por ciento: `$1,000.00 × 2 % = $20.00`. Rendimientos del ejercicio anterior
`$8,000.00` → minoración `$100.00 > $20.00`: se deducen `$20.00`, el pago es `$0.00` y la diferencia
`$100.00 − $20.00 = $80.00` «podrá deducirse en cualquiera de los siguientes pagos fraccionados».

```catala
#[test]
declaration scope Test_W4PF01_Minoracion_Exceeds_Amount:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Minoracion_Exceeds_Amount:
  definition result.objective_estimation_net_income equals $1,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $8,000.00
  # $1,000.00 × 2 % = $20.00; minoración $100.00; deducción $20.00; arrastre $80.00
  assertion result.installment_payment = $0.00
  assertion result.prior_year_minoracion_carried_forward = $80.00
```

### 9.3 La minoración se mide contra lo que queda después de las retenciones (letras a) y b) del apartado 3)

La letra c) limita la minoración a «la cantidad resultante por aplicación de lo dispuesto en los
apartados anteriores y en las letras a) y b) de este apartado», es decir **después** de las
retenciones. Base `$400.00` (10.000,00 al 4 por ciento) con retenciones de `$350.00`: quedan
`$50.00`; la minoración de `$100.00` no cabe entera, se deducen `$50.00` y se arrastran `$50.00`. El
pago del trimestre es `$0.00`.

```catala
#[test]
declaration scope Test_W4PF01_Minoracion_After_Retentions:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Minoracion_After_Retentions:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $350.00
  definition result.prior_year_net_income equals $8,000.00
  # $400.00 − $350.00 = $50.00 disponibles; minoración $100.00 → deducción $50.00, arrastre $50.00
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $50.00
```

### 9.4 La minoración es exactamente igual a lo que queda tras las retenciones

Base `$400.00`, retenciones `$300.00` → quedan `$100.00`; la minoración de `$100.00` cabe justa: pago
`$0.00` y ningún arrastre. Es el límite exacto del «sea superior» del segundo párrafo de la letra c).

```catala
#[test]
declaration scope Test_W4PF01_Minoracion_Equals_Ceiling:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Minoracion_Equals_Ceiling:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $300.00
  definition result.prior_year_net_income equals $8,000.00
  # $400.00 − $300.00 = $100.00 = minoración; deducción $100.00; arrastre $0.00
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

## 10. Suelo `$0` del art. 111.1 e importes negativos (`negative_money`)

### 10.1 Rendimiento neto negativo: no hay cantidad a ingresar

Base `-$1,000.00` con dos personas asalariadas: `-$1,000.00 × 4 % = -$40.00`. El art. 111.1, párrafo
segundo, resuelve el supuesto con una declaración negativa, de modo que el importe a ingresar es
`$0.00`, nunca negativo.

```catala
#[test]
declaration scope Test_W4PF01_Negative_Net_Income:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Negative_Net_Income:
  definition result.objective_estimation_net_income equals -$1,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # -$1,000.00 × 4 % = -$40.00; suelo del art. 111.1 → $0.00
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
```

### 10.2 Volumen de ventas negativo sin dato-base

`-$500.00 × 2 % = -$10.00` → pago `$0.00`.

```catala
#[test]
declaration scope Test_W4PF01_Negative_Volume:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Negative_Volume:
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals false
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals -$500.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # -$500.00 × 2 % = -$10.00; suelo del art. 111.1 → $0.00
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
```

### 10.3 Frontera `$0` de la base con dato-base

`$0.00 × 4 % = $0.00`; declaración negativa del art. 111.1.

```catala
#[test]
declaration scope Test_W4PF01_Base_Zero:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Base_Zero:
  definition result.objective_estimation_net_income equals $0.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $0.00 × 4 % = $0.00
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

### 10.4 Frontera `$0.01` de la base: el céntimo no llega a cuota

`$0.01 × 4 % = $0.0004` → redondeado al céntimo, `$0.00`.

```catala
#[test]
declaration scope Test_W4PF01_Base_One_Cent:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Base_One_Cent:
  definition result.objective_estimation_net_income equals $0.01
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $0.01 × 4 % = $0.0004 → $0.00 al céntimo
  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

## 11. Redondeo único de la cadena del porcentaje

### 11.1 Un producto que necesita redondeo por encima del céntimo

Con una única persona asalariada el tipo es el 3 por ciento, y `$1,000.50 × 3 % = $30.015` exige una
sola conversión al céntimo (ADR 003 §3.d): `$30.02`. La cifra es un empate exacto entre `$30.01` y
`$30.02`, y las dos convenciones habituales (mitad al alza y mitad al par) dan `$30.02`, de modo que
el caso no depende de la convención de redondeo del backend.

```catala
#[test]
declaration scope Test_W4PF01_Rounding_Half_Up:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Rounding_Half_Up:
  definition result.objective_estimation_net_income equals $1,000.50
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 1
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $30,000.00
  # $1,000.50 × 3 % = $30.015 → $30.02 con un solo redondeo al céntimo
  assertion result.installment_payment = $30.02
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```
