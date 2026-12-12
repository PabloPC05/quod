> Using Pf_objective_estimation_installment

# Tests (Coder) — W4-PF-01. Pago fraccionado trimestral en estimación objetiva (RIRPF 110.1.b), 110.3.b) y 110.3.c))

Los umbrales del ticket son tres porcentajes —4, 3 y 2 por ciento— y cinco importes: `$9,000.00`,
`$10,000.00`, `$11,000.00`, `$12,000.00` y `$0`. Los porcentajes no son magnitudes con céntimos: el
art. 110.1.b) asigna una fracción fija a cada supuesto de personal asalariado y el párrafo tercero
fija el 2 por ciento cuando no hay dato-base, así que su frontera se prueba donde se mueve, en el
corte del número de personas asalariadas (0, 1 y 2) y en el producto del tipo por la base. Los
cuatro importes del cuadro del art. 110.3.c) se prueban en `u - 0.01`, `u` y `u + 0.01`, y `$0` en
`$0.00` y `$0.01`.

| Umbral | Origen en el texto | Casos |
| :--- | :--- | :--- |
| 4 % | art. 110.1.b), párrafo segundo | `salaried_workers_count` = 2 |
| 3 % | art. 110.1.b), párrafo segundo, «sólo una persona asalariada» | `salaried_workers_count` = 1 |
| 2 % | art. 110.1.b), párrafo segundo, «no disponga de personal asalariado», y párrafo tercero | `salaried_workers_count` = 0 y ausencia de dato-base |
| `$9,000.00` | primera fila del cuadro, «Igual o inferior a 9.000» | `$8,999.99`, `$9,000.00`, `$9,000.01` |
| `$10,000.00` | segunda fila, «Entre 9.000,01 y 10.000» | `$9,999.99`, `$10,000.00`, `$10,000.01` |
| `$11,000.00` | tercera fila, «Entre 10.000,01 y 11.000» | `$10,999.99`, `$11,000.00`, `$11,000.01` |
| `$12,000.00` | cuarta fila y encabezado de la letra c) | `$11,999.99`, `$12,000.00`, `$12,000.01` |
| `$0` | art. 111.1, declaración negativa | base `$0.00` y base `$0.01` |

La clase de entrada obligatoria del ticket, `negative_money`, se cubre con un rendimiento neto de
`-$1,000.00`: el método de estimación objetiva puede arrojar un rendimiento negativo —dato fuera del
dominio de los arts. 32 a 39 RIRPF— y el módulo acota el resultado a `$0` por el art. 111.1.

Los importes esperados están calculados a mano desde el art. 110 RIRPF y el redondeo de `money` de
`src/core/fiscal_types.catala_en.md` §4 (mitad hacia arriba en valor absoluto), sin ejecutar el
módulo. Los casos de porcentaje parten siempre de un rendimiento neto de `$10,000.00` y de unos
rendimientos del ejercicio anterior de `$20,000.00`, que no dan derecho a minoración.

## 1. Art. 110.1.b), párrafo segundo — porcentaje según el personal asalariado

```catala
#[test]
declaration scope Test_W4PF01_Coder_Cuatro_Por_Ciento_Dos_Asalariados:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Cuatro_Por_Ciento_Dos_Asalariados:
  # Art. 110.1.b), párrafo segundo: «el 4 por ciento de los rendimientos netos resultantes de la
  # aplicación de dicho método». Dos personas asalariadas no son ni «sólo una» ni «ninguna».
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 4%
  assertion result.installment_payment = $400.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Tres_Por_Ciento_Un_Asalariado:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Tres_Por_Ciento_Un_Asalariado:
  # Art. 110.1.b), párrafo segundo: «en el supuesto de actividades que tengan sólo una persona
  # asalariada el porcentaje anterior será el 3 por ciento». Frontera inferior del tramo: 3 por
  # ciento de $10,000.00 son $300.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 1
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 3%
  assertion result.installment_payment = $300.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Dos_Por_Ciento_Sin_Asalariados:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Dos_Por_Ciento_Sin_Asalariados:
  # Art. 110.1.b), párrafo segundo: «en el supuesto de que no disponga de personal asalariado dicho
  # porcentaje será el 2 por ciento». Frontera inferior del tramo: 2 por ciento de $10,000.00 son
  # $200.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $200.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Asalariados_Fuera_De_Contrato:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Asalariados_Fuera_De_Contrato:
  # Un número negativo de personas asalariadas está fuera del contrato del llamador (decisión 2 del
  # módulo): se resuelve con el supuesto de ausencia de personal, el 2 por ciento.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals -1
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $200.00
```

