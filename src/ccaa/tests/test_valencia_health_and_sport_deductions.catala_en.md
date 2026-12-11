> Using Valencia_health_and_sport_deductions
> Using Fiscal_types

# Tests de frontera — W2-CV-22. Gastos sanitarios y deporte y actividades saludables (art. 4.Uno.ac y 4.Uno.ad de la Ley 13/1997)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo. La
letra ac) suma cinco conceptos independientes en `decimal` y convierte a `money` una sola vez; la
letra ad) aplica `min(porcentaje × base prorrateada; 150 × coeficiente)`, también en `decimal`, con
un único redondeo (ADR 003 §3.d.1 y ADR 005 §12).

## Umbrales en dinero

Los topes de 100 y 150 euros de la letra ac) se prueban en sus tres puntos: `$99.99`, `$100.00` y
`$100.01` para el máximo de los conceptos 1, 2 y 5, y `$149.99`, `$150.00` y `$150.01` para el de los
conceptos 1, 2 en familia numerosa o monoparental, 3 y 4. El importe de 150 euros de la letra ad) se
prueba en `$149.99`, `$150.00` y `$150.01`.

Los cuatro umbrales de base del requisito a) —`$53,999.99`, `$54,000.00` y `$54,000.01`; `$59,999.99`,
`$60,000.00` y `$60,000.01`; `$71,999.99`, `$72,000.00` y `$72,000.01`; y `$77,999.99`, `$78,000.00` y
`$78,000.01`— los resuelve `Valencia_deduction_limits` (W2-CV-03): este módulo recibe ya el booleano
`high_income_limit_met` y el coeficiente del tramo /6.000. Los tests reproducen el efecto del
coeficiente sobre el tope (por ejemplo, coeficiente 0,5 con 400 euros de gasto bucodental: el 30 % son
120 euros y el tope baja a 75, no a 60).

El `$0` se prueba en `$0` y en `$0.01`: un gasto de un céntimo al 30 % da 0,003 y la deducción se
queda en `$0.00`, y ninguna de las dos salidas es negativa.

## Clases de entrada

`negative_money`, con un gasto negativo (`-$1,000.00`) que deja el resultado en `$0.00` (ADR 003
§4.1). `zero_divisor`, con `taxpayers_sharing_deduction` a `0` —el divisor del prorrateo entre
declarantes—, que se acota a 1 antes de dividir (ADR 003 §4.4).

## 1. Letra ac) — máximo de 100 euros de los conceptos 1, 2 y 5

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Cronica_Tope_Exacto:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Cronica_Tope_Exacto:
  # Art. 4.Uno.ac).1: «hasta 100 euros». Un gasto de 500 euros se acota al máximo de 100.
  definition result.chronic_or_rare_disease_expense equals $500.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Cronica_Tope_Menos_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Cronica_Tope_Menos_Un_Centimo:
  # Art. 4.Uno.ac).1: por debajo del máximo la deducción es el gasto: 99,99 euros.
  definition result.chronic_or_rare_disease_expense equals $99.99
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Cronica_Tope_Mas_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Cronica_Tope_Mas_Un_Centimo:
  # Art. 4.Uno.ac).1: un céntimo por encima del máximo sigue topado en 100 euros.
  definition result.chronic_or_rare_disease_expense equals $100.01
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $100.00
```

## 2. Letra ac) — máximo de 150 euros en familia numerosa o monoparental

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Familia_Tope_Menos_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Familia_Tope_Menos_Un_Centimo:
  # Art. 4.Uno.ac).1: en familia numerosa o monoparental el máximo es 150 euros; 149,99 queda entero.
  definition result.chronic_or_rare_disease_expense equals $149.99
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Familia_Tope_Exacto:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Familia_Tope_Exacto:
  # Art. 4.Uno.ac).1: el máximo de 150 euros en familia numerosa o monoparental, en su punto exacto.
  definition result.chronic_or_rare_disease_expense equals $150.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Familia_Tope_Mas_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Familia_Tope_Mas_Un_Centimo:
  # Art. 4.Uno.ac).1: 150,01 euros siguen topados en 150.
  definition result.chronic_or_rare_disease_expense equals $150.01
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

## 3. Letra ac) — el 30 % con tope de 150 y de 100 euros

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Bucodental_Treinta_Por_Ciento_Tope:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Bucodental_Treinta_Por_Ciento_Tope:
  # Art. 4.Uno.ac).3: 30 % de 500 euros son 150, justo el máximo.
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $500.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Bucodental_Centimo_Inferior:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Bucodental_Centimo_Inferior:
  # Art. 4.Uno.ac).3: 30 % de 499,97 euros son 149,991, que redondean a 149,99 con el único redondeo.
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $499.97
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Bucodental_Tope_Mas_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Bucodental_Tope_Mas_Un_Centimo:
  # Art. 4.Uno.ac).3: 30 % de 500,03 euros son 150,009 y el máximo de 150 los recorta.
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $500.03
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Lentes_Tope_Cien:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Lentes_Tope_Cien:
  # Art. 4.Uno.ac).5: 30 % de 1.000 euros son 300 y el máximo de 100 los recorta.
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $1,000.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $100.00
```

