> Using Pf_other_income_withholding

# Tests de frontera W4-PF-05 — derechos de imagen, restantes rentas del art. 75.2.b), premios y derechos de suscripción

Casos de frontera del Coder para los tres *scopes* del módulo `Pf_other_income_withholding`, con
los literales del texto legal fijado, no con los del backlog: los tipos del 24, 19, 15 y 7 por
ciento (arts. 101.1 y 101.2 RIRPF y arts. 101.6, 101.7, 101.9 y 101.10 LIRPF) en
`u - 0.01`, `u` y `u + 0.01` puntos porcentuales sobre una base de `$1,000.00`; el umbral de 300
euros del art. 75.3.f) en `$299.99`, `$300.00` y `$300.01`; y el suelo del importe en `$0.00` y
`$0.01`. La clase de borde `negative_money` se cubre con importes satisfechos negativos en los
tres *scopes*.

El tipo de retención es una entrada: el módulo no lo calcula, lo consume de
`Withholdings.FixedWithholdings` (W1-18). Los casos de frontera porcentual comprueban que el
producto se hace con el tipo recibido, sin reconstruirlo ni acotarlo.

## 1. Derechos de imagen y restantes rentas del art. 75.2.b) (`PfImageRightsAndOtherIncomeWithholding`)

```catala
#[test]
declaration scope Test_Imagen_Tipo_24:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_24:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 24%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $240.00
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_24_Menos_001:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_24_Menos_001:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 23.99%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $239.90
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_24_Mas_001:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_24_Mas_001:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 24.01%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $240.10
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_19:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_19:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_19_Menos_001:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_19_Menos_001:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 18.99%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $189.90
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_19_Mas_001:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_19_Mas_001:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 19.01%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.10
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_15:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_15:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 15%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $150.00
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_15_Menos_001:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_15_Menos_001:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 14.99%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $149.90
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_15_Mas_001:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_15_Mas_001:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 15.01%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $150.10
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_7:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_7:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 7%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $70.00
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_7_Menos_001:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_7_Menos_001:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 6.99%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $69.90
```

```catala
#[test]
declaration scope Test_Imagen_Tipo_7_Mas_001:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Tipo_7_Mas_001:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 7.01%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $70.10
```

```catala
#[test]
declaration scope Test_Imagen_Base_Cero:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Base_Cero:
  definition result.gross_income_paid equals $0.00
  definition result.withholding_rate equals 24%
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Imagen_Base_Un_Centimo:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Base_Un_Centimo:
  definition result.gross_income_paid equals $0.01
  definition result.withholding_rate equals 24%
  assertion result.withholding_base = $0.01
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Imagen_Base_Negativa:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Base_Negativa:
  definition result.gross_income_paid equals -$1,234.56
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = -$1,234.56
  assertion result.withholding_amount = -$234.57
```

```catala
#[test]
declaration scope Test_Imagen_Redondeo_Unico:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Imagen_Redondeo_Unico:
  definition result.gross_income_paid equals $1,000.05
  definition result.withholding_rate equals 15%
  assertion result.withholding_base = $1,000.05
  assertion result.withholding_amount = $150.01
```

```catala
#[test]
declaration scope Test_Premio_Base_299_99:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Base_299_99:
  definition result.prize_amount equals $299.99
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Premio_Base_300:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Base_300:
  definition result.prize_amount equals $300.00
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Premio_Base_300_01:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Base_300_01:
  definition result.prize_amount equals $300.01
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $300.01
  assertion result.withholding_amount = $57.00
```

```catala
#[test]
declaration scope Test_Premio_Base_1000:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Base_1000:
  definition result.prize_amount equals $1,000.00
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

```catala
#[test]
declaration scope Test_Premio_Base_Cero:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Base_Cero:
  definition result.prize_amount equals $0.00
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Premio_Base_Un_Centimo:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Base_Un_Centimo:
  definition result.prize_amount equals $0.01
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Premio_Juego_Ley_16_1977:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Juego_Ley_16_1977:
  definition result.prize_amount equals $1,000.00
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals true
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Premio_Juego_Ley_16_1977_Y_Base_Bajo_300:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Juego_Ley_16_1977_Y_Base_Bajo_300:
  definition result.prize_amount equals $100.00
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals true
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Premio_Base_Negativa:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Premio_Base_Negativa:
  definition result.prize_amount equals -$1,234.56
  definition result.withholding_rate equals 19%
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Suscripcion_Importe_Operacion:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Importe_Operacion:
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $1,000.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

```catala
#[test]
declaration scope Test_Suscripcion_Entidad_Depositaria:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Entidad_Depositaria:
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $900.00
  definition result.withholding_obligor_is_depositary_entity equals true
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = $900.00
  assertion result.withholding_amount = $171.00
```

```catala
#[test]
declaration scope Test_Suscripcion_Entidad_Depositaria_No_Obligada:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Entidad_Depositaria_No_Obligada:
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $900.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

```catala
#[test]
declaration scope Test_Suscripcion_Base_Cero:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Base_Cero:
  definition result.amount_obtained_in_the_operation equals $0.00
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Suscripcion_Base_Un_Centimo:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Base_Un_Centimo:
  definition result.amount_obtained_in_the_operation equals $0.01
  definition result.amount_received_by_depositary_entity equals $0.01
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = $0.01
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Suscripcion_Base_Un_Centimo_Depositaria:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Base_Un_Centimo_Depositaria:
  definition result.amount_obtained_in_the_operation equals $0.01
  definition result.amount_received_by_depositary_entity equals $0.01
  definition result.withholding_obligor_is_depositary_entity equals true
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = $0.01
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Suscripcion_Base_Negativa:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Base_Negativa:
  definition result.amount_obtained_in_the_operation equals -$1,234.56
  definition result.amount_received_by_depositary_entity equals -$1,234.56
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 19%
  assertion result.withholding_base = -$1,234.56
  assertion result.withholding_amount = -$234.57
```

```catala
#[test]
declaration scope Test_Suscripcion_Tipo_19_Menos_001:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Tipo_19_Menos_001:
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $1,000.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 18.99%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $189.90
```

```catala
#[test]
declaration scope Test_Suscripcion_Tipo_19_Mas_001:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Suscripcion_Tipo_19_Mas_001:
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $1,000.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 19.01%
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.10
```
## 4. Cierre

Los tres *scopes* quedan con las fronteras de los tipos del 24, 19, 15 y 7 por ciento sobre una
base de `$1,000.00`, con el umbral de 300 euros del art. 75.3.f) en sus tres literales y con el
suelo del importe en `$0.00` y `$0.01`.