## 2. Art. 110.1.b), párrafo tercero — sin dato-base

```catala
#[test]
declaration scope Test_W4PF01_Coder_Sin_Dato_Base_Volumen_Del_Trimestre:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Sin_Dato_Base_Volumen_Del_Trimestre:
  # Art. 110.1.b), párrafo tercero: «En el supuesto de que no pudiera determinarse ningún dato-base,
  # el pago fraccionado consistirá en el 2 por ciento del volumen de ventas o ingresos del
  # trimestre». El rendimiento neto de $10,000.00 no se usa: la base es el volumen del trimestre, y
  # el 2 por ciento se aplica aunque haya dos personas asalariadas.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals false
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $7,500.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $150.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Sin_Dato_Base_Sin_Personal:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Sin_Dato_Base_Sin_Personal:
  # El 2 por ciento del párrafo tercero coincide con el del párrafo segundo cuando no hay personal
  # asalariado: el resultado no depende de por cuál de las dos reglas se llegue al tipo.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals false
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $7,500.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 2%
  assertion result.installment_payment = $150.00
```

## 3. Art. 110.2 — reducción del 60 por ciento en Ceuta y Melilla

```catala
#[test]
declaration scope Test_W4PF01_Coder_Ceuta_Y_Melilla_Cuatro_Por_Ciento:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Ceuta_Y_Melilla_Cuatro_Por_Ciento:
  # Art. 110.2: «Los porcentajes señalados en el apartado anterior se reducirán en un 60 por ciento
  # para las actividades económicas que tengan derecho a la deducción en la cuota prevista en el
  # artículo 68.4 de la Ley del Impuesto». 4 por ciento × 40 por ciento = 1,6 por ciento, compuesto
  # en `decimal` y aplicado una sola vez: $10,000.00 × 0.016 = $160.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 1.6%
  assertion result.installment_payment = $160.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Ceuta_Y_Melilla_Dos_Por_Ciento:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Ceuta_Y_Melilla_Dos_Por_Ciento:
  # La reducción alcanza a «los porcentajes señalados en el apartado anterior», es decir, también al
  # 2 por ciento: 2 por ciento × 40 por ciento = 0,8 por ciento, $80.00 sobre $10,000.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 0.8%
  assertion result.installment_payment = $80.00
```

## 4. Art. 110.4 — porcentajes superiores

```catala
#[test]
declaration scope Test_W4PF01_Coder_Porcentaje_Superior_Voluntario:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Porcentaje_Superior_Voluntario:
  # Art. 110.4: «Los contribuyentes podrán aplicar en cada uno de los pagos fraccionados porcentajes
  # superiores a los indicados». El 10 por ciento voluntario sustituye al 4 por ciento legal:
  # $10,000.00 × 0.10 = $1,000.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Present content 0.10
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 10%
  assertion result.installment_payment = $1,000.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Porcentaje_Voluntario_Inferior_No_Rebaja:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Porcentaje_Voluntario_Inferior_No_Rebaja:
  # El art. 110.4 solo permite porcentajes «superiores»: un 1 por ciento voluntario no rebaja el 4
  # por ciento legal, que es el que se aplica ($400.00).
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Present content 0.01
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 4%
  assertion result.installment_payment = $400.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Porcentaje_Voluntario_Acotado_Al_Cien:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Porcentaje_Voluntario_Acotado_Al_Cien:
  # ADR 003 §3.e.2: el porcentaje se acota en `[0, 1]`. Un 150 por ciento voluntario se recorta al
  # 100 por ciento, de modo que el pago no puede exceder de la propia base.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Present content 1.5
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.applicable_installment_percentage = 100%
  assertion result.installment_payment = $10,000.00
```

## 5. Art. 110.3.c) — cuadro de la minoración, un test por frontera

