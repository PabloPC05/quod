> Using Asturias_tax_liability

# Tests (Coder) — W2-AS-20. Ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77

El módulo es un cierre de restas y sumas sobre importes que el sub-*scope* de la escala ya devuelve al
céntimo, así que los casos se agrupan por lo que cada uno fija: la estructura del art. 77.1 y el
reparto del 50 por ciento entre la cuota estatal y la autonómica, el medio céntimo del art. 77.1.a), la
lista de deducciones autonómicas en sus dos extremos, el suelo del art. 77.2 y el ajuste del art. 56.3.

Los importes esperados están calculados a mano desde la escala del art. 2 del Decreto Legislativo
2/2014, cuyos tramos se aplican con `Fiscal_math.ProgressiveScale` —un redondeo por tramo y suma de los
productos ya redondeados, ADR 007 §5—, sin ejecutar el módulo:

- `escala_general(12.450,00) = 1.120,50` (9,00 %).
- `escala_general(17.707,20) = 1.120,50 + 5.257,20 × 12,00 % = 1.120,50 + 630,86 = 1.751,36`.
- `escala_general(20.000,00) = 1.751,36 + 2.292,80 × 14,00 % = 1.751,36 + 320,99 = 2.072,35`. La columna
  del BOE daría 2.072,36 con el acumulado exacto: el ADR 007 §5 fija la suma de los productos ya
  redondeados y esa es la cifra que se espera aquí.
- `escala_general(70.000,00) = 1.120,50 + 630,86 + 2.142,00 + 3.916,80 + 3.567,45 = 11.377,61`, frente a
  los 11.377,62 de la columna publicada, por la misma razón.
- `escala_general(6.105,00) = 549,45` y `escala_general(1.980,00) = 178,20`, las dos del tramo del
  9,00 %: son la cuota del mínimo autonómico que el art. 74.1.2.º resta a la cuota de la base y la del
  mínimo incrementado del art. 75.
- `escala_general(5.000,00) = 450,00` y `escala_general(15.000,00) = 1.120,50 + 2.550,00 × 12,00 % =
  1.120,50 + 306,00 = 1.426,50`, las dos de la especialidad del art. 75.
- La escala del ahorro del art. 76 sobre 10.000,00 da `6.000,00 × 9,50 % + 4.000,00 × 10,50 % = 570,00 +
  420,00 = 990,00`.

**Frontera del 50 por ciento del art. 77.1.a).** El porcentaje se fija con tres casos en los que la
mitad del agregado del art. 68.2 a 68.5 vale 999,99, 1.000,00 y 1.000,01 euros: los tres sobre la misma
cuota íntegra de 11.377,61, de modo que cada céntimo de la mitad se ve en la cuota líquida. El umbral
del backlog es un porcentaje y no un importe, así que su frontera se prueba sobre la mitad que produce.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida queda en
cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por debajo
(`−$0,01`), que es el único punto en que la excepción del apartado 2 actúa. El punto inferior de la
frontera no es una cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta.

**Medio céntimo del art. 77.1.a).** La mitad de un agregado impar de céntimos se arrastra en `decimal`
hasta el único redondeo de la cuota líquida, de modo que `0,01 × 50 % = 0,005` **no** minora la cuota
(11.377,61 − 0,005 = 11.377,605 → 11.377,61) y `0,03 × 50 % = 0,015` la minora un céntimo (11.377,595 →
11.377,60). Es la frontera que distingue esta cadena de la que redondea la mitad en `money` (ADR 004
§9).

**Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, una deducción autonómica y
la base liquidable general se prueban negativos. `zero_divisor`: la base liquidable general y la del
ahorro se prueban a cero. `empty_and_singleton_list`: `regional_deductions` se prueba vacía y con un
solo importe.

