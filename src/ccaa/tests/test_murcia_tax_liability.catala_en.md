> Using Murcia_tax_liability

# Tests (Coder) — W2-MU-18. Cuota íntegra y cuota líquida autonómicas de la Región de Murcia

El módulo es un cierre de restas y sumas sobre importes que ya llegan redondeados, así que los casos se
agrupan por lo que cada uno fija: la estructura del art. 77.1 y el reparto del 50 por ciento, el mínimo
del art. 56.3 —que en Murcia es el estatal, sin ajuste—, el reparto del mínimo entre las dos bases del
art. 56.2, la especialidad del art. 75, el suelo del art. 77.2 y los sumandos fuera de dominio.

Los importes esperados están calculados a mano desde la escala del art. 2 del Decreto Legislativo 1/2010
—9,50 % hasta 12.450; 11,20 % hasta 20.200; 13,30 % hasta 34.000; 17,90 % hasta 60.000; 22,50 % en
adelante— y desde la escala del ahorro del art. 66.1 LIRPF —9,50 % hasta 6.000; 10,50 % hasta 50.000—,
sin ejecutar el módulo:

- `escala_general(20.000,00) = 1.182,75 + 7.550,00 × 11,20 % = 1.182,75 + 845,60 = 2.028,35`.
- `escala_general(5.550,00) = 5.550,00 × 9,50 % = 527,25`, la cuota del mínimo del art. 74.1.2.º.
- `escala_general(3.000,00) = 285,00`, `escala_general(17.000,00) = 1.182,75 + 4.550,00 × 11,20 % =
  1.692,35` y `escala_general(1.980,00) = 188,10`, las tres que fija la especialidad del art. 75.
- La escala del ahorro sobre 10.000,00 da `6.000,00 × 9,50 % + 4.000,00 × 10,50 % = 570,00 + 420,00 =
  990,00`, y sobre los 2.550,00 del mínimo que no cabe en la base general `242,25`.
- Con el mínimo estatal a cero la cuota íntegra general de una base de 20.000,00 es 2.028,35, que es la
  cuota sobre la que se prueban todas las restas del art. 77.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida queda en
cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por debajo,
que es el único punto en que la excepción del apartado 2 actúa. El punto inferior de la frontera no es una
cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta.

**Medio céntimo del art. 77.1.a).** La mitad se arrastra en `decimal` y el único redondeo de la cadena es
la conversión final a `money`, de modo que un céntimo de deducción deja la cuota líquida donde está
(`2.028,345 → 2.028,35`) y tres céntimos ya la bajan uno (`2.028,335 → 2.028,34`).

**Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, las deducciones autonómicas y
la base liquidable general se prueban negativos. La lista `regional_deductions` se prueba además vacía
—en el caso del art. 56.3— y con un solo importe —en el de la estructura del art. 77.1—, que son los dos
extremos de su recorrido.

## 1. Art. 77.1 — estructura y reparto del 50 por ciento

```catala
#[test]
declaration scope Test_W2MU18_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_personal_and_family_allowance = $0.00
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $2,028.35
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,028.35
  # 2.028,35 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $1,228.35
```

## 2. Art. 56.3 — el mínimo murciano es el estatal y el ajuste es cero

```catala
#[test]
declaration scope Test_W2MU18_Coder_Minimo_Estatal_Sin_Ajuste_Art_56_3:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Minimo_Estatal_Sin_Ajuste_Art_56_3:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  # El mínimo autonómico que Murcia publica es el estatal, sin incremento ni disminución.
  assertion result.regional_personal_and_family_allowance = $5,550.00
  assertion result.regional_allowance_adjustment = $0.00
  # 2.028,35 − 527,25, la cuota de la escala sobre los 5.550,00 del mínimo (art. 74.1.2.º).
  assertion result.regional_gross_tax = $1,501.10
  assertion result.regional_net_tax_liability = $1,501.10
```

## 3. Art. 56.2 — el mínimo que no cabe en la base general pasa al ahorro

