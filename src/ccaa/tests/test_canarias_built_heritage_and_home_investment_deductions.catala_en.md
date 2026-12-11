> Using Canarias_built_heritage_and_home_investment_deductions

# Tests (Coder) — W2-CA-06 Deducciones del inmueble: restauración de bienes de interés cultural e inversión en vivienda habitual (arts. 6 y 14)

Cada umbral del BOE se prueba en sus dos lados y en el céntimo que lo desplaza (`u - 0,01`, `u`,
`u + 0,01`), y cada importe que puede quedar a cero se prueba en `$0` y en `$0.01`, como fija el
protocolo de la Oleada 2.

- **Art. 6:** el 10 por 100 de las cantidades destinadas y el tope del 10 por 100 de la cuota íntegra
  autonómica. El umbral del 10 % es un porcentaje, no un importe, así que se prueba por su efecto: un
  caso holgado, uno en el que el tope muerde en el céntimo y otros dos en los que el tope recorta.
- **Art. 14:** los umbrales de renta de 26.035,00 y 46.455,00 euros («inferior a» es `<`, «igual o
  superior … e inferior a» es `>=` y `<`: ADR 003 §1.1), la frontera de edad de 40 años («menor de 40
  años» es `taxpayer_completed_age < 40`, ADR 002 y ADR 003 §1.1) y la base máxima de 6.000,00 euros,
  que se prueba en 5.999,99, 6.000,00 y 6.000,01.
- **Clase `negative_money`:** una cantidad destinada negativa en el art. 6 y un importe invertido
  negativo en el art. 14 dejan las dos deducciones en `$0` (ADR 003 §4.1). Una renta negativa no
  anula la deducción —el suelo `$0` recae sobre el importe deducible, no sobre la base que mide el
  tramo—: cae en el tramo inferior del art. 14, que es lo que dice la tabla.
- **Clase `zero_divisor`:** no aplica, porque ninguno de los dos *scope* divide. El ticket no declara
  divisores propios (`zero_divisor_fields` vacío).
- **Clase `boundary_dates`:** el período impositivo del ejercicio es el del devengo —último día del
  período, `|2026-12-31|` para 2026 (art. 61.3.ª LIRPF y ADR 003 §2.4)—, pero ninguna de las dos
  deducciones se cuantifica con fechas (decisión 11 del módulo): los dos *scope* no reciben fecha
  alguna y no hay aquí una frontera de fechas que probar.

## Artículo 6 — restauración, rehabilitación o reparación de bienes de interés cultural

```catala
#[test]
declaration scope Test_W2CA06_Art6_Zero_Expenses:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_Zero_Expenses:
  # Frontera inferior del importe: sin cantidades destinadas no hay deducción. El art. 6 no tiene
  # ninguna frontera de fechas: las cantidades destinadas se refieren al período impositivo del
  # devengo (el último día del ejercicio, `|2026-12-31|` para 2026, art. 61.3.ª LIRPF y ADR 003
  # §2.4), que el *scope* no recibe (decisión 11 del módulo).
  definition result.restoration_expenses equals $0.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.built_heritage_restoration_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_One_Cent_Expenses:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_One_Cent_Expenses:
  # $0.01 de cantidad destinada dan 0,001 euros, que el único redondeo deja en `$0.00`
  # (ADR 003 §3.d): el importe se arrastra en `decimal` y se convierte una sola vez.
  definition result.restoration_expenses equals $0.01
  definition result.regional_gross_tax equals $1,000.00
  assertion result.built_heritage_restoration_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_Well_Below_Quota_Limit:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_Well_Below_Quota_Limit:
  # 10 por 100 de 100,00 euros = 10,00, muy por debajo del tope del 10 por 100 de 1.000,00 (= 100,00).
  definition result.restoration_expenses equals $100.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.built_heritage_restoration_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_Exactly_At_Quota_Limit:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_Exactly_At_Quota_Limit:
  # El importe (100,00) es exactamente el tope (10 por 100 de 1.000,00 = 100,00): no hay recorte y la
  # deducción es 100,00. El límite pertenece al importe que lo alcanza.
  definition result.restoration_expenses equals $1,000.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.built_heritage_restoration_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_One_Cent_Over_Quota_Limit:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_One_Cent_Over_Quota_Limit:
  # 10 por 100 de 1.000,01 = 100,001 → 100,00 al convertir a `money`; el tope, 10 por 100 de 1.000,00 =
  # 100,00, no recorta: es la frontera por el lado del céntimo que no cambia el importe.
  definition result.restoration_expenses equals $1,000.01
  definition result.regional_gross_tax equals $1,000.00
  assertion result.built_heritage_restoration_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_Quota_Limit_Binds:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_Quota_Limit_Binds:
  # Con cuota íntegra autonómica de 800,00 el tope es 80,00 y las cantidades destinadas (2.000,00) darían
  # 200,00: manda el tope del art. 6.
  definition result.restoration_expenses equals $2,000.00
  definition result.regional_gross_tax equals $800.00
  assertion result.built_heritage_restoration_deduction = $80.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_Quota_Limit_Binds_By_A_Cent:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_Quota_Limit_Binds_By_A_Cent:
  # El tope es 10 por 100 de 1.234,50 = 123,45; el importe, 10 por 100 de 1.234,56 = 123,456 → 123,46.
  # El céntimo que separa el importe del tope se decide después del único redondeo de cada magnitud.
  definition result.restoration_expenses equals $1,234.56
  definition result.regional_gross_tax equals $1,234.50
  assertion result.built_heritage_restoration_deduction = $123.45
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_Single_Rounding:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_Single_Rounding:
  # 10 por 100 de 1.234,56 = 123,456 → 123,46 con el único redondeo de la cadena (ADR 003 §3.d). Con
  # cuota de 10.000,00 el tope (1.000,00) no interviene.
  definition result.restoration_expenses equals $1,234.56
  definition result.regional_gross_tax equals $10,000.00
  assertion result.built_heritage_restoration_deduction = $123.46
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_Zero_Quota:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_Zero_Quota:
  # Sin cuota íntegra autonómica el tope del art. 6 es `$0`: la deducción no puede ser negativa ni
  # positiva (ADR 003 §4.1).
  definition result.restoration_expenses equals $5,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.built_heritage_restoration_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art6_Negative_Expenses:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasBuiltHeritageRestorationDeduction
scope Test_W2CA06_Art6_Negative_Expenses:
  # Clase `negative_money`: una cantidad destinada negativa está fuera de dominio y no puede producir
  # una deducción negativa; el importe se acota en `$0` (ADR 003 §4.1).
  definition result.restoration_expenses equals -$1,000.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.built_heritage_restoration_deduction = $0.00
```

