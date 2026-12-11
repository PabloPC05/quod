> Using Catalonia_tax_liability

# Tests (Coder) — W2-CT-13. Ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77

El módulo es un cierre de restas y sumas sobre importes que ya llegan redondeados, así que los casos
se agrupan por lo que cada uno fija: la estructura del art. 77.1 y el reparto del 50 por ciento entre
la cuota estatal y la autonómica, el medio céntimo del art. 77.1.a), la lista de deducciones
autonómicas en sus dos extremos, el suelo del art. 77.2, el ajuste del art. 56.3 y el encadenado con
la escala autonómica del art. 611-1 del Decreto Legislativo 1/2024.

Los importes esperados están calculados a mano desde la escala del art. 611-1 y el redondeo de
`money` de `src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo:

- `escala_general(20.000,00) = 2.125,00`: 12.500,00 × 9,50 % = 1.187,50 y 7.500,00 × 12,50 % =
  937,50.
- `escala_general(10.000,00) = 950,00` (10.000,00 × 9,50 %), la base sobre la que se prueban las
  restas del art. 77.
- `escala_general(30.000,00) = 3.655,00`: 1.187,50 + 9.500,00 × 12,50 % = 1.187,50 + 8.000,00 ×
  16,00 % = 1.280,00.
- `escala_general(6.000,00) = 570,00`, `escala_general(5.000,00) = 475,00` y
  `escala_general(5.550,00) = 527,25` (los tres × 9,50 %), que son las cuotas del mínimo autonómico
  que el art. 74.1.2.º resta a la cuota de la base.
- `escala_general(3.000,00) = 285,00`, `escala_general(17.000,00) = 1.187,50 + 4.500,00 × 12,50 % =
  1.750,00` y `escala_general(1.980,00) = 188,10`, las tres que fija la especialidad del art. 75.
- La escala del ahorro del art. 76 sobre 10.000,00 da `6.000,00 × 9,50 % + 4.000,00 × 10,50 % =
  570,00 + 420,00 = 990,00`.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida queda en
cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por debajo
(`−$0,01`), que es el único punto en que la excepción del apartado 2 actúa. El punto inferior de la
frontera no es una cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta.

**Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0,01` —al céntimo más
próximo, alejándose de cero—, de modo que una deducción de un céntimo minora la cuota en un céntimo y
no en cero; `0,05 × 50 % = 0,025` da `$0,03` y no `$0,02`, que es lo que distinguiría un redondeo al
par.

**Clases de entrada del ticket.** `empty_and_singleton_list`: `regional_deductions` se prueba vacía y
con un solo importe. `negative_money`: el agregado del art. 68, la deducción autonómica y la base
liquidable general se prueban negativos.

**Reparto del 50 por ciento.** El test de estructura fija que la minoración es la mitad del agregado y
no el agregado entero: 1.000,00 euros de deducciones del art. 68.2 a 68.5 restan 500,00 euros a la
cuota íntegra autonómica, porque el otro 50 por ciento lo resta el art. 67.1.b) a la cuota íntegra
estatal en `State_deductions.StateNetTaxLiability` (W1-16). El módulo no consume esa salida ni le pasa
la suya.

## 1. Art. 77.1 — estructura y reparto del 50 por ciento

```catala
#[test]
declaration scope Test_W2CT13_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $2,125.00
  assertion result.regional_savings_gross_tax = $0.00
  # 2.125,00 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $1,325.00
```

## 2. Art. 77.1.a) — medio céntimo

```catala
#[test]
declaration scope Test_W2CT13_Coder_Medio_Centimo_Art_77_1_a:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005 → 0,01, no 0,00; 950,00 − 0,01.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $949.99

#[test]
declaration scope Test_W2CT13_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 5 céntimos de deducción: 0,05 × 50 % = 0,025 → 0,03, ni 0,02 (redondeo al par) ni 0,05.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.05
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $949.97
```

## 3. Art. 77.2 — la frontera del suelo en `$0`

