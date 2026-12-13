> Using Pf_farming_forestry_and_objective_withholding

# Tests (Coder) — W4-PF-04 Retenciones sobre actividades agrícolas, ganaderas, forestales y empresariales en estimación objetiva

Cubre las cuatro clases de actividad de los arts. 95.4, 95.5 y 95.6 del RIRPF, la base con la
excepción de subvenciones corrientes y de capital e indemnizaciones (arts. 95.4, párrafo segundo, y
95.5), su no aplicación en el art. 95.6, la no retención del art. 95.6.3.º y el importe de la
retención con su único redondeo.

Umbrales en dinero: el backlog declara `$0`, que es el suelo de la magnitud y no una acotación del
precepto. Se prueba en `$0` (`Test_Umbral_0_Base_Cero`) y en `$0.01`
(`Test_Umbral_0_Base_Un_Centimo`).

Umbrales en porcentaje: los tipos del 1 y el 2 por ciento no son umbrales que el módulo compare —
los fija `Withholdings.FixedWithholdings` y aquí se consumen—, pero se prueban en sus tres puntos
(`1.99 %`, `2 %` y `2.01 %`; `0.99 %`, `1 %` y `1.01 %`) para dejar fijado que el tipo entra tal
cual y que el producto redondea una sola vez.

Clases de entrada: `negative_money`, con los ingresos íntegros negativos de
`Test_Base_Negativa` y con la base negativa que resulta de unas subvenciones mayores que los
ingresos en `Test_Subvenciones_Mayores_Que_Los_Ingresos`. El ticket no declara las demás clases
cerradas.

## 1. Art. 95.4 — actividades agrícolas y ganaderas

```catala
#[test]
declaration scope Test_Art95_4_Agricola_Dos_Por_Ciento:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Art95_4_Agricola_Dos_Por_Ciento:
  # Art. 95.4.2.º: «Restantes casos: 2 por ciento» sobre los ingresos íntegros satisfechos sin
  # subvenciones ni indemnizaciones que excluir.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $1,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $1,000.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $20.00
```

```catala
#[test]
declaration scope Test_Art95_4_Agricola_Excluye_Subvenciones_E_Indemnizaciones:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Art95_4_Agricola_Excluye_Subvenciones_E_Indemnizaciones:
  # Art. 95.4, párrafo segundo: el porcentaje se aplica «sobre los ingresos íntegros satisfechos,
  # con excepción de las subvenciones corrientes y de capital y de las indemnizaciones».
  # Base: 10.000,00 - 1.000,00 - 500,00 = 8.500,00; importe: 8.500,00 x 2 % = 170,00.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $1,000.00
  definition result.compensation_payments equals $500.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $8,500.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $170.00
```

```catala
#[test]
declaration scope Test_Art95_4_Engorde_Porcino_Y_Avicultura_Uno_Por_Ciento:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Art95_4_Engorde_Porcino_Y_Avicultura_Uno_Por_Ciento:
  # Art. 95.4.1.º: «Actividades ganaderas de engorde de porcino y avicultura: 1 por ciento».
  # Base: 5.000,00 - 400,00 - 100,00 = 4.500,00; importe: 4.500,00 x 1 % = 45,00.
  definition result.activity_class equals PorkOrPoultryFatteningActivity
  definition result.withholding_rate equals 1%
  definition result.gross_income_paid equals $5,000.00
  definition result.current_and_capital_subsidies equals $400.00
  definition result.compensation_payments equals $100.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $4,500.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $45.00
```

## 2. Art. 95.5 — actividades forestales

```catala
#[test]
declaration scope Test_Art95_5_Forestal_Dos_Por_Ciento:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Art95_5_Forestal_Dos_Por_Ciento:
  # Art. 95.5: tipo del 2 por ciento «sobre los ingresos íntegros satisfechos, con excepción de las
  # subvenciones corrientes y de capital y de las indemnizaciones».
  # Base: 3.000,00 - 500,00 = 2.500,00; importe: 2.500,00 x 2 % = 50,00.
  definition result.activity_class equals ForestryActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $3,000.00
  definition result.current_and_capital_subsidies equals $500.00
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $2,500.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $50.00
```

## 3. Art. 95.6 — actividades en estimación objetiva

```catala
#[test]
declaration scope Test_Art95_6_Objetiva_No_Excluye_Subvenciones:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Art95_6_Objetiva_No_Excluye_Subvenciones:
  # Art. 95.6.1.º: el tipo del 1 por ciento se aplica «sobre los ingresos íntegros satisfechos»,
  # sin la excepción de subvenciones e indemnizaciones que llevan los arts. 95.4 y 95.5.
  # Base: 4.000,00 (la subvención de 1.000,00 NO se excluye); importe: 4.000,00 x 1 % = 40,00.
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 1%
  definition result.gross_income_paid equals $4,000.00
  definition result.current_and_capital_subsidies equals $1,000.00
  definition result.compensation_payments equals $250.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $4,000.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $40.00
```

```catala
#[test]
declaration scope Test_Art95_6_3_No_Retencion_Por_Estimacion_Directa:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Art95_6_3_No_Retencion_Por_Estimacion_Directa:
  # Art. 95.6.3.º: «No procederá la práctica de la retención prevista en este apartado cuando [...]
  # el contribuyente [...] comunique al pagador que determina el rendimiento neto de la misma con
  # arreglo al método de estimación directa». La base sigue siendo la del art. 95.6.1.º y el
  # importe es cero.
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 1%
  definition result.gross_income_paid equals $4,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals true
  assertion result.withholding_base = $4,000.00
  assertion result.retention_required = false
  assertion result.withholding_amount = $0
```