## Artículo 14 — inversión en vivienda habitual

### Frontera de renta de 26.035,00 euros

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_26034_99_From_40:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_26034_99_From_40:
  # «Si la renta es inferior a 26.035 euros: el 5%»: 26.034,99 es inferior y con 45 años cumplidos el
  # tipo es el 5 %. 5 por 100 de 1.000,00 = 50,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $26,034.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_26035_00_From_40:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_26035_00_From_40:
  # «Si la renta es igual o superior a 26.035 euros e inferior a 46.455 euros: el 3,5%»: la renta exacta
  # entra en el segundo tramo (ADR 003 §1.1). 3,5 por 100 de 1.000,00 = 35,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $26,035.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $35.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_26035_01_From_40:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_26035_01_From_40:
  # Un céntimo por encima del umbral sigue en el 3,5 %.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $26,035.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $35.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_26034_99_Under_40:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_26034_99_Under_40:
  # Los porcentajes incrementados del art. 14 son «del 5,5 % y del 4 %, respectivamente, si el
  # contribuyente es menor de 40 años»: con 39 años, el tramo inferior lleva el 5,5 %.
  # 5,5 por 100 de 1.000,00 = 55,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $26,034.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $55.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_26035_00_Under_40:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_26035_00_Under_40:
  # En el umbral exacto, con 39 años, el segundo tramo lleva el 4 %: 40,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $26,035.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $40.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_26035_01_Under_40:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_26035_01_Under_40:
  # Un céntimo por encima del umbral, con 39 años: el 4 % del segundo tramo.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $26,035.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $40.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_Is_General_Plus_Savings:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_Is_General_Plus_Savings:
  # La «renta» de la tabla es la base imponible general más la del ahorro (decisión 4): 20.000,00 +
  # 6.035,00 = 26.035,00, que ya está en el segundo tramo. Con 45 años, el 3,5 % de 1.000,00 = 35,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,035.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $35.00
```

### Frontera de renta de 46.455,00 euros

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_46454_99:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_46454_99:
  # 46.454,99 es inferior a 46.455: el 3,5 % con 45 años. 3,5 por 100 de 1.000,00 = 35,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $35.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_46455_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_46455_00:
  # La tabla del art. 14 fija porcentaje solo «inferior a 46.455 euros»: en el umbral exacto no hay
  # deducción autonómica (decisión 5).
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_46455_01:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_46455_01:
  # Un céntimo por encima del umbral superior: tampoco hay porcentaje aplicable.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Income_46455_00_Under_40:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Income_46455_00_Under_40:
  # La edad incrementa los porcentajes de los dos tramos, no crea un tercero: con 39 años y renta de
  # 46.455,00 tampoco hay deducción.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $0.00
```