## 4. Letra ac) — coeficiente del art. 4.Cinco, compatibilidad y redondeo

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Salud_Mental_Coeficiente_Minora_Tope:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Salud_Mental_Coeficiente_Minora_Tope:
  # Art. 4.Uno.ac).4 con el art. 4.Cinco: el 30 % de 400 euros son 120 y el tope de 150 minorado
  # por el coeficiente 0,5 queda en 75; el coeficiente multiplica el límite, no el resultado
  # (ADR 005 §12), así que la deducción es 75 y no 60.
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $400.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Conceptos_Compatibles_Redondeo_Unico:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Conceptos_Compatibles_Redondeo_Unico:
  # Art. 4.Uno.ac): «Los anteriores conceptos serán compatibles entre sí». Con familia numerosa,
  # crónica y daño cerebral topan en 150 cada uno (300 en total); bucodental y mental dan 30 % de
  # 333,35 = 100,005 cada uno y lentes, también 100,005, topan en 100. La suma en `decimal` es
  # 600,01 y el único redondeo a `money` da 600,01; redondear cada concepto por separado daría
  # 600,02 (ADR 003 §3.d.1).
  definition result.chronic_or_rare_disease_expense equals $200.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $200.00
  definition result.oral_health_expense equals $333.35
  definition result.mental_health_expense equals $333.35
  definition result.graduated_lenses_expense equals $333.35
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $600.01
```

## 5. Letra ac) — prorrateo de la base entre declarantes

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Base_Prorrateada_Entre_Dos:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Base_Prorrateada_Entre_Dos:
  # Art. 4.Uno.ac), párrafo cuarto: la base se prorratea «por partes iguales» y el límite es por
  # contribuyente. Dos declarantes con 300 euros de gasto crónico: la base de cada uno es 150 y su
  # propio máximo de 100 recorta el importe a 100 (no a 50: no se prorratea el resultado).
  definition result.chronic_or_rare_disease_expense equals $300.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.health_expenses_deduction = $100.00
```

## 6. Letra ac) — fronteras de cero, negativos y divisor a cero

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Sin_Gastos:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Sin_Gastos:
  # Sin gastos devenga 0,00.
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Un_Centimo:
  # Un céntimo al 30 % son 0,003, que la conversión a `money` deja en 0,00; nunca negativo.
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.01
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Gasto_Negativo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Gasto_Negativo:
  # Un gasto negativo está fuera de dominio y se acota en 0 (ADR 003 §4.1).
  definition result.chronic_or_rare_disease_expense equals -$1,000.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals -$50.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Declarantes_Cero:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Declarantes_Cero:
  # Precondición «>= 1» del llamador: el divisor se acota a 1 para que un cero fuera de contrato no
  # llegue al denominador (ADR 003 §4.4). 50 euros se quedan en 50.
  definition result.chronic_or_rare_disease_expense equals $50.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.health_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Sanitario_Limite_Renta_No_Cumplido:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_W2CV22_Coder_Sanitario_Limite_Renta_No_Cumplido:
  # Art. 4.Uno.ac), requisito a): por encima de los límites de base liquidable no hay deducción.
  definition result.chronic_or_rare_disease_expense equals $500.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $500.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals false
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