```catala
#[test]
declaration scope Test_W2CT13_Coder_Suelo_Cero_Art_77_2:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Suelo_Cero_Art_77_2:
  # 950,00 − 950,00 (la mitad de 1.900,00) − 0,00 = 0,00 exacto: la excepción del apartado 2 no
  # actúa y la cuota líquida es cero por la regla del apartado 1.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,900.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CT13_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 950,00 − 949,99 (la mitad de 1.899,98) = 0,01: el punto superior de la frontera queda fuera de
  # la excepción.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,899.98
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2CT13_Coder_Suelo_Cero_Por_Debajo:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Suelo_Cero_Por_Debajo:
  # 950,00 − 950,01 (la mitad de 1.900,02) = −0,01: el único punto en que la excepción del
  # apartado 2 actúa y la cuota líquida vuelve a cero.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,900.02
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

## 4. Art. 77.1.b) — la lista de deducciones autonómicas

```catala
#[test]
declaration scope Test_W2CT13_Coder_Deducciones_Autonomicas_Varias:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Deducciones_Autonomicas_Varias:
  # 2.125,00 − 500,00 − (300,00 + 200,00).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00; $200.00]
  assertion result.regional_net_tax_liability = $1,125.00

#[test]
declaration scope Test_W2CT13_Coder_Deduccion_Autonomica_Negativa:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Deduccion_Autonomica_Negativa:
  # Una deducción negativa no resta de las demás ni sube la cuota: se acota en 0 y la cuota líquida
  # es 2.125,00 − 500,00 − 0,00 (ADR 003 §4.1).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [-$250.00]
  assertion result.regional_net_tax_liability = $1,625.00

#[test]
declaration scope Test_W2CT13_Coder_Agregado_Art_68_Negativo:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Agregado_Art_68_Negativo:
  # Un agregado negativo del art. 68 no aumenta la cuota: la mitad se acota en 0 y la cuota líquida
  # es 2.125,00 − 0,00 − 300,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_net_tax_liability = $1,825.00
```

## 5. Arts. 56.3 y 73 — el ajuste del mínimo y la cuota íntegra de cada base

```catala
#[test]
declaration scope Test_W2CT13_Coder_Ajuste_Minimo_Positivo_Art_56_3:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Ajuste_Minimo_Positivo_Art_56_3:
  # Mínimo autonómico 6.000,00 frente al estatal 5.550,00: el ajuste es +450,00. La cuota de la
  # base general es 3.655,00 − 570,00, y la líquida, 3.085,00 − 500,00 − 300,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = $450.00
  assertion result.regional_general_gross_tax = $3,085.00
  assertion result.regional_net_tax_liability = $2,285.00

#[test]
declaration scope Test_W2CT13_Coder_Ajuste_Minimo_Negativo_Art_56_3:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Ajuste_Minimo_Negativo_Art_56_3:
  # Mínimo autonómico 5.000,00 frente al estatal 5.790,00: el ajuste es −790,00 y conserva el
  # signo, porque el art. 56.3 admite el aumento y la disminución. La cuota de la base general es
  # 3.655,00 − 475,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = -$790.00
  assertion result.regional_general_gross_tax = $3,180.00
  assertion result.regional_net_tax_liability = $2,380.00

#[test]
declaration scope Test_W2CT13_Coder_Base_Del_Ahorro_Con_Minimo:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Base_Del_Ahorro_Con_Minimo:
  # Sin base liquidable general, el mínimo íntegro pasa al ahorro (art. 56.2, párrafo tercero) y la
  # cuota sale entera de la escala del ahorro: 990,00 − 527,25.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_net_tax_liability = $462.75

#[test]
declaration scope Test_W2CT13_Coder_Base_Liquidable_Negativa:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Base_Liquidable_Negativa:
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF) no se grava: la cuota íntegra es
  # 0,00 y la cuota líquida, 0,00 − 500,00 − 300,00, la recorta el suelo del art. 77.2.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CT13_Coder_Anualidades_Art_75:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Anualidades_Art_75:
  # Anualidades de 3.000,00 con hijos sin derecho al mínimo por descendientes: la escala del
  # art. 75 da 285,00 + 1.750,00 − 188,10 = 1.846,90 y la líquida, 1.846,90 − 500,00 − 300,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $3,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $1,846.90
  assertion result.regional_net_tax_liability = $1,046.90

#[test]
declaration scope Test_W2CT13_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_W2CT13_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  # Con derecho de los hijos al mínimo por descendientes no hay especialidad del art. 75: la cuota
  # íntegra general vuelve a ser 2.125,00 aunque se satisfagan anualidades.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $3,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $2,125.00
  assertion result.regional_net_tax_liability = $1,325.00
```