### Frontera de edad de 40 años

```catala
#[test]
declaration scope Test_W2CA06_Art14_Age_39_First_Bracket:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Age_39_First_Bracket:
  # «menor de 40 años» es `taxpayer_completed_age < 40` (ADR 002 y ADR 003 §1.1): con 39 años, el
  # 5,5 % del tramo inferior. 5,5 por 100 de 1.000,00 = 55,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $55.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Age_40_First_Bracket:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Age_40_First_Bracket:
  # Quien ha cumplido los 40 años ya no es «menor de 40 años»: 5 por 100 de 1.000,00 = 50,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_investment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Age_41_First_Bracket:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Age_41_First_Bracket:
  # Un año más no cambia el 5 % del tramo inferior.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 41
  assertion result.primary_residence_investment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Age_39_Second_Bracket:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Age_39_Second_Bracket:
  # Con 39 años y renta de 30.000,00, el 4 %: 40,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_investment_deduction = $40.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Age_40_Second_Bracket:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Age_40_Second_Bracket:
  # Con 40 años cumplidos y renta de 30.000,00, el 3,5 %: 35,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_investment_deduction = $35.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Age_41_Second_Bracket:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Age_41_Second_Bracket:
  # Con 41 años y renta de 30.000,00, el 3,5 %.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 41
  assertion result.primary_residence_investment_deduction = $35.00
```

### Base máxima de 6.000,00 euros

```catala
#[test]
declaration scope Test_W2CA06_Art14_Base_5999_99:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Base_5999_99:
  # Por debajo de la base máxima el porcentaje se aplica a la cantidad satisfecha: 5 por 100 de
  # 5.999,99 = 299,9995 → 300,00 con el único redondeo (ADR 003 §3.d).
  definition result.investment_amount equals $5,999.99
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Base_6000_00:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Base_6000_00:
  # En la base máxima exacta el 5 % se aplica sobre los 6.000,00 íntegros: 300,00.
  definition result.investment_amount equals $6,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Base_6000_01:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Base_6000_01:
  # «La base máxima de esta deducción será de 6.000 euros anuales»: el céntimo que excede la base no
  # se tiene en cuenta, de modo que el importe sigue siendo 5 por 100 de 6.000,00 = 300,00 y no
  # 300,0005.
  definition result.investment_amount equals $6,000.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Base_6000_01_Second_Bracket:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Base_6000_01_Second_Bracket:
  # La base máxima y el tramo son independientes: con renta de 30.000,00 y cantidad de 6.000,01 el
  # 3,5 % se aplica sobre los 6.000,00 acotados: 210,00.
  definition result.investment_amount equals $6,000.01
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $210.00
```

### Extemos inferiores y clase `negative_money`

```catala
#[test]
declaration scope Test_W2CA06_Art14_Zero_Investment:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Zero_Investment:
  # Frontera inferior del importe: sin cantidades satisfechas no hay deducción.
  definition result.investment_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_One_Cent_Investment:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_One_Cent_Investment:
  # $0.01 al 5 % son 0,0005 euros: el único redondeo deja el importe en `$0.00`.
  definition result.investment_amount equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Negative_Investment:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Negative_Investment:
  # Clase `negative_money`: una cantidad satisfecha negativa está fuera de dominio y la base limitada
  # se acota en `$0` (ADR 003 §4.1); la deducción no puede ser negativa.
  definition result.investment_amount equals -$1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_Negative_Income_First_Bracket:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_Negative_Income_First_Bracket:
  # Clase `negative_money`: la renta de la tabla se suma con su signo (ADR 003 §4.1) y una renta
  # negativa —-1.000,00 + -500,00 = -1.500,00— es «inferior a 26.035 euros», de modo que el tipo es el
  # 5 % del tramo inferior. El suelo `$0` recae sobre el importe deducible, que no puede ser negativo,
  # no sobre la base que mide el tramo: 5 por 100 de 1.000,00 = 50,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CA06_Art14_General_Base_Negative_With_Savings:
  output result scope Canarias_built_heritage_and_home_investment_deductions.CanariasPrimaryResidenceInvestmentDeduction
scope Test_W2CA06_Art14_General_Base_Negative_With_Savings:
  # Las dos bases se suman con su signo (ADR 003 §4.1): -5.000,00 + 10.000,00 = 5.000,00, renta del
  # tramo inferior; con 45 años, el 5 % de 1.000,00 = 50,00.
  definition result.investment_amount equals $1,000.00
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_investment_deduction = $50.00
```
