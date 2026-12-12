> Using BalearicIslands_tax_liability

# Tests (Coder) — W2-IB-15. Cuota íntegra y cuota líquida autonómica del IRPF: cierre de la comunidad

El módulo es un cierre de restas y sumas sobre importes que ya llegan redondeados, así que los casos
se agrupan por lo que cada uno fija: la estructura del art. 77.1 y el reparto del 50 por ciento entre
la cuota estatal y la autonómica, el medio céntimo del art. 77.1.a), la lista de deducciones
autonómicas en sus dos extremos, el suelo del art. 77.2, las entradas fuera de dominio y el ajuste del
art. 56.3.

Los importes esperados están calculados a mano desde la escala del art. 1 del Decreto Legislativo
1/2014 y el redondeo de `money` de `src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo:

- `escala_general(20.000,00) = 2.085,00`: 10.000,00 × 9 % = 900,00, más 8.000,00 × 11,25 % = 900,00,
  más 2.000,00 × 14,25 % = 285,00.
- `escala_general(6.815,00) = 613,35` y `escala_general(5.550,00) = 499,50` (los dos × 9 %), que son
  las cuotas del mínimo autonómico que el art. 74.1.2.º resta a la cuota de la base.
- `escala_general(3.000,00) = 270,00`, `escala_general(17.000,00) = 900,00 + 7.000,00 × 11,25 % =
  1.687,50` y `escala_general(1.980,00) = 178,20`, las tres que fija la especialidad del art. 75.
- La escala del ahorro del art. 76 sobre 10.000,00 da `6.000,00 × 9,5 % + 4.000,00 × 10,5 % =
  570,00 + 420,00 = 990,00`.
- Con el mínimo autonómico a cero la cuota íntegra general de una base de 20.000,00 es 2.085,00, que
  es la cuota sobre la que se prueban todas las restas del art. 77.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0` exacto —la cuota líquida queda en
cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por debajo
(`−$0,01`), que es el único punto en que la excepción del apartado 2 actúa. El punto inferior de la
frontera no es una cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta. La
frontera inferior no se evalúa en `−$0,01` como importe de entrada porque una base liquidable no puede
ser negativa (arts. 50.1 y 50.2 LIRPF).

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
declaration scope Test_W2IB15_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $2,085.00
  assertion result.regional_savings_gross_tax = $990.00
  # 2.085,00 + 990,00 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $2,275.00
```

## 2. Art. 77.1.a) — medio céntimo

```catala
#[test]
declaration scope Test_W2IB15_Coder_Medio_Centimo_Art_77_1_a:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005 → 0,01, no 0,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,084.99

#[test]
declaration scope Test_W2IB15_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 5 céntimos de deducción: 0,05 × 50 % = 0,025 → 0,03, ni 0,02 (redondeo al par) ni 0,05.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.05
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,084.97
```

## 3. Art. 77.2 — la frontera del suelo en `$0`

```catala
#[test]
declaration scope Test_W2IB15_Coder_Suelo_Cero_Art_77_2:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Suelo_Cero_Art_77_2:
  # 2.085,00 − 2.000,00 (la mitad de 4.000,00) − 85,00 = 0,00 exacto: la excepción del apartado 2
  # no actúa y la cuota líquida es cero por la regla del apartado 1.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,000.00
  definition result.regional_deductions equals [$85.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2IB15_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 4.000,00 − 0,02: la mitad es 1.999,99 y quedan 0,01 de cuota líquida.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $3,999.98
  definition result.regional_deductions equals [$85.00]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2IB15_Coder_Suelo_Cero_Por_Debajo:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Suelo_Cero_Por_Debajo:
  # 4.000,00 + 0,02: la mitad es 2.000,01 y el resultado previo, −0,01, es el único punto en que
  # el apartado 2 actúa sobre la regla del apartado 1.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,000.02
  definition result.regional_deductions equals [$85.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 4. Art. 77.1.b) — lista vacía y lista de un solo importe

```catala
#[test]
declaration scope Test_W2IB15_Coder_Lista_Vacia:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Lista_Vacia:
  # Sin deducciones autonómicas la cuota líquida es 2.085,00 − 500,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,585.00

#[test]
declaration scope Test_W2IB15_Coder_Lista_De_Un_Solo_Importe:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Lista_De_Un_Solo_Importe:
  # Un único sumando del art. 77.1.b): 2.085,00 − 0,00 − 1.000,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,000.00]
  assertion result.regional_net_tax_liability = $1,085.00
```

## 5. Entradas negativas — ninguna deducción sube la cuota

```catala
#[test]
declaration scope Test_W2IB15_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  # Un agregado de −1.000,00 acotado en $0 no aumenta la cuota: 2.085,00 − 0,00 − 300,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_net_tax_liability = $1,785.00

#[test]
declaration scope Test_W2IB15_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  # Una lista de 300,00 y −100,00 resta 300,00 y no 200,00: cada sumando se acota por separado.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00; -$100.00]
  assertion result.regional_net_tax_liability = $1,285.00

#[test]
declaration scope Test_W2IB15_Coder_Base_Liquidable_Negativa:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Base_Liquidable_Negativa:
  # Base general de −1.000,00 (arts. 48.a y 50.3 LIRPF): la escala no grava nada y el suelo del
  # art. 77.2 deja la cuota líquida en cero.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

## 6. Art. 56.3 — el ajuste del mínimo, en los dos sentidos

```catala
#[test]
declaration scope Test_W2IB15_Coder_Ajuste_Positivo_Art_56_3:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Ajuste_Positivo_Art_56_3:
  # Caso de control de `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §4: mínimo autonómico de
  # 6.815,00 (art. 2 del Decreto Legislativo 1/2014) frente a 6.700,00 estatales, +115,00. La cuota
  # íntegra general es 2.085,00 − 613,35 y la líquida, 1.471,65 − 500,00 − 300,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = $115.00
  assertion result.regional_general_gross_tax = $1,471.65
  assertion result.regional_net_tax_liability = $671.65

#[test]
declaration scope Test_W2IB15_Coder_Ajuste_Negativo_Art_56_3:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Ajuste_Negativo_Art_56_3:
  # El mismo par de importes al revés: −1.265,00. La cuota íntegra general es 2.085,00 − 499,50.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $6,815.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = -$1,265.00
  assertion result.regional_general_gross_tax = $1,585.50
  assertion result.regional_net_tax_liability = $785.50
```

## 7. Art. 73 — el encadenado con la escala autonómica

```catala
#[test]
declaration scope Test_W2IB15_Coder_Base_Del_Ahorro:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Base_Del_Ahorro:
  # Sin base liquidable general, la cuota sale entera de la escala del ahorro:
  # 990,00 − 500,00 − 300,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $190.00

#[test]
declaration scope Test_W2IB15_Coder_Anualidades_Art_75:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Anualidades_Art_75:
  # Anualidades de 3.000,00 con hijos sin derecho al mínimo por descendientes: la escala del
  # art. 75 da 270,00 + 1.687,50 − 178,20 = 1.779,30 y la líquida, 1.779,30 − 500,00 − 300,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $3,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $1,779.30
  assertion result.regional_net_tax_liability = $979.30

#[test]
declaration scope Test_W2IB15_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_W2IB15_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  # Con derecho de los hijos al mínimo por descendientes no hay especialidad del art. 75: la
  # cuota íntegra general vuelve a ser 2.085,00 aunque se satisfagan anualidades.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $3,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $2,085.00
  assertion result.regional_net_tax_liability = $1,285.00
```