**Reparto del 50 por ciento.** El caso de estructura fija que la minoración es la mitad del agregado y
no el agregado entero: 1.000,00 euros de deducciones del art. 68.2 a 68.5 restan 500,00 euros a la cuota
íntegra autonómica, porque el otro 50 por ciento lo resta el art. 67.1.b) a la cuota íntegra estatal en
`State_deductions.StateNetTaxLiability` (W1-16). El módulo no consume esa salida ni le pasa la suya.

## 1. Art. 77.1 — estructura y reparto del 50 por ciento

```catala
#[test]
declaration scope Test_W2AS20_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $2,072.35
  assertion result.regional_savings_gross_tax = $0.00
  # 2.072,35 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $1,272.35
```

## 2. Art. 77.1.a) — la frontera del 50 por ciento

```catala
#[test]
declaration scope Test_W2AS20_Coder_Cincuenta_Por_Ciento_Menos_Un_Centimo:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Cincuenta_Por_Ciento_Menos_Un_Centimo:
  # 1.999,98 × 50 % = 999,99: 11.377,61 − 999,99.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,999.98
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $11,377.61
  assertion result.regional_net_tax_liability = $10,377.62

#[test]
declaration scope Test_W2AS20_Coder_Cincuenta_Por_Ciento_Exacto:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Cincuenta_Por_Ciento_Exacto:
  # 2.000,00 × 50 % = 1.000,00: 11.377,61 − 1.000,00.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $10,377.61

#[test]
declaration scope Test_W2AS20_Coder_Cincuenta_Por_Ciento_Mas_Un_Centimo:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Cincuenta_Por_Ciento_Mas_Un_Centimo:
  # 2.000,02 × 50 % = 1.000,01: 11.377,61 − 1.000,01.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,000.02
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $10,377.60
```

## 3. Art. 77.1.a) — el medio céntimo se absorbe en el único redondeo

```catala
#[test]
declaration scope Test_W2AS20_Coder_Medio_Centimo_Art_77_1_a:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005, que no minora la cuota.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $11,377.61

#[test]
declaration scope Test_W2AS20_Coder_Medio_Centimo_Un_Centimo_Art_77_1_a:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Medio_Centimo_Un_Centimo_Art_77_1_a:
  # 3 céntimos de deducción: 0,03 × 50 % = 0,015 → 11.377,595 → 11.377,60.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $11,377.60
```

## 4. Art. 77.2 — la frontera del suelo en `$0`

```catala
#[test]
declaration scope Test_W2AS20_Coder_Suelo_Cero_Art_77_2:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Suelo_Cero_Art_77_2:
  # 11.377,61 − 10.000,00 (la mitad de 20.000,00) − 1.377,61 = 0,00 exacto: la excepción
  # del apartado 2 no actúa y la cuota líquida es cero por la regla del apartado 1.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $20,000.00
  definition result.regional_deductions equals [$1,377.61]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2AS20_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 11.377,61 − 10.000,00 − 1.377,60 = 0,01: queda un céntimo de cuota líquida.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $20,000.00
  definition result.regional_deductions equals [$1,377.60]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2AS20_Coder_Suelo_Cero_Por_Debajo:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Suelo_Cero_Por_Debajo:
  # 11.377,61 − 10.000,00 − 1.377,62 = −0,01: actúa la excepción del apartado 2.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $20,000.00
  definition result.regional_deductions equals [$1,377.62]
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Art. 56.3 — el ajuste del mínimo personal y familiar

```catala
#[test]
declaration scope Test_W2AS20_Coder_Ajuste_Minimo_Art_56_3:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Ajuste_Minimo_Art_56_3:
  # Mínimo autonómico del contribuyente 6.105,00 frente a los 5.550,00 estatales: el ajuste es
  # 555,00. La cuota de la base general es 11.377,61 − 549,45 (la escala sobre el mínimo).
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $555.00
  assertion result.regional_general_gross_tax = $10,828.16
  assertion result.regional_net_tax_liability = $10,828.16

