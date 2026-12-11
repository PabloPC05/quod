> Using Madrid_regional_settlement

# Tests de frontera — `Madrid_regional_settlement` (W2-M-18, arts. 73, 77 y 56.3 LIRPF)

Cubre la suma del art. 73, las dos minoraciones del art. 77.1 (el 50 por ciento de las deducciones
de los apartados 2 a 5 del art. 68 y el importe de las deducciones autonómicas), el suelo de `$0`
del art. 77.2 y la diferencia del art. 56.3 entre el mínimo autonómico y el estatal. La frontera del
ticket es `$0`: se prueba en `$0.00` y en `$0.01` (§1 y §3), y la clase de entrada `negative_money`
en §6.

Tres grupos de casos son obligatorios en este módulo y están aislados en secciones propias:

- **El medio céntimo (§3 y §4).** La mitad del art. 68 se compone en `decimal`, de modo que un
  céntimo de deducción son 0,005 exactos y entran en el único redondeo de la cuota líquida
  (ADR 003 §3.d.1). Con una deducción de 0,03 euros la mitad es 0,015 y con 0,05 euros es 0,025: los
  tres casos se prueban con una cuota íntegra de 1.000,00 euros, donde el redondeo final sí decide.
- **El 50 por ciento autonómico no se adelanta al estatal (§3).** El art. 67.1.b) resta el 50 por
  ciento de las mismas deducciones de la cuota íntegra estatal (`State_deductions.StateTaxDeductions`,
  W1-16) y el art. 77.1.a) el otro 50 por ciento de la autonómica. Las dos capas reciben el importe
  **total**: `Test_Art_77_Article_68_Half_Not_Advanced` fija que con 1.000,00 euros de deducciones la
  cuota líquida autonómica baja 500,00 y no 1.000,00 ni 250,00.
- **El acotado de las deducciones y de la cuota resultante en `$0` (§5 y §6).** Una deducción
  negativa no puede subir la cuota líquida (ADR 003 §4.1) y una cuota líquida negativa se lleva a
  `$0` por el art. 77.2.

## 1. Art. 73 — suma de las dos cuantías (frontera `$0` y `$0.01`)

```catala
#[test]
declaration scope Test_Art_73_Both_Cuotas_Zero:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_73_Both_Cuotas_Zero:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Art_73_One_Cent_General_Cuota:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_73_One_Cent_General_Cuota:
  definition result.general_base_regional_gross_tax equals $0.01
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = $0.01
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.01
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Art_73_One_Cent_Savings_Cuota:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_73_One_Cent_Savings_Cuota:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_gross_tax = $0.01
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Art_73_General_And_Savings_Cuotas_Summed:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_73_General_And_Savings_Cuotas_Summed:
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = $1,000.00
  assertion result.regional_savings_gross_tax = $500.00
  assertion result.regional_gross_tax = $1,500.00
  assertion result.regional_net_tax_liability = $1,500.00
```

## 2. Art. 77.1 — sin deducciones la cuota líquida es la cuota íntegra

```catala
#[test]
declaration scope Test_Art_77_No_Deductions_Net_Equals_Gross:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_No_Deductions_Net_Equals_Gross:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_gross_tax = $6,000.00
  assertion result.regional_net_tax_liability = $6,000.00

#[test]
declaration scope Test_Art_77_Deductions_Of_One_Cent_Each:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Deductions_Of_One_Cent_Each:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.total_regional_deductions equals $0.01
  # 6.000,00 − 0,005 − 0,01 = 5.999,985 y el único redondeo de la cadena da 5.999,99.
  assertion result.regional_net_tax_liability = $5,999.99
```

## 3. Art. 77.1.a) — el 50 por ciento de las deducciones de los apartados 2 a 5 del art. 68

```catala
#[test]
declaration scope Test_Art_77_Article_68_Half_Not_Advanced:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Article_68_Half_Not_Advanced:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  # Importe TOTAL de las deducciones de los apartados 2 a 5 del art. 68. El otro
  # 50 por ciento lo resta la cuota íntegra estatal por el art. 67.1.b).
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $0.00
  # 6.000,00 − 500,00 = 5.500,00: la mitad, no la totalidad (5.000,00) ni la mitad
  # de una mitad (5.250,00), que es lo que daría un importe ya minorado en la capa
  # estatal.
  assertion result.regional_net_tax_liability = $5,500.00

#[test]
declaration scope Test_Art_77_Article_68_Half_Cent_Rounds_At_The_End:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Article_68_Half_Cent_Rounds_At_The_End:
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.total_regional_deductions equals $0.00
  # La mitad de un céntimo es 0,005: 1.000,00 − 0,005 = 999,995, que redondea
  # alejándose de cero a 1.000,00. Redondear la mitad antes a `money` daría 0,01 y
  # 999,99 (ADR 003 §3.d.1).
  assertion result.regional_net_tax_liability = $1,000.00

#[test]
declaration scope Test_Art_77_Article_68_Three_Cents_Half_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Article_68_Three_Cents_Half_Cent:
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.total_regional_deductions equals $0.00
  # 1.000,00 − 0,015 = 999,985, que redondea a 999,99.
  assertion result.regional_net_tax_liability = $999.99

#[test]
declaration scope Test_Art_77_Article_68_Five_Cents_Half_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Article_68_Five_Cents_Half_Cent:
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.05
  definition result.total_regional_deductions equals $0.00
  # 1.000,00 − 0,025 = 999,975, que redondea a 999,98.
  assertion result.regional_net_tax_liability = $999.98

#[test]
declaration scope Test_Art_77_Article_68_Odd_Amount_Half_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Article_68_Odd_Amount_Half_Cent:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $3,333.33
  definition result.total_regional_deductions equals $0.00
  # 3.333,33 × 50 % = 1.666,665 y 6.000,00 − 1.666,665 = 4.333,335, que redondea a
  # 4.333,34.
  assertion result.regional_net_tax_liability = $4,333.34
```