```catala
#[test]
declaration scope Test_Art95_6_3_Comunicacion_No_Alcanza_Al_95_4:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Art95_6_3_Comunicacion_No_Alcanza_Al_95_4:
  # El art. 95.6.3.º suspende «la retención prevista en **este apartado**»: la comunicación no deja
  # sin retención una actividad agrícola del art. 95.4. Importe: 2.000,00 x 2 % = 40,00.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $2,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals true
  assertion result.withholding_base = $2,000.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $40.00
```

```catala
#[test]
declaration scope Test_Art95_6_3_Comunicacion_No_Alcanza_Al_95_5:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Art95_6_3_Comunicacion_No_Alcanza_Al_95_5:
  # Misma lectura que el caso anterior para la actividad forestal del art. 95.5.
  # Importe: 1.500,00 x 2 % = 30,00.
  definition result.activity_class equals ForestryActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $1,500.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals true
  assertion result.withholding_base = $1,500.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $30.00
```

## 4. Umbral `$0` de la base

```catala
#[test]
declaration scope Test_Umbral_0_Base_Cero:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Umbral_0_Base_Cero:
  # u = $0: sin ingresos íntegros la base es cero y el importe también.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $0
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $0
  assertion result.retention_required = true
  assertion result.withholding_amount = $0
```

```catala
#[test]
declaration scope Test_Umbral_0_Base_Un_Centimo:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Umbral_0_Base_Un_Centimo:
  # u + 0.01: base 0,01; importe 0,01 x 2 % = 0,0002, que redondea a 0,00 en el único redondeo.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $0.01
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $0.01
  assertion result.retention_required = true
  assertion result.withholding_amount = $0.00
```

## 5. Signo: ni la base ni el importe se acotan a cero

```catala
#[test]
declaration scope Test_Base_Negativa:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Base_Negativa:
  # Clase `negative_money`: unos ingresos íntegros negativos conservan su signo en la base y en el
  # importe (`ADR 023` §2). No es una deducción en cuota y no lleva suelo de $0.
  # Importe: -1.000,00 x 2 % = -20,00.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals -$1,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = -$1,000.00
  assertion result.retention_required = true
  assertion result.withholding_amount = -$20.00
```

```catala
#[test]
declaration scope Test_Subvenciones_Mayores_Que_Los_Ingresos:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Subvenciones_Mayores_Que_Los_Ingresos:
  # Clase `negative_money`: la minoración del art. 95.4, párrafo segundo, puede dejar la base en
  # negativo y el módulo no la recorta a cero (`ADR 023` §2).
  # Base: 500,00 - 700,00 = -200,00; importe: -200,00 x 2 % = -4,00.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $500.00
  definition result.current_and_capital_subsidies equals $700.00
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = -$200.00
  assertion result.retention_required = true
  assertion result.withholding_amount = -$4.00
```

## 6. Fronteras del porcentaje del 2 por ciento

```catala
#[test]
declaration scope Test_Tipo_2_U_Menos_Un_Centimo:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Tipo_2_U_Menos_Un_Centimo:
  # u - 0.01 del tipo del 2 por ciento: 10.000,00 x 1,99 % = 199,00.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 1.99%
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_amount = $199.00
```

```catala
#[test]
declaration scope Test_Tipo_2_U_Exacto:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Tipo_2_U_Exacto:
  # u del tipo del 2 por ciento: 10.000,00 x 2 % = 200,00.
  definition result.activity_class equals ForestryActivity
  definition result.withholding_rate equals 2%
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_amount = $200.00
```

```catala
#[test]
declaration scope Test_Tipo_2_U_Mas_Un_Centimo:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Tipo_2_U_Mas_Un_Centimo:
  # u + 0.01 del tipo del 2 por ciento: 10.000,00 x 2,01 % = 201,00.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 2.01%
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_amount = $201.00
```

## 7. Fronteras del porcentaje del 1 por ciento

```catala
#[test]
declaration scope Test_Tipo_1_U_Menos_Un_Centimo:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Tipo_1_U_Menos_Un_Centimo:
  # u - 0.01 del tipo del 1 por ciento: 10.000,00 x 0,99 % = 99,00.
  definition result.activity_class equals PorkOrPoultryFatteningActivity
  definition result.withholding_rate equals 0.99%
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_amount = $99.00
```

```catala
#[test]
declaration scope Test_Tipo_1_U_Exacto:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Tipo_1_U_Exacto:
  # u del tipo del 1 por ciento: 10.000,00 x 1 % = 100,00.
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 1%
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_amount = $100.00
```

```catala
#[test]
declaration scope Test_Tipo_1_U_Mas_Un_Centimo:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Tipo_1_U_Mas_Un_Centimo:
  # u + 0.01 del tipo del 1 por ciento: 10.000,00 x 1,01 % = 101,00.
  definition result.activity_class equals PorkOrPoultryFatteningActivity
  definition result.withholding_rate equals 1.01%
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0
  definition result.compensation_payments equals $0
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_amount = $101.00
```