#[test]
declaration scope Test_W2AS20_Coder_Ajuste_Minimo_Negativo_Art_56_3:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Ajuste_Minimo_Negativo_Art_56_3:
  # El art. 56.3 dice «incrementados o disminuidos»: con el mínimo estatal por encima del
  # autonómico el ajuste es negativo y no se acota en $0.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $6,500.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$395.00
  # 2.072,35 − 549,45.
  assertion result.regional_general_gross_tax = $1,522.90
  assertion result.regional_net_tax_liability = $1,522.90
```

## 6. Clases de entrada: bases a cero y negativas, lista vacía y de un elemento

```catala
#[test]
declaration scope Test_W2AS20_Coder_Base_General_Cero:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Base_General_Cero:
  # Sin base liquidable general ni del ahorro no hay cuota que minorar.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2AS20_Coder_Base_Ahorro_Sin_General:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Base_Ahorro_Sin_General:
  # Art. 76: 6.000,00 × 9,50 % + 4.000,00 × 10,50 % = 990,00. La base general es cero, de
  # modo que el mínimo del art. 56.2 va entero al ahorro y aquí no hay mínimo que reste.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $990.00

#[test]
declaration scope Test_W2AS20_Coder_Base_General_Negativa:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Base_General_Negativa:
  # Una base liquidable general negativa no se grava y el suelo del art. 77.2 deja la cuota en
  # cero.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2AS20_Coder_Deducciones_Negativas_No_Suben_La_Cuota:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Deducciones_Negativas_No_Suben_La_Cuota:
  # ADR 003 §4.1: el agregado del art. 68 y la deducción negativa se acotan en $0, de modo que
  # solo resta la deducción positiva de 100,00: 11.377,61 − 0,00 − 100,00.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$500.00
  definition result.regional_deductions equals [-$300.00; $100.00]
  assertion result.regional_net_tax_liability = $11,277.61

#[test]
declaration scope Test_W2AS20_Coder_Lista_Vacia:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Lista_Vacia:
  # Sin deducciones autonómicas solo resta la mitad del art. 68: 11.377,61 − 500,00.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $10,877.61
```

## 7. Art. 75 — la especialidad de las anualidades por alimentos

```catala
#[test]
declaration scope Test_W2AS20_Coder_Base_Dos_Mil_Sin_Anualidades:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Base_Dos_Mil_Sin_Anualidades:
  # Regla general del art. 74.1: la escala sobre 20.000,00 da 2.072,35 con el cálculo por tramos
  # del ADR 007 §5 (la columna del BOE daría 2.072,36).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,072.35
  assertion result.regional_net_tax_liability = $2,072.35

#[test]
declaration scope Test_W2AS20_Coder_Anualidades_Art_75:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Anualidades_Art_75:
  # Art. 75: escala(5.000,00) + escala(15.000,00) − escala(1.980,00) = 450,00 + 1.426,50 −
  # 178,20 = 1.698,30.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,698.30
  assertion result.regional_net_tax_liability = $1,698.30

#[test]
declaration scope Test_W2AS20_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  # Art. 75: la especialidad exige que los hijos no tengan derecho al mínimo por descendientes.
  # Con derecho, la cuota vuelve a la regla general del art. 74.1: 2.072,35.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,072.35
```

## 8. Art. 73 — las dos cuotas íntegras se publican por separado

```catala
#[test]
declaration scope Test_W2AS20_Coder_Dos_Cuotas_Integras_Art_73:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_W2AS20_Coder_Dos_Cuotas_Integras_Art_73:
  # Art. 73: la cuota de la base general (escala del art. 2 sobre 20.000,00 = 2.072,35) y la de
  # la base del ahorro (escala del art. 76 sobre 10.000,00 = 990,00) se publican por separado
  # porque el art. 80.2 las necesita, y su suma es la cuota íntegra que el art. 77 disminuye.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$90.00]
  assertion result.regional_general_gross_tax = $2,072.35
  assertion result.regional_savings_gross_tax = $990.00
  # 2.072,35 + 990,00 − 500,00 − 90,00.
  assertion result.regional_net_tax_liability = $2,472.35
```
