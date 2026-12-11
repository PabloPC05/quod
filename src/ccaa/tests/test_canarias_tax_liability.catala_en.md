> Using Canarias_tax_liability

# Tests (Coder) — W2-CA-18. Cuota líquida autonómica y modulación del mínimo personal y familiar

El módulo es un cierre de restas y sumas sobre importes que ya llegan redondeados —la escala del
art. 18 bis, el 15 por 100 del art. 14 quater y el tope del art. 18.1 los aplican sus módulos—, así
que los casos se agrupan por lo que cada uno fija: la estructura del art. 77.1 y el reparto del 50 por
ciento entre la cuota estatal y la autonómica, el medio céntimo del art. 77.1.a), la frontera de los
dos límites del capítulo, el suelo del art. 77.2, las dos listas en sus extremos, las entradas
negativas, el divisor cero y el ajuste del art. 56.3.

Los importes esperados están calculados a mano desde la escala del art. 18 bis del Decreto Legislativo
1/2009, la del art. 76 LIRPF y el redondeo de `money` de `src/core/fiscal_types.catala_en.md` §4, sin
ejecutar el módulo:

- `escala_general(10.000,00) = 900,00`: 10.000,00 × 9,00 %.
- `escala_general(20.000,00) = 1.970,75`: 1.889,83 de la columna «Cuota íntegra» del tercer tramo
  más 578,00 × 14,00 % = 80,92.
- `escala_general(17.000,00) = 1.611,30`: 1.237,32 y 3.252,00 × 11,50 % = 373,98.
- `escala_general(5.606,00) = 504,54` y `escala_general(5.550,00) = 499,50` (9,00 %), las cuotas del
  mínimo autonómico que el art. 74.1.2.º resta a la cuota de la base; `escala_general(3.000,00) =
  270,00` y `escala_general(1.980,00) = 178,20`, las dos que fija la especialidad del art. 75.
- La escala del ahorro del art. 76 sobre 10.000,00 da `6.000,00 × 9,50 % + 4.000,00 × 10,50 % =
  570,00 + 420,00 = 990,00`.
- Con el mínimo autonómico a cero la cuota íntegra general de una base de 10.000,00 es 900,00, que es
  la cuota sobre la que se prueban todas las restas del art. 77.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida queda en
cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por debajo
(`−$0,01`), que es el único punto en que la excepción del apartado 2 actúa. El punto inferior de la
frontera no es una cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta.

**Frontera del 15 por 100 del art. 14 quater.** Con la cuota íntegra autonómica de 900,00 el límite
conjunto son 135,00 euros: el bloque de la vivienda se prueba en 134,99 (sin recorte), 135,00 (en el
límite, sin recorte) y 135,01 (un céntimo por encima, recortado a 135,00).

**Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0,01` —al céntimo más
próximo, alejándose de cero—, de modo que una deducción de un céntimo minora la cuota en un céntimo y
no en cero; `0,05 × 50 % = 0,025` da `$0,03` y no `$0,02`, que es lo que distinguiría un redondeo al
par.

**Clases de entrada del ticket.** `empty_and_singleton_list`: las dos listas de deducciones se prueban
vacías y con un solo importe. `negative_money`: el agregado del art. 68, la deducción autonómica y la
base liquidable general se prueban negativos. `zero_divisor`: la base liquidable general se prueba en
`$0,00` y en `$0,01`, los dos extremos del divisor del reparto del art. 56.2.

**Reparto del 50 por ciento.** El test de estructura fija que la minoración es la mitad del agregado y
no el agregado entero: 1.000,00 euros de deducciones del art. 68.2 a 68.5 restan 500,00 euros a la
cuota íntegra autonómica, porque el otro 50 por ciento lo resta el art. 67.1.b) a la cuota íntegra
estatal en `State_deductions.StateNetTaxLiability` (W1-16). El módulo no consume esa salida ni le pasa
la suya.

## 1. Art. 77.1 — estructura y reparto del 50 por ciento

```catala
#[test]
declaration scope Test_W2CA18_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $900.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $900.00
  # 900,00 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $100.00
```

## 2. Art. 18.1 y art. 77.1.a) — el 50 por ciento del art. 68 queda fuera del tope del capítulo

```catala
#[test]
declaration scope Test_W2CA18_Coder_Mitad_Art_68_Fuera_Del_Tope_Art_18_1:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Mitad_Art_68_Fuera_Del_Tope_Art_18_1:
  # La mitad de 2.000,00 son 1.000,00 y supera la cuota íntegra de 900,00: el art. 18.1 no la recorta
  # —limita las deducciones del capítulo canario, no las estatales— y la acota el art. 77.2.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_gross_tax = $900.00
  assertion result.regional_net_tax_liability = $0.00
