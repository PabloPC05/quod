> Using CastileLaMancha_tax_liability

# Tests (Coder) — W2-CM-14. Ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77

Los dos artículos del ticket son restas y sumas sobre importes que ya llegan redondeados, así que
los casos se agrupan por lo que cada uno fija: la estructura del art. 77.1 y el reparto del 50 por
ciento entre la cuota estatal y la autonómica, el medio céntimo del art. 77.1.a), la lista de
deducciones autonómicas en sus dos extremos, el suelo del art. 77.2, los sumandos negativos, la base
liquidable general negativa y el ajuste del art. 56.3.

Los importes esperados están calculados a mano desde la escala del art. 13 bis de la Ley 8/2013, la
escala del ahorro del art. 76 LIRPF y el redondeo de `money` de `src/core/fiscal_types.catala_en.md`
§4, sin ejecutar el módulo:

- `escala_general(12.450,00) = 1.182,75`: es el cierre de la columna «Cuota íntegra» del primer
  tramo de la tabla del art. 13 bis (12.450,00 × 9,50 %).
- `escala_general(20.200,00) = 2.112,75`: 12.450,00 × 9,50 % = 1.182,75 más 7.750,00 × 12,00 % =
  930,00.
- `escala_general(5.550,00) = 527,25` y `escala_general(6.700,00) = 636,50`, que es la cuota de la
  escala sobre la parte de la base correspondiente al mínimo del art. 74.1.2.º LIRPF.
- La escala del ahorro del art. 76 sobre `6.000,00` da `6.000,00 × 9,50 % = 570,00`.
- Con el mínimo a cero, la cuota íntegra general de una base de `12.450,00` es `1.182,75` y la del
  ahorro de una base de `6.000,00` es `570,00`; su suma del art. 73 es `1.752,75` y es la cuota sobre
  la que se prueban todas las restas del art. 77.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida queda
en cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por
debajo (`−$0,01`), que es el único punto en que la excepción del apartado 2 actúa. El punto inferior
de la frontera no es una cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta.

**Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0,01` —al céntimo más
próximo, alejándose de cero—, de modo que una deducción de un céntimo minora la cuota en un céntimo y
no en cero; `0,03 × 50 % = 0,015` da `$0,02` y no `$0,01`.

**Clases de entrada del ticket.** `empty_and_singleton_list`: `regional_deductions` se prueba vacía
y con un solo importe. `negative_money`: el agregado del art. 68.2 a 68.5, la deducción autonómica y
la base liquidable general se prueban negativos.

**Reparto del 50 por ciento.** El test de estructura fija que la minoración es la mitad del agregado
y no el agregado entero: 1.000,00 euros de deducciones del art. 68.2 a 68.5 restan 500,00 euros a la
cuota íntegra autonómica, porque el otro 50 por ciento lo resta el art. 67.1.b) a la cuota íntegra
estatal en `State_deductions.StateNetTaxLiability` (W1-16). El módulo no consume esa salida ni le
pasa la suya.

## 1. Art. 77.1 — estructura y reparto del 50 por ciento

```catala
#[test]
declaration scope Test_W2CM14_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  # Art. 56.3: la Ley 8/2013 no aprueba importes propios del mínimo, así que las dos entradas son
  # iguales y el ajuste es $0.
  assertion result.regional_allowance_adjustment = $0.00
  # Art. 73: 12.450,00 al 9,50 % y 6.000,00 al 9,50 %.
  assertion result.regional_general_gross_tax = $1,182.75
  assertion result.regional_savings_gross_tax = $570.00
  # Art. 77.1: 1.752,75 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $952.75
```

## 2. Art. 77.1.a) — medio céntimo

```catala
#[test]
declaration scope Test_W2CM14_Coder_Medio_Centimo_Art_77_1_a:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005 → 0,01, no 0,00.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,752.74
```

```catala
#[test]
declaration scope Test_W2CM14_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 3 céntimos de deducción: 0,03 × 50 % = 0,015 → 0,02, no 0,01.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,752.73
```

## 3. Art. 77.1.b) — los dos extremos de la lista de deducciones autonómicas

```catala
#[test]
declaration scope Test_W2CM14_Coder_Lista_Vacia_Deducciones_Autonomicas:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Lista_Vacia_Deducciones_Autonomicas:
  # Sin deducciones autonómicas la cuota líquida solo resta la mitad del art. 68.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  # 1.752,75 − 500,00 − 0,00.
  assertion result.regional_net_tax_liability = $1,252.75