## 4. Art. 77.1.b) — importe de las deducciones autonómicas

```catala
#[test]
declaration scope Test_Art_77_Regional_Deductions_One_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Regional_Deductions_One_Cent:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.01
  assertion result.regional_net_tax_liability = $5,999.99

#[test]
declaration scope Test_Art_77_Regional_Deductions_Exact_Amount:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Regional_Deductions_Exact_Amount:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $250.00
  assertion result.regional_net_tax_liability = $5,750.00

#[test]
declaration scope Test_Art_77_Both_Deductions_Composed_In_Decimal:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Both_Deductions_Composed_In_Decimal:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $250.00
  # 6.000,00 − 500,00 − 250,00 = 5.250,00.
  assertion result.regional_net_tax_liability = $5,250.00

#[test]
declaration scope Test_Art_77_Both_Deductions_Half_Cent_Each:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Both_Deductions_Half_Cent_Each:
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.total_regional_deductions equals $0.01
  # 0,005 + 0,01 = 0,015: los dos medios céntimos se suman en `decimal` antes del
  # único redondeo de la cuota líquida (1.000,00 − 0,015 = 999,985 → 999,99).
  assertion result.regional_net_tax_liability = $999.99
```

## 5. Art. 77.2 — la cuota líquida no puede ser negativa

```catala
#[test]
declaration scope Test_Art_77_Deductions_Exceed_Gross_Tax:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Deductions_Exceed_Gross_Tax:
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_gross_tax = $100.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Art_77_Regional_Deductions_Exceed_Gross_Tax:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Regional_Deductions_Exceed_Gross_Tax:
  definition result.general_base_regional_gross_tax equals $50.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $100.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Art_77_Deductions_Equal_Gross_Tax:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Deductions_Equal_Gross_Tax:
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $2,000.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Art_77_Zero_Gross_Tax_With_Deductions:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Zero_Gross_Tax_With_Deductions:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $100.00
  assertion result.regional_net_tax_liability = $0.00
```

## 6. Clase de entrada `negative_money` — una deducción negativa no sube la cuota líquida

```catala
#[test]
declaration scope Test_Art_77_Negative_Regional_Deductions_Do_Not_Raise_Net:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Negative_Regional_Deductions_Do_Not_Raise_Net:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals -$100.00
  assertion result.regional_net_tax_liability = $6,000.00

#[test]
declaration scope Test_Art_77_Negative_Article_68_Deductions_Do_Not_Raise_Net:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Negative_Article_68_Deductions_Do_Not_Raise_Net:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $6,000.00

#[test]
declaration scope Test_Art_77_Negative_Deductions_With_One_Cent_Still_Deducted:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_77_Negative_Deductions_With_One_Cent_Still_Deducted:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.total_regional_deductions equals $0.01
  # El acotado es de cada deducción a `$0`, no de la suma: la deducción autonómica
  # positiva se sigue practicando entera.
  assertion result.regional_net_tax_liability = $5,999.99
```

## 7. Art. 56.3 — ajuste del mínimo personal y familiar autonómico

```catala
#[test]
declaration scope Test_Art_56_3_Adjustment_Increases_The_Minimum:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_56_3_Adjustment_Increases_The_Minimum:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  # 5.956,65 − 5.550,00: el mínimo autonómico del art. 2 del Decreto Legislativo
  # 1/2010 supera al del art. 57 LIRPF y el ajuste es el incremento.
  assertion result.regional_allowance_adjustment = $406.65

#[test]
declaration scope Test_Art_56_3_Adjustment_Decreases_The_Minimum:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_56_3_Adjustment_Decreases_The_Minimum:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $8,100.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  # El art. 56.3 dice «incrementados o disminuidos»: el ajuste conserva el signo y
  # no se acota en `$0`.
  assertion result.regional_allowance_adjustment = -$2,143.35

#[test]
declaration scope Test_Art_56_3_Adjustment_Zero:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_56_3_Adjustment_Zero:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_allowance_adjustment = $0.00

#[test]
declaration scope Test_Art_56_3_Adjustment_Of_One_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_56_3_Adjustment_Of_One_Cent:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_allowance_adjustment = $0.01

#[test]
declaration scope Test_Art_56_3_Adjustment_Does_Not_Change_Net_Tax_Liability:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Art_56_3_Adjustment_Does_Not_Change_Net_Tax_Liability:
  definition result.general_base_regional_gross_tax equals $6,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $8,100.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  # El ajuste del mínimo modula el mínimo (y con él la cuota íntegra de W2-M-01),
  # no la cuota líquida: aquí no se resta ni se suma dos veces.
  assertion result.regional_allowance_adjustment = -$2,143.35
  assertion result.regional_net_tax_liability = $6,000.00
```