```

## 3. Art. 77.1.a) — medio céntimo

```catala
#[test]
declaration scope Test_W2CA18_Coder_Medio_Centimo_Art_77_1_a:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005 → 0,01, no 0,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $899.99

#[test]
declaration scope Test_W2CA18_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 5 céntimos de deducción: 0,05 × 50 % = 0,025 → 0,03, ni 0,02 (redondeo al par) ni 0,05.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.05
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $899.97
```

## 4. Art. 77.2 — la frontera del suelo en `$0`

```catala
#[test]
declaration scope Test_W2CA18_Coder_Suelo_Cero_Art_77_2:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Suelo_Cero_Art_77_2:
  # 900,00 − 500,00 (la mitad de 1.000,00) − 400,00 = 0,00 exacto: la excepción del apartado 2 no
  # actúa y la cuota líquida es cero por la regla del apartado 1.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$400.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CA18_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 1.000,00 − 0,02: la mitad es 499,99 y quedan 0,01 de cuota líquida.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $999.98
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$400.00]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2CA18_Coder_Suelo_Cero_Por_Debajo:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Suelo_Cero_Por_Debajo:
  # 1.000,00 + 0,02: la mitad es 500,01 y el resultado previo, −0,01, es el único punto en que el
  # apartado 2 actúa sobre la regla del apartado 1.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.02
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$400.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Art. 14 quater — la frontera del 15 por 100 sobre la vivienda

```catala
#[test]
declaration scope Test_W2CA18_Coder_Limite_15_Por_Ciento_Por_Debajo:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Limite_15_Por_Ciento_Por_Debajo:
  # Cuota íntegra 900,00 y límite conjunto 135,00: con 134,99 el bloque se aplica íntegro.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$134.99]
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $765.01

#[test]
declaration scope Test_W2CA18_Coder_Limite_15_Por_Ciento_Exacto:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Limite_15_Por_Ciento_Exacto:
  # 135,00 es exactamente el 15 % de 900,00: no hay recorte y la cuota líquida es 900,00 − 135,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$135.00]
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $765.00

#[test]
declaration scope Test_W2CA18_Coder_Limite_15_Por_Ciento_Por_Encima:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Limite_15_Por_Ciento_Por_Encima:
  # 135,01 supera el límite en un céntimo: el recorte a prorrata del ADR 006 §4 deja exactamente
  # 135,00 aplicados y la cuota líquida vuelve a 765,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$135.01]
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $765.00
```

## 6. Art. 18.1 — el tope de la cuota íntegra sobre la lista del capítulo

```catala
#[test]
declaration scope Test_W2CA18_Coder_Tope_Art_18_1_Suma_Exacta:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Tope_Art_18_1_Suma_Exacta:
  # 900,00 de deducción con una cuota íntegra de 900,00: cabe entera y la cuota líquida es 0,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$900.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CA18_Coder_Tope_Art_18_1_Un_Centimo_Por_Debajo:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Tope_Art_18_1_Un_Centimo_Por_Debajo:
  # 899,99 no llega al tope: queda 0,01 de cuota líquida.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$899.99]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2CA18_Coder_Tope_Art_18_1_Un_Centimo_Por_Encima:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Tope_Art_18_1_Un_Centimo_Por_Encima:
  # 900,01 supera el tope en un céntimo: el art. 18.1 aplica 900,00 y no el céntimo de más.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$900.01]
  assertion result.regional_net_tax_liability = $0.00
```

## 7. Art. 77.1.b) — las dos listas, vacías y con un solo importe

```catala
#[test]
declaration scope Test_W2CA18_Coder_Listas_Vacias:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Listas_Vacias:
  # Sin deducciones del capítulo la cuota líquida es 900,00 − 500,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $400.00

#[test]
declaration scope Test_W2CA18_Coder_Lista_De_Un_Solo_Importe:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Lista_De_Un_Solo_Importe:
  # Un único sumando, del art. 14 quater: 900,00 − 500,00 − 120,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals [$120.00]
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $280.00

#[test]
declaration scope Test_W2CA18_Coder_Las_Dos_Listas_Se_Sumutan_En_El_Tope:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Las_Dos_Listas_Se_Sumutan_En_El_Tope:
  # El tope del art. 18.1 ve las dos listas juntas: 120,00 de la vivienda y 300,00 del resto suman
  # 420,00, así que la cuota líquida es 900,00 − 0,00 − 420,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$120.00]
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_net_tax_liability = $480.00
```