## 7. Letra ad) — porcentaje general del 30 %

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Treinta_Por_Ciento:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Treinta_Por_Ciento:
  # Art. 4.Uno.ad), párrafo primero: 30 % de 200 euros son 60, por debajo del límite de 150.
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Tope_Ciento_Cincuenta_Menos_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Tope_Ciento_Cincuenta_Menos_Un_Centimo:
  # Art. 4.Uno.ad): 30 % de 499,97 son 149,991 → 149,99 al convertir a `money`.
  definition result.sport_expenses_amount equals $499.97
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Tope_Ciento_Cincuenta_Exacto:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Tope_Ciento_Cincuenta_Exacto:
  # Art. 4.Uno.ad): 30 % de 500 euros son 150, justo el límite.
  definition result.sport_expenses_amount equals $500.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Tope_Ciento_Cincuenta_Mas_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Tope_Ciento_Cincuenta_Mas_Un_Centimo:
  # Art. 4.Uno.ad): 30 % de 500,03 son 150,009 y el límite de 150 los recorta.
  definition result.sport_expenses_amount equals $500.03
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $150.00
```

## 8. Letra ad) — fronteras de edad y discapacidad

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Edad_Sesenta_Y_Cinco:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Edad_Sesenta_Y_Cinco:
  # Art. 4.Uno.ad), párrafo segundo: con 65 años cumplidos el 50 % de 200 son 100.
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 65
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Edad_Sesenta_Y_Cuatro:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Edad_Sesenta_Y_Cuatro:
  # Art. 4.Uno.ad): con 64 años sigue el 30 % de 200, que son 60.
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 64
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Edad_Setenta_Y_Cinco:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Edad_Setenta_Y_Cinco:
  # Art. 4.Uno.ad), párrafo tercero: con 75 años el 100 % de 200 son 200, topados en 150.
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 75
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Edad_Setenta_Y_Cuatro:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Edad_Setenta_Y_Cuatro:
  # Art. 4.Uno.ad): con 74 años está en el tramo del 50 %: 100 sobre 200.
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 74
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Discapacidad_Treinta_Y_Tres:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Discapacidad_Treinta_Y_Tres:
  # Art. 4.Uno.ad), párrafo segundo: discapacidad del 33 % → 50 % de 200 = 100.
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals Between33And65
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Discapacidad_Sesenta_Y_Cinco:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Discapacidad_Sesenta_Y_Cinco:
  # Art. 4.Uno.ad), párrafo tercero: discapacidad del 65 % → 100 % de 200, topado en 150.
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals AtLeast65
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $150.00
```

## 9. Letra ad) — coeficiente, prorrateo, cero y negativos

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Coeficiente_Minora_Tope:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Coeficiente_Minora_Tope:
  # Art. 4.Cinco sobre la letra ad): el 50 % de 200 son 100 y el límite de 150 minorado por el
  # coeficiente 0,5 queda en 75; el coeficiente multiplica el límite y no el resultado (ADR 005
  # §12), así que la deducción es 75 y no 50.
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 65
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Base_Prorrateada_Entre_Dos:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Base_Prorrateada_Entre_Dos:
  # Art. 4.Uno.ad), párrafo quinto: dos declarantes con 400 euros de gasto, la base de cada uno es
  # 200 y su 30 % son 60.
  definition result.sport_expenses_amount equals $400.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Sin_Gastos:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Sin_Gastos:
  # Sin gasto devenga 0,00; el gasto de un céntimo al 30 % también queda en 0,00.
  definition result.sport_expenses_amount equals $0.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Un_Centimo:
  # Un céntimo al 30 % son 0,003 y la conversión a `money` deja 0,00.
  definition result.sport_expenses_amount equals $0.01
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Gasto_Negativo:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Gasto_Negativo:
  # Un gasto negativo está fuera de dominio y se acota en 0 (ADR 003 §4.1).
  definition result.sport_expenses_amount equals -$1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Declarantes_Cero:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Declarantes_Cero:
  # Precondición «>= 1» del llamador: el divisor se acota a 1 (ADR 003 §4.4). 100 euros al 30 % = 30.
  definition result.sport_expenses_amount equals $100.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.sport_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Limite_Renta_No_Cumplido:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Limite_Renta_No_Cumplido:
  # Art. 4.Uno.ad), requisito a): por encima de los límites de base liquidable no hay deducción.
  definition result.sport_expenses_amount equals $500.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals false
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV22_Coder_Deporte_Coeficiente_Cero:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_W2CV22_Coder_Deporte_Coeficiente_Cero:
  # Coeficiente 0 (base en el límite superior del tramo): el límite queda a 0 y no hay deducción.
  definition result.sport_expenses_amount equals $500.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```