```catala
#[test]
declaration scope Test_W2MU18_Coder_Base_Ahorro_Con_Minimo_Repartido_Art_56_2:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Base_Ahorro_Con_Minimo_Repartido_Art_56_2:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  # El mínimo de la base general es toda la base (3.000,00), así que la escala de la base y la del
  # mínimo coinciden y la cuota general es cero.
  assertion result.regional_general_gross_tax = $0.00
  # 990,00 de la escala del ahorro sobre 10.000,00 menos 242,25 de la escala sobre los 2.550,00 del
  # mínimo que el art. 56.2 deja en la base del ahorro.
  assertion result.regional_savings_gross_tax = $747.75
  assertion result.regional_gross_tax = $747.75
  assertion result.regional_net_tax_liability = $747.75
```

## 4. Art. 75 — anualidades por alimentos encadenadas al sub-*scope* de la escala

```catala
#[test]
declaration scope Test_W2MU18_Coder_Anualidades_Art_75:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Anualidades_Art_75:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $3,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  # 285,00 (escala de las anualidades) + 1.692,35 (escala de los 17.000,00 restantes) − 188,10
  # (escala del mínimo incrementado en 1.980,00), frente a los 2.028,35 de la regla general del
  # art. 74.1.
  assertion result.regional_general_gross_tax = $1,789.25
  assertion result.regional_gross_tax = $1,789.25
  assertion result.regional_net_tax_liability = $1,789.25
```

```catala
#[test]
declaration scope Test_W2MU18_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $3,000.00
  # Con derecho de los hijos al mínimo por descendientes, el art. 75 no se aplica y rige la regla
  # general del art. 74.1: 2.028,35.
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,028.35
  assertion result.regional_net_tax_liability = $2,028.35
```

## 5. Art. 77.1.a) — el medio céntimo de la mitad

```catala
#[test]
declaration scope Test_W2MU18_Coder_Medio_Centimo_Art_77_1_a:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005, que en la cadena decimal deja la cuota en 2.028,345,
  # redondeada al céntimo más próximo y alejándose de cero: 2.028,35.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,028.35

#[test]
declaration scope Test_W2MU18_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 3 céntimos de deducción: 0,03 × 50 % = 0,015 → 2.028,335, que sí baja un céntimo: 2.028,34.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,028.34
```

## 6. Art. 77.2 — la frontera del suelo en `$0`

```catala
#[test]
declaration scope Test_W2MU18_Coder_Suelo_Cero_Art_77_2:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Suelo_Cero_Art_77_2:
  # 2.028,35 − 2.000,00 (la mitad de 4.000,00) − 28,35 = 0,00 exacto: la excepción del apartado 2
  # no actúa y la cuota líquida es cero por la regla del apartado 1.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,000.00
  definition result.regional_deductions equals [$28.35]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2MU18_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 2.028,35 − 2.000,00 − 28,34 = 0,01: por encima del suelo, la cuota líquida es la diferencia.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,000.00
  definition result.regional_deductions equals [$28.34]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2MU18_Coder_Suelo_Cero_Por_Debajo:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Suelo_Cero_Por_Debajo:
  # 2.028,35 − 2.000,00 − 28,36 = −0,01: es el supuesto que el apartado 2 recorta a cero.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,000.00
  definition result.regional_deductions equals [$28.36]
  assertion result.regional_net_tax_liability = $0.00
```

## 7. Sumandos fuera de dominio (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2MU18_Coder_Deducciones_Negativas_No_Suben_La_Cuota:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Deducciones_Negativas_No_Suben_La_Cuota:
  # Un agregado del art. 68 y una deducción autonómica negativos no existen como deducciones: cada
  # sumando se acota en $0,00 y la cuota líquida queda en la cuota íntegra, 2.028,35, no por encima.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals [-$300.00]
  assertion result.regional_gross_tax = $2,028.35
  assertion result.regional_net_tax_liability = $2,028.35

#[test]
declaration scope Test_W2MU18_Coder_Base_General_Negativa:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_W2MU18_Coder_Base_General_Negativa:
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF) no se grava: la escala no produce
  # cuota por debajo de $0,00 y el mínimo del art. 56.2 tampoco forma parte de una base negativa, de
  # modo que las dos cuotas y la cuota líquida quedan en cero.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```
