> Using Extremadura_tax_liability

# Tests (Coder) — W2-EX-16. Cuota líquida autonómica de Extremadura

El módulo es un cierre de sumas y restas sobre importes que ya llegan calculados y redondeados por la
escala (W2-EX-01) y por el llamador, así que los casos se agrupan por lo que cada uno fija: la
estructura del art. 77.1 y la suma del art. 73, la frontera de `$0` del art. 77.2 y del art. 12.2, el
medio céntimo del art. 77.1.a), los sumandos fuera de dominio y los dos extremos del recorrido de la
lista de deducciones autonómicas.

Los importes esperados están calculados a mano desde los dos preceptos, sin ejecutar el módulo:

- `cuota_integra = general + ahorro` (art. 73 LIRPF): las dos cuotas entran ya calculadas, de modo que
  la suma es exacta.
- `mitad = agregado del art. 68 × 50 %` (art. 77.1.a), redondeada al céntimo alejándose de cero, y
  acotada en `$0,00` antes de restar.
- `cuota_liquida = cuota_integra − mitad − suma de las deducciones autonómicas` (art. 77.1), recortada
  en `$0,00` cuando el resultado es negativo (art. 77.2 LIRPF y art. 12.2 del texto refundido).

**Frontera de `$0` del art. 77.2 y del art. 12.2.** El suelo se prueba en el `$0,00` exacto —la cuota
líquida queda en cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un
céntimo por debajo, que es el único punto en que la excepción actúa. El punto inferior negativo no es
una cuota líquida, sino el supuesto que los dos preceptos recortan.

**Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0,01` —alejándose de cero— y
`0,05 × 50 % = 0,025` da `$0,03` y no `$0,02`, que es lo que distingue el redondeo de `money` del
redondeo al par.

**Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, las deducciones autónomas
y una cuota íntegra se prueban negativos. `empty_and_singleton_list`: la lista de deducciones
autonómicas se prueba vacía y con un solo importe, los dos extremos de su recorrido.

## 1. Art. 77.1 — estructura del cierre y suma del art. 73

```catala
#[test]
declaration scope Test_W2EX16_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.regional_general_gross_tax equals $2,000.00
  definition result.regional_savings_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  # Art. 73: 2.000,00 de la base general + 500,00 de la del ahorro.
  # Art. 77.1: 2.500,00 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $1,700.00
```

```catala
#[test]
declaration scope Test_W2EX16_Coder_Cuota_Liquida_Solo_Base_Ahorro:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Cuota_Liquida_Solo_Base_Ahorro:
  # Sin cuota general, sin agregado del art. 68 y con la lista vacía: las tres magnitudes del cierre
  # valen $0,00 y la cuota líquida es la cuota del ahorro.
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $120.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $120.00
```

```catala
#[test]
declaration scope Test_W2EX16_Coder_Deducciones_Autonomicas_Varias:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Deducciones_Autonomicas_Varias:
  # Art. 77.1.b): «el importe de las deducciones establecidas por la Comunidad Autónoma» es la suma de
  # la lista; 1.000,00 − 0,00 − (100,00 + 200,00).
  definition result.regional_general_gross_tax equals $1,000.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$100.00; $200.00]
  assertion result.regional_net_tax_liability = $700.00
```

## 2. Art. 77.2 LIRPF y art. 12.2 del texto refundido — la frontera del suelo en `$0`

```catala
#[test]
declaration scope Test_W2EX16_Coder_Suelo_Cero_Art_77_2:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Suelo_Cero_Art_77_2:
  # 1.000,00 − 500,00 (la mitad de 1.000,00) − 500,00 = 0,00 exacto: la excepción del apartado 2 no
  # actúa y la cuota líquida es cero por la regla del apartado 1.
  definition result.regional_general_gross_tax equals $1,000.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W2EX16_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 1.000,00 − 500,00 − 499,99 = 0,01: por encima del suelo, la cuota líquida es la diferencia.
  definition result.regional_general_gross_tax equals $1,000.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$499.99]
  assertion result.regional_net_tax_liability = $0.01
```

```catala
#[test]
declaration scope Test_W2EX16_Coder_Suelo_Cero_Por_Debajo:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Suelo_Cero_Por_Debajo:
  # 1.000,00 − 500,00 − 500,01 = −0,01: es el supuesto que el art. 77.2 LIRPF y el art. 12.2 del texto
  # refundido recortan a cero.
  definition result.regional_general_gross_tax equals $1,000.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$500.01]
  assertion result.regional_net_tax_liability = $0.00
```

## 3. Art. 77.1.a) — el medio céntimo de la mitad

```catala
#[test]
declaration scope Test_W2EX16_Coder_Medio_Centimo_Art_77_1_a:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de agregado: 0,01 × 50 % = 0,005, que se redondea al céntimo más próximo alejándose de
  # cero, $0,01, y minora la cuota: 1.000,00 − 0,01.
  definition result.regional_general_gross_tax equals $1,000.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $999.99
```

```catala
#[test]
declaration scope Test_W2EX16_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 5 céntimos de agregado: 0,05 × 50 % = 0,025 → $0,03 y no $0,02; 1.000,00 − 0,03.
  definition result.regional_general_gross_tax equals $1,000.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.05
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $999.97
```

## 4. Sumandos fuera de dominio (ADR 003 §4.1 y §4.4)

```catala
#[test]
declaration scope Test_W2EX16_Coder_Deducciones_Negativas_No_Suben_La_Cuota:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Deducciones_Negativas_No_Suben_La_Cuota:
  # Un agregado del art. 68 y una deducción autonómica negativos no existen como deducciones: cada
  # sumando se acota en $0,00 y la cuota líquida queda en la cuota íntegra, 2.500,00, no por encima.
  definition result.regional_general_gross_tax equals $2,000.00
  definition result.regional_savings_gross_tax equals $500.00
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals [-$300.00]
  assertion result.regional_net_tax_liability = $2,500.00
```

```catala
#[test]
declaration scope Test_W2EX16_Coder_Cuota_Integra_Negativa:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_W2EX16_Coder_Cuota_Integra_Negativa:
  # Una cuota íntegra negativa es un dato fuera de contrato del llamador (ADR 003 §4.4): el *scope* no
  # la reconstruye y solo aplica el suelo del art. 77.2 sobre el resultado, que es cero.
  definition result.regional_general_gross_tax equals -$50.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```
