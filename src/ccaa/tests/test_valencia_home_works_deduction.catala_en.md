> Using Valencia_home_works_deduction

# Tests de frontera — W2-CV-17. Deducción por obras de conservación o mejora de la vivienda habitual (art. 4.Uno.w)

Los umbrales del ticket se prueban así: el tope en dinero de la base (5.500 euros) en `u-0.01`,
`u` y `u+0.01`, y la base de la deducción en `$0` y `$0.01`. El 20 % y el 50 % son porcentajes
legales que se prueban por el importe que producen (200,00 y 500,00 euros sobre una base de
1.000,00), y el 33 % es el hecho de accesibilidad que activa el 50 % (booleano, no una magnitud
continua): se prueba con el hecho presente y ausente.

Las dos clases de entrada que el ticket declara se cubren así: `zero_divisor`, con el porcentaje
de titularidad a `0.0`, que deja la base máxima ponderada en cero y la deducción en `$0`; y
`negative_money`, con una cantidad satisfecha negativa (`-$1,000.00`), que el módulo acota en `$0`
porque el importe de una deducción en cuota nunca es negativo (ADR 003 §4.1).

Los importes esperados están calculados a mano desde el art. 4.Uno.w), sin ejecutar el módulo.

## Porcentaje del 20 % y del 50 %

```catala
#[test]
declaration scope Test_W2CV17_Porcentaje_Veinte:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Porcentaje_Veinte:
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # El 20 % de 1.000,00 euros.
  assertion result.home_works_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CV17_Porcentaje_Cincuenta_Accesibilidad:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Porcentaje_Cincuenta_Accesibilidad:
  definition result.works_amount equals $1,000.00
  # Obras dirigidas a mejorar la accesibilidad de personas con discapacidad >= 33 %: el 50 % es
  # el porcentaje aplicable, no un techo discrecional (ADR 005 §16).
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $500.00
```

## Base de la deducción en $0 y $0.01

```catala
#[test]
declaration scope Test_W2CV17_Base_Cero:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Base_Cero:
  definition result.works_amount equals $0
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV17_Base_Un_Centimo:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Base_Un_Centimo:
  definition result.works_amount equals $0.01
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # El 20 % de un céntimo son 0,002 euros; el redondeo único los deja en cero céntimos.
  assertion result.home_works_deduction = $0.00
```

## Base máxima anual de 5.500 euros

```catala
#[test]
declaration scope Test_W2CV17_Base_Maxima_Menos_Un_Centimo:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Base_Maxima_Menos_Un_Centimo:
  definition result.works_amount equals $5,499.99
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # 20 % de 5.499,99 = 1.099,998; el redondeo único lo lleva a 1.100,00.
  assertion result.home_works_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV17_Base_Maxima_Exacta:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Base_Maxima_Exacta:
  definition result.works_amount equals $5,500.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV17_Base_Maxima_Mas_Un_Centimo:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Base_Maxima_Mas_Un_Centimo:
  definition result.works_amount equals $5,500.01
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # Por encima del tope la base se queda en 5.500,00: 1.100,00 y no 1.100,002.
  assertion result.home_works_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV17_Base_Maxima_Muerde:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Base_Maxima_Muerde:
  definition result.works_amount equals $6,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # Con 6.000,00 satisfechos la base se acota en 5.500,00: 1.100,00 y no los 1.200,00 del 20 %
  # sin tope.
  assertion result.home_works_deduction = $1,100.00
```

## Ponderación por el porcentaje de titularidad

```catala
#[test]
declaration scope Test_W2CV17_Titularidad_Medio:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Titularidad_Medio:
  definition result.works_amount equals $3,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  # Base máxima ponderada: 5.500,00 × 0,5 = 2.750,00, por debajo de los 3.000,00 satisfechos.
  definition result.ownership_percentage equals 0.5
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # 20 % de 2.750,00 = 550,00.
  assertion result.home_works_deduction = $550.00
```

## Subvenciones públicas (letra c)

```catala
#[test]
declaration scope Test_W2CV17_Subvencion_Minora_Base:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Subvencion_Minora_Base:
  definition result.works_amount equals $2,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  # La parte financiada con subvenciones públicas no da derecho a deducción.
  definition result.public_subsidy_amount equals $500.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # 20 % de (2.000,00 − 500,00) = 300,00.
  assertion result.home_works_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CV17_Subvencion_Excede_Base:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Subvencion_Excede_Base:
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $2,000.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # La base no puede ser negativa: se acota en $0.
  assertion result.home_works_deduction = $0.00
```

## Exclusiones y límite de renta

```catala
#[test]
declaration scope Test_W2CV17_Renovables_Letra_O:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Renovables_Letra_O:
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  # Inversión renovable a la que aplica la deducción de la letra o): no da derecho a esta.
  definition result.renewable_energy_investment_under_letter_o equals true
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV17_Limite_Renta_No_Cumplido:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Limite_Renta_No_Cumplido:
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  # Por encima del límite del art. 4.Cuatro no hay derecho a la deducción.
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

## Coeficiente del art. 4.Cinco y clases de entrada

```catala
#[test]
declaration scope Test_W2CV17_Coeficiente_Medio:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Coeficiente_Medio:
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  # El coeficiente del art. 4.Cinco multiplica el importe de la deducción (ADR 005 §12).
  definition result.deduction_amount_coefficient equals 0.5
  # 20 % × 0,5 × 1.000,00 = 100,00.
  assertion result.home_works_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV17_Importe_Negativo:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Importe_Negativo:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio.
  definition result.works_amount equals -$1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  # La deducción nunca es negativa: se acota en $0 (ADR 003 §4.1).
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV17_Coeficiente_Negativo:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Coeficiente_Negativo:
  # Un coeficiente del art. 4.Cinco negativo es un dato fuera de dominio que invierte el signo del
  # producto: 20 % × (-0,5) × 1.000,00 = -100,00. El importe de una deducción en cuota nunca es
  # negativo, así que se acota en $0 (ADR 003 §4.1 y ADR 005 §19).
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV17_Titularidad_Cero:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction
scope Test_W2CV17_Titularidad_Cero:
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0
  # Clase `zero_divisor`: con titularidad cero la base máxima ponderada es cero.
  definition result.ownership_percentage equals 0.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```