```

```catala
#[test]
declaration scope Test_W2CM14_Coder_Lista_Un_Solo_Elemento:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Lista_Un_Solo_Elemento:
  # Una sola deducción autonómica: el importe del art. 77.1.b) es su importe.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$1,000.00]
  # 1.752,75 − 500,00 − 1.000,00.
  assertion result.regional_net_tax_liability = $252.75
```

## 4. Art. 77.2 — frontera del suelo de `$0`

```catala
#[test]
declaration scope Test_W2CM14_Coder_Suelo_Cero_Art_77_2:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Suelo_Cero_Art_77_2:
  # 2.365,50 × 50 % = 1.182,75, exactamente la cuota íntegra: el apartado 2 no cambia el importe.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,365.50
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W2CM14_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 2.365,48 × 50 % = 1.182,74: la cuota líquida queda un céntimo por encima del suelo.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,365.48
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.01
```

```catala
#[test]
declaration scope Test_W2CM14_Coder_Suelo_Cero_Por_Debajo:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Suelo_Cero_Por_Debajo:
  # 2.365,52 × 50 % = 1.182,76: el resultado del apartado 1 sería −0,01 y el apartado 2 lo lleva a $0.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,365.52
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Sumandos negativos — una deducción fuera de dominio no sube la cuota

```catala
#[test]
declaration scope Test_W2CM14_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  # Un agregado del art. 68.2 a 68.5 negativo se acota en $0 antes del 50 %: no resta (ADR 003 §4.1).
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,752.75
```

```catala
#[test]
declaration scope Test_W2CM14_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  # Cada sumando de la lista se acota en $0 por separado: una deducción negativa no reduce las demás
  # ni aumenta la cuota líquida (ADR 003 §4.1).
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [-$500.00]
  # 1.752,75 − 500,00 − 0,00.
  assertion result.regional_net_tax_liability = $1,252.75
```

## 6. Base liquidable general negativa

```catala
#[test]
declaration scope Test_W2CM14_Coder_Base_General_Negativa:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: una base general negativa equivale a no tener base liquidable general;
  # la escala no grava por debajo de $0 y el mínimo pasa íntegro al ahorro (ADR 003 §4.1).
  definition result.general_taxable_base equals -$3,000.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_net_tax_liability = $570.00
```

## 7. Art. 56.3 — ajuste del mínimo

```catala
#[test]
declaration scope Test_W2CM14_Coder_Ajuste_Minimo_Art_56_3_Cero:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Ajuste_Minimo_Art_56_3_Cero:
  # El caso de Castilla-La Mancha: la Ley 8/2013 no aprueba importes propios, las dos entradas son
  # el mismo mínimo estatal y el ajuste del art. 56.3 es $0. La cuota general lo prueba con el mínimo
  # dentro de la base: 1.182,75 − 5.550,00 × 9,50 % = 1.182,75 − 527,25.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $655.50
  assertion result.regional_net_tax_liability = $655.50
```

```catala
#[test]
declaration scope Test_W2CM14_Coder_Ajuste_Positivo_Art_56_3:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Ajuste_Positivo_Art_56_3:
  # Art. 56.3: el mínimo autonómico «incrementado» sobre el estatal. 6.700,00 − 5.550,00 = 1.150,00.
  # La cuota general usa el mínimo autonómico: 1.182,75 − 6.700,00 × 9,50 % = 1.182,75 − 636,50.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,700.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $1,150.00
  assertion result.regional_general_gross_tax = $546.25
```

```catala
#[test]
declaration scope Test_W2CM14_Coder_Ajuste_Negativo_Art_56_3:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Ajuste_Negativo_Art_56_3:
  # Art. 56.3: el mínimo autonómico «disminuido» respecto del estatal. 5.550,00 − 6.700,00 =
  # −1.150,00. El ajuste conserva el signo (ADR 003 §4.1).
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$1,150.00
  assertion result.regional_general_gross_tax = $655.50
```

## 8. Art. 73 — la cuota íntegra es la suma de las dos cuotas

```catala
#[test]
declaration scope Test_W2CM14_Coder_Art_73_Suma_De_Las_Dos_Cuotas:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_W2CM14_Coder_Art_73_Suma_De_Las_Dos_Cuotas:
  # La cuota líquida sin deducciones publica la suma del art. 73: 2.112,75 (base general en el
  # cierre del segundo tramo del art. 13 bis) + 570,00 (base del ahorro al 9,50 %).
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,112.75
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_net_tax_liability = $2,682.75
```