## 8. Entradas negativas — ninguna deducción sube la cuota

```catala
#[test]
declaration scope Test_W2CA18_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  # Un agregado del art. 68 de −1.001,00 acotado en $0 no aumenta la cuota: 900,00 − 0,00 − 300,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,001.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_net_tax_liability = $600.00

#[test]
declaration scope Test_W2CA18_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  # Una lista de 300,00 y −100,00 resta 300,00 y no 200,00: el art. 18.1 acota cada sumando en $0
  # antes de sumar.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00; -$100.00]
  assertion result.regional_net_tax_liability = $600.00

#[test]
declaration scope Test_W2CA18_Coder_Base_Liquidable_Negativa:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Base_Liquidable_Negativa:
  # Base general de −1.000,00 (arts. 48.a y 50.3 LIRPF): la escala no grava nada y el suelo del
  # art. 77.2 deja la cuota líquida en cero.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

## 9. Divisor cero — la base liquidable general en `$0` y en `$0,01`

```catala
#[test]
declaration scope Test_W2CA18_Coder_Base_Liquidable_Cero:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Base_Liquidable_Cero:
  # Sin base liquidable no hay cuota que minorar: el reparto del art. 56.2 y el tipo medio del
  # art. 74.2 dividen por cero y el módulo no los recalcula, solo publica la cuota cero.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CA18_Coder_Base_Liquidable_Un_Centimo:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Base_Liquidable_Un_Centimo:
  # Un céntimo de base general al 9,00 % son 0,0009 €: la escala redondea al céntimo y la cuota es
  # 0,00, así que el divisor ya no es cero pero la cuota no cambia.
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

## 10. Art. 73 — el encadenado con las dos escalas

```catala
#[test]
declaration scope Test_W2CA18_Coder_Base_Del_Ahorro:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Base_Del_Ahorro:
  # Sin base liquidable general la cuota sale entera de la escala del ahorro del art. 76:
  # 990,00 − 500,00 − 300,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $190.00

#[test]
declaration scope Test_W2CA18_Coder_Ambas_Bases:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Ambas_Bases:
  # Las dos cuotas del art. 73 se suman antes de minorar: 900,00 + 990,00 = 1.890,00 y la cuota
  # líquida es 1.890,00 − 500,00 − 300,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $900.00
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $1,890.00
  assertion result.regional_net_tax_liability = $1,090.00
```

## 11. Art. 56.3 — el ajuste del mínimo, en los dos sentidos

```catala
#[test]
declaration scope Test_W2CA18_Coder_Ajuste_Positivo_Art_56_3:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Ajuste_Positivo_Art_56_3:
  # Mínimo autonómico de 5.606,00 (art. 18 quater.Uno.a) frente a 5.550,00 estatal: +56,00. La cuota
  # íntegra general es 1.970,75 − 504,54 y la líquida, 1.466,21 − 500,00 − 300,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = $56.00
  assertion result.regional_general_gross_tax = $1,466.21
  assertion result.regional_net_tax_liability = $666.21

#[test]
declaration scope Test_W2CA18_Coder_Ajuste_Negativo_Art_56_3:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Ajuste_Negativo_Art_56_3:
  # El mismo par de importes al revés: −56,00. La cuota íntegra general es 1.970,75 − 499,50.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = -$56.00
  assertion result.regional_general_gross_tax = $1,471.25
  assertion result.regional_net_tax_liability = $671.25
```

## 12. Art. 75 — la especialidad de las anualidades por alimentos

```catala
#[test]
declaration scope Test_W2CA18_Coder_Anualidades_Art_75:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Anualidades_Art_75:
  # Anualidades de 3.000,00 con hijos sin derecho al mínimo por descendientes: la escala del art. 75
  # da 270,00 + 1.611,30 − 178,20 = 1.703,10 y la líquida, 1.703,10 − 500,00 − 300,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $3,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $1,703.10
  assertion result.regional_net_tax_liability = $903.10

#[test]
declaration scope Test_W2CA18_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_W2CA18_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  # Con derecho de los hijos al mínimo por descendientes no hay especialidad del art. 75: la cuota
  # íntegra general vuelve a ser 1.970,75 aunque se satisfagan anualidades.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $3,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $1,970.75
  assertion result.regional_net_tax_liability = $1,170.75
```
