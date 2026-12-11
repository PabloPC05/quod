> Using CastileLaMancha_investment_deductions

# Tests (Coder) — W2-CM-12 Deducciones por inversión en acciones o participaciones y en entidades de la economía social (arts. 12 sexies y 12 septies)

Cubre los umbrales del ticket que el módulo aplica de verdad: el **20 por 100** de los arts. 12
sexies.1 y 12 septies.1, medido contra el tope de **4.000,00 euros** que los dos preceptos fijan. Como
el 20 por 100 recae sobre las cantidades invertidas y el tope sobre la deducción ya calculada, los tres
puntos de frontera de `AGENTS.md` §3 se prueban **en el espacio de la deducción**, que es donde vive el
umbral: la deducción vale `u - 0,01` con 19.999,95 euros invertidos (3.999,99), `u` con 20.000,00
(4.000,00) y `u + 0,01` con 20.000,05 (4.000,01, que el tope recorta a 4.000,00).

El umbral del **40 por 100** de los arts. 12 sexies.2.a) y 12 septies.2.1 **no se prueba aquí**: es un
límite de la participación del contribuyente —computada con la del cónyuge y la de los parientes hasta
el tercer grado— en el capital social o en los derechos de voto, y la `catala-metadata` congelada no
recibe ni la participación ni el capital. Llega resuelto en `investment_requirements_met`, que es
precondición del llamador (decisión 4 del módulo; duda 1 del cierre). Lo que sí se prueba de ese
booleano es su efecto: en `false` la deducción es `$0.00` en los dos *scope*.

Clase de entrada obligatoria del ticket, `negative_money`: un importe negativo en cada una de las dos
entradas de dinero no puede producir una minoración negativa, y las dos salidas se acotan en `$0`
(ADR 003 §4.1). Se prueban `-$1,000.00` y un importe negativo grande que, sin el suelo, desbordaría el
tope por abajo.

Extremos inferiores: cada salida se prueba en `$0.00` y en `$0.01` de base. Con un céntimo invertido la
deducción es cero —el 20 por 100 de 0,01 son 0,002—, que es el redondeo de `money` de
`src/core/fiscal_types.catala_en.md` §4.2 y no un criterio propio.

Redondeo único (ADR 003 §3.d.1): el porcentaje se aplica en `decimal` y la conversión a `money` ocurre
una sola vez. `Test_W2CM12_Single_Rounding_Of_The_Product` lo fija con un importe cuyo producto exacto
tiene más de dos decimales (0,20 × 12.345,67 = 2.469,134) y comprueba que el importe sale del producto
sin redondeos intermedios.

## 1. Art. 12 sexies — inversión en acciones y participaciones sociales

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_Zero_Base:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_Zero_Base:
  # Extremo inferior del 20 por 100 del art. 12 sexies.1: sin cantidad invertida no hay deducción.
  definition result.shares_investment_amounts equals $0.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_One_Cent_Base:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_One_Cent_Base:
  # Extremo inferior en `$0.01`: el 20 por 100 de un céntimo son 0,002 y el redondeo de `money`
  # alejándose de cero a dos decimales da cero (ADR 003 §3.d.1).
  definition result.shares_investment_amounts equals $0.01
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_Cap_Below_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_Cap_Below_Threshold:
  # Tope de 4.000,00 euros del art. 12 sexies.1, punto `u - 0,01` en el espacio de la deducción:
  # 19.999,95 × 20 % = 3.999,99, un céntimo por debajo del límite y todavía sin recortar.
  definition result.shares_investment_amounts equals $19,999.95
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_Cap_At_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_Cap_At_Threshold:
  # Punto `u`: 20.000,00 × 20 % = 4.000,00, exactamente «el límite de deducción aplicable» del
  # art. 12 sexies.1. La inversión es la base, no el tope (decisión 2 del módulo).
  definition result.shares_investment_amounts equals $20,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_Cap_Above_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_Cap_Above_Threshold:
  # Punto `u + 0,01`: 20.000,05 × 20 % = 4.000,01 y el tope del art. 12 sexies.1 lo recorta a
  # 4.000,00 con `Money.min` (decisión 2 del módulo).
  definition result.shares_investment_amounts equals $20,000.05
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_Cap_Grossly_Exceeded:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_Cap_Grossly_Exceeded:
  # El tope es anual, no proporcional: 100.000,00 euros invertidos no dan 20.000,00 de deducción sino
  # los 4.000,00 del art. 12 sexies.1 (decisión 2 del módulo).
  definition result.shares_investment_amounts equals $100,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_Requirements_Not_Met:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_Requirements_Not_Met:
  # Art. 12 sexies.2: el límite de participación del 40 por 100, el mantenimiento de tres años sin
  # funciones ejecutivas, el domicilio social y fiscal, la actividad económica, la plantilla mínima o
  # la escritura pública los acredita el llamador en `investment_requirements_met`; sin ellos no hay
  # deducción aunque la inversión esté dentro del tope (decisión 4 del módulo).
  definition result.shares_investment_amounts equals $10,000.00
  definition result.investment_requirements_met equals false
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_Negative_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_Negative_Amount:
  # Clase `negative_money`: una cantidad invertida negativa está fuera de dominio y el suelo en `$0`
  # impide que la deducción cambie de signo (ADR 003 §4.1).
  definition result.shares_investment_amounts equals -$1,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12sexies_Grossly_Negative_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Art12sexies_Grossly_Negative_Amount:
  # Clase `negative_money`, extremo grande: el producto da -40.000,00 euros y el suelo en `$0` se
  # aplica **antes** del tope, así que el `Money.min` no puede «comer» un importe negativo
  # (decisión 3 del módulo).
  definition result.shares_investment_amounts equals -$200,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Single_Rounding_Of_The_Product:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction

