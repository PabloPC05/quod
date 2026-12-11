> Using Aragon_tax_liability

# Tests (Coder) — W2-AR-14. Cuotas íntegras del art. 73, cuota líquida autonómica del art. 77 y ajuste del mínimo del art. 56.3

El módulo es un cierre de sumas y restas sobre importes que ya llegan redondeados —las dos cuotas
del art. 73 las calcula W2-AR-01 con la escala del art. 110-1—, así que los casos se agrupan por lo
que cada uno fija: la estructura del art. 77.1 y el reparto del 50 por ciento entre la cuota estatal
y la autonómica, el medio céntimo del art. 77.1.a), la lista de deducciones autonómicas en sus dos
extremos, el suelo del art. 77.2 y el ajuste del art. 56.3.

Los importes esperados están calculados a mano desde los literales del precepto y el redondeo de
`money` de `src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo:

- `2.000,00 + 500,00 = 2.500,00` es la cuota íntegra del art. 73 —la suma de las dos cuantías— sobre
  la que se prueban todas las restas del art. 77.
- `1.000,00 × 50 % = 500,00` es la mitad que el art. 77.1.a) resta a la cuota autonómica; la otra
  mitad la resta el art. 67.1.b) a la cuota estatal en `State_deductions.StateNetTaxLiability`
  (W1-16), que no se consume aquí.
- `0,01 × 50 % = 0,005 → 0,01` y `0,05 × 50 % = 0,025 → 0,03`: el redondeo de `money` es al céntimo
  más próximo alejándose de cero, no al par.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida queda
en cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por
debajo (`−$0,01`), que es el único punto en que la excepción del apartado 2 actúa. El punto inferior
de la frontera no es una cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta.

**Clases de entrada del ticket.** `empty_and_singleton_list`: `regional_deductions` se prueba vacía y
con un solo importe. `negative_money`: el agregado del art. 68, las deducciones autonómicas y las dos
cuotas íntegras se prueban negativos.

## 1. Art. 73 — las dos cuotas íntegras de la base general y de la del ahorro

```catala
#[test]
declaration scope Test_W2AR14_Coder_Cuotas_Integras_Art_73:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Cuotas_Integras_Art_73:
  # Las dos cuantías llegan ya calculadas de W2-AR-01 y el cierre las publica sin recalcularlas:
  # la de la base liquidable general y la de la base liquidable del ahorro del art. 73.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $990.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,075.00
  assertion result.regional_savings_gross_tax = $990.00
  # 2.075,00 + 990,00 = 3.065,00 sin ninguna minoración.
  assertion result.regional_net_tax_liability = $3,065.00
```

## 2. Art. 77.1 — estructura y reparto del 50 por ciento con el art. 67.1.b)

```catala
#[test]
declaration scope Test_W2AR14_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  # 2.500,00 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $1,700.00

#[test]
declaration scope Test_W2AR14_Coder_Medio_Centimo_Art_77_1_a:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005 → 0,01, no 0,00.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,499.99

#[test]
declaration scope Test_W2AR14_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 5 céntimos de deducción: 0,05 × 50 % = 0,025 → 0,03, ni 0,02 (redondeo al par) ni 0,05.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $0.05
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,499.97
```

## 3. Art. 77.1.b) — la lista de deducciones autonómicas en sus dos extremos

```catala
#[test]
declaration scope Test_W2AR14_Coder_Deducciones_Vacias_Art_77_1_b:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Deducciones_Vacias_Art_77_1_b:
  # Sin deducciones autonómicas que aplicar: solo minora la mitad del art. 68.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  # 2.500,00 − 500,00 − 0,00.
  assertion result.regional_net_tax_liability = $2,000.00

#[test]
declaration scope Test_W2AR14_Coder_Deduccion_Unica_Art_77_1_b:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Deduccion_Unica_Art_77_1_b:
  # Una sola deducción autonómica: la suma de la lista es su propio importe.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  # 2.500,00 − 500,00 − 300,00.
  assertion result.regional_net_tax_liability = $1,700.00
```

## 4. Art. 77.2 — la frontera del suelo en `$0`

```catala
#[test]
declaration scope Test_W2AR14_Coder_Suelo_Cero_Art_77_2:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Suelo_Cero_Art_77_2:
  # 2.000,00 − 1.500,00 (la mitad de 3.000,00) − 500,00 = 0,00 exacto: la excepción del
  # apartado 2 no actúa y la cuota líquida es cero por la regla del apartado 1.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $3,000.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2AR14_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 2.000,00 − 1.500,00 − 499,99 = 0,01: un céntimo por encima del suelo, que no se toca.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $3,000.00
  definition result.regional_deductions equals [$499.99]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2AR14_Coder_Suelo_Cero_Un_Centimo_Por_Debajo:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Suelo_Cero_Un_Centimo_Por_Debajo:
  # 2.000,00 − 1.500,00 − 500,01 = −0,01: el único punto en que actúa la excepción del
  # apartado 2, que deja la cuota líquida en cero.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $3,000.00
  definition result.regional_deductions equals [$500.01]
  assertion result.regional_net_tax_liability = $0.00
```

## 5. `negative_money` — los suelos de cada sumando (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2AR14_Coder_Agregado_Art_68_Negativo:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Agregado_Art_68_Negativo:
  # Un agregado del art. 68 negativo es un dato fuera de dominio del llamador: una deducción no
  # puede aumentar la cuota, así que se acota en $0 antes del porcentaje y no resta nada.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  # 2.500,00 − 0,00 − 0,00.
  assertion result.regional_net_tax_liability = $2,500.00

#[test]
declaration scope Test_W2AR14_Coder_Deduccion_Autonomica_Negativa:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Deduccion_Autonomica_Negativa:
  # Un sumando negativo de la lista no compensa a los demás ni sube la cuota: se acota en $0 por
  # separado y la suma es la del sumando positivo.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  # 2.500,00 − 500,00 − 100,00 (no − 150,00).
  assertion result.regional_net_tax_liability = $1,900.00

#[test]
declaration scope Test_W2AR14_Coder_Cuotas_Integras_Negativas:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Cuotas_Integras_Negativas:
  # Cuotas íntegras negativas (fuera de dominio, arts. 48.a y 50.3 LIRPF en W2-AR-01): la cuota
  # líquida no puede ser negativa y el apartado 2 la deja en cero.
  definition result.general_base_regional_gross_tax equals -$100.00
  definition result.savings_base_regional_gross_tax equals -$50.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  # −150,00 antes del suelo del art. 77.2.
  assertion result.regional_net_tax_liability = $0.00
```

## 6. Art. 56.3 — el ajuste del mínimo personal y familiar

```catala
#[test]
declaration scope Test_W2AR14_Coder_Ajuste_Minimo_Art_56_3:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_W2AR14_Coder_Ajuste_Minimo_Art_56_3:
  # Aragón no aprueba importes propios de mínimo personal y familiar: no hay incremento ni
  # disminución que aplicar sobre los arts. 57 a 60 LIRPF y el ajuste del art. 56.3 es cero.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  # El ajuste no entra en la cuota líquida: 2.500,00 − 0,00 − 0,00.
  assertion result.regional_net_tax_liability = $2,500.00
```