Los cuatro importes del cuadro se prueban en `u - 0.01`, `u` y `u + 0.01`. Cada caso parte de un
rendimiento neto de `$10,000.00` con dos personas asalariadas —pago fraccionado de `$400.00` antes de
la minoración— para que el cuadro sea el único responsable de la diferencia.

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Nueve_Menos_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Nueve_Menos_Un_Centimo:
  # Primera fila del cuadro: «Igual o inferior a 9.000» → 100 euros. $8,999.99 es inferior a
  # $9,000.00, así que la minoración es $100.00 y el pago $400.00 - $100.00 = $300.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $8,999.99

  assertion result.installment_payment = $300.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Nueve_Mil_Exacto:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Nueve_Mil_Exacto:
  # «Igual o inferior a 9.000» incluye el propio $9,000.00: la minoración sigue siendo $100.00 y el
  # pago $300.00. La segunda fila empieza en 9.000,01.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $9,000.00

  assertion result.installment_payment = $300.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Nueve_Mas_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Nueve_Mas_Un_Centimo:
  # Segunda fila: «Entre 9.000,01 y 10.000» → 75 euros. El céntimo que cruza el límite baja la
  # minoración de $100.00 a $75.00 y el pago sube a $325.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $9,000.01

  assertion result.installment_payment = $325.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Diez_Menos_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Diez_Menos_Un_Centimo:
  # La segunda fila cierra en $10,000.00: $9,999.99 sigue dando $75.00 y un pago de $325.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $9,999.99

  assertion result.installment_payment = $325.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Diez_Mil_Exacto:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Diez_Mil_Exacto:
  # «Entre 9.000,01 y 10.000» incluye el $10,000.00: la minoración es $75.00 y el pago $325.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $10,000.00

  assertion result.installment_payment = $325.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Diez_Mas_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Diez_Mas_Un_Centimo:
  # Tercera fila: «Entre 10.000,01 y 11.000» → 50 euros. Pago de $350.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $10,000.01

  assertion result.installment_payment = $350.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Once_Menos_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Once_Menos_Un_Centimo:
  # La tercera fila cierra en $11,000.00: $10,999.99 da $50.00 y un pago de $350.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $10,999.99

  assertion result.installment_payment = $350.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Once_Mil_Exacto:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Once_Mil_Exacto:
  # «Entre 10.000,01 y 11.000» incluye el $11,000.00: minoración de $50.00 y pago de $350.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $11,000.00

  assertion result.installment_payment = $350.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Once_Mas_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Once_Mas_Un_Centimo:
  # Cuarta fila: «Entre 11.000,01 y 12.000» → 25 euros. Pago de $375.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $11,000.01

  assertion result.installment_payment = $375.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Doce_Menos_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Doce_Menos_Un_Centimo:
  # La cuarta fila cierra en $12,000.00: $11,999.99 da $25.00 y un pago de $375.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $11,999.99

  assertion result.installment_payment = $375.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Doce_Mil_Exacto:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Doce_Mil_Exacto:
  # «sea igual o inferior a 12.000 euros» y «Entre 11.000,01 y 12.000» → 25 euros en el propio
  # $12,000.00. Pago de $375.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $12,000.00

  assertion result.installment_payment = $375.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Doce_Mas_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Doce_Mas_Un_Centimo:
  # Por encima de $12,000.00 la letra c) no se aplica y no hay minoración: el pago es el íntegro de
  # $400.00 y no hay nada que arrastrar.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $12,000.01

  assertion result.installment_payment = $400.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

## 6. Art. 110.3.b).1.º — retenciones e ingresos a cuenta del trimestre

```catala
#[test]
declaration scope Test_W4PF01_Coder_Retenciones_Menores_Que_La_Cantidad_Resultante:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Retenciones_Menores_Que_La_Cantidad_Resultante:
  # Art. 110.3.b).1.º: las retenciones del trimestre se deducen de la cantidad resultante.
  # $400.00 - $150.00 = $250.00, sin exceso que arrastrar.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $150.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.installment_payment = $250.00
  assertion result.retentions_excess_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Retenciones_Mayores_Que_La_Cantidad_Resultante:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Retenciones_Mayores_Que_La_Cantidad_Resultante:
  # «cuando el importe de las retenciones e ingresos a cuenta soportados en el trimestre sea superior
  # a la cantidad resultante [...] podrá deducirse dicha diferencia en cualquiera de los siguientes
  # pagos fraccionados»: se deduce el máximo de $400.00, el pago es $0.00 y el exceso de $100.00 se
  # publica para que el llamador lo aplique en el pago siguiente.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $500.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $100.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Retenciones_Iguales_Que_La_Cantidad_Resultante:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Retenciones_Iguales_Que_La_Cantidad_Resultante:
  # El supuesto del exceso exige que las retenciones sean «superiores»: con $400.00 exactos no hay
  # diferencia que arrastrar y el pago queda en $0.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $400.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
```