scope Test_W2CM12_Single_Rounding_Of_The_Product:
  # Redondeo único (ADR 003 §3.d.1): 12.345,67 × 20 % = 2.469,134 se convierte a `money` una sola vez
  # y da 2.469,13; no hay ningún producto ni división intermedios sobre `money`.
  definition result.shares_investment_amounts equals $12,345.67
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $2,469.13
```

## 2. Art. 12 septies — inversión en entidades de la economía social

```catala
#[test]
declaration scope Test_W2CM12_Art12septies_Zero_Base:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction

scope Test_W2CM12_Art12septies_Zero_Base:
  # Extremo inferior del 20 por 100 del art. 12 septies.1: sin aportación no hay deducción.
  definition result.social_economy_investment_amounts equals $0.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12septies_One_Cent_Base:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction

scope Test_W2CM12_Art12septies_One_Cent_Base:
  # Extremo inferior en `$0.01`: 0,002 se redondea a cero a dos decimales (ADR 003 §3.d.1).
  definition result.social_economy_investment_amounts equals $0.01
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12septies_Cap_Below_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction

scope Test_W2CM12_Art12septies_Cap_Below_Threshold:
  # «El importe máximo de esta deducción es de 4.000 euros» (art. 12 septies.1), punto `u - 0,01`:
  # 19.999,95 × 20 % = 3.999,99.
  definition result.social_economy_investment_amounts equals $19,999.95
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2CM12_Art12septies_Cap_At_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction

scope Test_W2CM12_Art12septies_Cap_At_Threshold:
  # Punto `u`: 20.000,00 × 20 % = 4.000,00, el importe máximo del art. 12 septies.1.
  definition result.social_economy_investment_amounts equals $20,000.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12septies_Cap_Above_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction

scope Test_W2CM12_Art12septies_Cap_Above_Threshold:
  # Punto `u + 0,01`: 20.000,05 × 20 % = 4.000,01, recortado a 4.000,00 por el tope.
  definition result.social_economy_investment_amounts equals $20,000.05
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12septies_Requirements_Not_Met:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction

scope Test_W2CM12_Art12septies_Requirements_Not_Met:
  # Art. 12 septies.2.1 a 2.5: la participación máxima del 40 por 100, la condición de entidad de la
  # economía social con domicilio en Castilla-La Mancha y una persona ocupada, la escritura pública y
  # el mantenimiento de cinco años llegan acreditados en `investment_requirements_met`; sin ellos no
  # hay deducción (decisión 4 del módulo).
  definition result.social_economy_investment_amounts equals $10,000.00
  definition result.investment_requirements_met equals false
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12septies_Negative_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction

scope Test_W2CM12_Art12septies_Negative_Amount:
  # Clase `negative_money`: una aportación negativa está fuera de dominio y la salida se acota en `$0`
  # (ADR 003 §4.1).
  definition result.social_economy_investment_amounts equals -$1,000.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM12_Art12septies_Grossly_Negative_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction

scope Test_W2CM12_Art12septies_Grossly_Negative_Amount:
  # Clase `negative_money`, extremo grande: -200.000,00 dan -40.000,00 de producto y el suelo en `$0`
  # se aplica antes del tope (decisión 3 del módulo).
  definition result.social_economy_investment_amounts equals -$200,000.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```