## 7. Art. 110.3.c), párrafo segundo — techo de la minoración y arrastre

```catala
#[test]
declaration scope Test_W4PF01_Coder_Minoracion_Limitada_Por_La_Cantidad_Resultante:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Minoracion_Limitada_Por_La_Cantidad_Resultante:
  # «Cuando el importe de la minoración prevista en esta letra sea superior a la cantidad resultante
  # [...] la diferencia podrá deducirse en cualquiera de los siguientes pagos fraccionados»: 2 por
  # ciento de $50.00 son $1.00, la minoración de $75.00 no cabe, se deducen $1.00, el pago es $0.00
  # y los $74.00 restantes se publican como exceso.
  definition result.objective_estimation_net_income equals $50.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 0
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $9,500.00

  assertion result.installment_payment = $0.00
  assertion result.prior_year_minoracion_carried_forward = $74.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Techo_De_La_Minoracion_Tras_Retenciones:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Techo_De_La_Minoracion_Tras_Retenciones:
  # El techo de la letra c) es «la cantidad resultante por aplicación de lo dispuesto en los
  # apartados anteriores y en las letras a) y b) de este apartado»: $400.00 - $390.00 = $10.00. La
  # minoración de $25.00 se deduce hasta $10.00, el pago es $0.00 y se arrastran $15.00.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $390.00
  definition result.prior_year_net_income equals $12,000.00

  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $15.00
```

## 8. Art. 111.1 — suelo `$0` y frontera del importe

```catala
#[test]
declaration scope Test_W4PF01_Coder_Base_Cero:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Base_Cero:
  # Frontera inferior del importe: con un rendimiento neto de $0.00 el pago fraccionado es $0.00 y
  # el art. 111.1 obliga a presentar declaración negativa. La minoración de $100.00 no cabe en una
  # cantidad resultante nula y se arrastra entera.
  definition result.objective_estimation_net_income equals $0.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $0.00

  assertion result.installment_payment = $0.00
  assertion result.prior_year_minoracion_carried_forward = $100.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Base_Un_Centimo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Base_Un_Centimo:
  # Frontera superior del umbral $0: el 4 por ciento de $0.01 son 0,0004 euros, que redondeados al
  # céntimo son $0.00. El pago fraccionado sigue siendo nulo y no hay nada que arrastrar.
  definition result.objective_estimation_net_income equals $0.01
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
```

## 9. Clase de entrada `negative_money` — rendimiento neto negativo

```catala
#[test]
declaration scope Test_W4PF01_Coder_Rendimiento_Neto_Negativo:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Rendimiento_Neto_Negativo:
  # Un rendimiento neto de -$1,000.00 es un dato fuera del dominio de los arts. 32 a 39 RIRPF. El
  # producto daría -$40.00, pero el art. 111.1 y el suelo `$0` de cada deducción (ADR 003 §4.1)
  # dejan el pago en $0.00: no hay cantidad a devolver, sino declaración negativa.
  definition result.objective_estimation_net_income equals -$1,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals $0.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.installment_payment = $0.00
  assertion result.retentions_excess_carried_forward = $0.00
  assertion result.prior_year_minoracion_carried_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4PF01_Coder_Retenciones_Negativas_Fuera_De_Contrato:
  output result scope Pf_objective_estimation_installment.PfObjectiveEstimationInstallment

scope Test_W4PF01_Coder_Retenciones_Negativas_Fuera_De_Contrato:
  # Unas retenciones de -$50.00 están fuera del contrato del llamador. Se acotan a $0.00, de modo que
  # no aumentan el pago fraccionado y el exceso que se publica es nulo.
  definition result.objective_estimation_net_income equals $10,000.00
  definition result.objective_estimation_data_base_available equals true
  definition result.salaried_workers_count equals 2
  definition result.quarter_sales_or_income_volume equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.retentions_and_payments_on_account_for_quarter equals -$50.00
  definition result.prior_year_net_income equals $20,000.00

  assertion result.installment_payment = $400.00
  assertion result.retentions_excess_carried_forward = $0.00
```
