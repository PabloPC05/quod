> Using Iva_tax_rate

# Tests (Coder) — W4-IVA-04. Tipos impositivos del Impuesto sobre el Valor Añadido: tipo general del 21 por ciento, tipos reducidos del 10, 4 y 0 por ciento y calificación de la operación (arts. 90 y 91 LIVA)

Los umbrales del ticket son cuatro porcentajes —21, 10, 4 y 0 por ciento— y un importe, `$0`. Los
porcentajes no son magnitudes con céntimos: el art. 90.uno, el art. 91.uno, el art. 91.dos y el
art. 91.cuatro asignan una fracción fija a cada clase de tipo, así que su frontera se prueba donde
se mueve, en el producto del apartado correspondiente. Con la fracción `f` del tramo, la base
`u - 0.01`, `u` y `u + 0.01` de la cuota se alcanza con las bases que se indican, y cada caso fija a
la vez que la cuota redondea una sola vez al céntimo:

| Tipo | Cuota `u - 0.01` | Cuota `u` | Cuota `u + 0.01` |
| :--- | :--- | :--- | :--- |
| 21 % (art. 90.uno) | `$99.95` → `$20.99` | `$100.00` → `$21.00` | `$100.05` → `$21.01` |
| 10 % (art. 91.uno) | `$999.50` → `$99.95` | `$1,000.00` → `$100.00` | `$1,000.50` → `$100.05` |
| 4 % (art. 91.dos) | `$999.75` → `$39.99` | `$1,000.00` → `$40.00` | `$1,000.25` → `$40.01` |
| 0 % (art. 91.cuatro) | no existe: el 0 % no produce cuota negativa | `$0.00` → `$0.00` | `$1,000.00` → `$0.00` |

El umbral `$0` se prueba en `$0.00` y en `$0.01`: con el 21 por ciento, el céntimo de base da
`0,0021` euros, que redondeado al céntimo es `$0.00`, de modo que la frontera inferior del impuesto
no genera cuota. La clase de entrada obligatoria del ticket, `negative_money`, se cubre con una base
de `-$1,000.00`: los arts. 90 y 91 no acotan el resultado a `$0` y el signo se conserva (decisión 6
del módulo y ADR 003 §4.1).

Los importes esperados están calculados a mano desde los arts. 90 y 91 y el redondeo de `money` de
`src/core/fiscal_types.catala_en.md` §4 (mitad hacia arriba en valor absoluto), sin ejecutar el
módulo.

## 1. Art. 90.uno y art. 91 — la fracción del tipo de cada clase

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Tipo_General_21:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_W4IVA04_Coder_Tipo_General_21:
  # Art. 90.uno: «El Impuesto se exigirá al tipo del 21 por ciento, salvo lo dispuesto en el
  # artículo siguiente». Es el tipo general de las operaciones sujetas y no exentas.
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.tax_rate_applies = true
  assertion result.applicable_rate_class = GeneralRate
  assertion result.applicable_tax_rate = 21%
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Tipo_Reducido_10:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_W4IVA04_Coder_Tipo_Reducido_10:
  # Art. 91.uno: «Se aplicará el tipo del 10 por ciento a las operaciones siguientes».
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.tax_rate_applies = true
  assertion result.applicable_rate_class = ReducedRate
  assertion result.applicable_tax_rate = 10%
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Tipo_Superreducido_4:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_W4IVA04_Coder_Tipo_Superreducido_4:
  # Art. 91.dos: «Se aplicará el tipo del 4 por ciento a las operaciones siguientes».
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.tax_rate_applies = true
  assertion result.applicable_rate_class = SuperReducedRate
  assertion result.applicable_tax_rate = 4%
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Tipo_Cero_0:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_W4IVA04_Coder_Tipo_Cero_0:
  # Art. 91.cuatro: «Se aplicará el tipo del 0 por ciento a las entregas de bienes realizadas en
  # concepto de donativos». El 0 por ciento es un tipo, no una exención: la operación está sujeta
  # y no exenta, y el tipo se aplica con una fracción nula.
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.tax_rate_applies = true
  assertion result.applicable_rate_class = ZeroRate
  assertion result.applicable_tax_rate = 0%
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Exenta_Sin_Tipo:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_W4IVA04_Coder_Exenta_Sin_Tipo:
  # Arts. 20 a 25: en una operación exenta no se devenga ningún tipo. La clase que declaró el
  # llamador se conserva para no perder el dato del bien o del servicio (decisión 4 del módulo).
  definition result.operation_qualification equals Exempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.tax_rate_applies = false
  assertion result.applicable_rate_class = ReducedRate
  assertion result.applicable_tax_rate = 0%
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_No_Sujeta_Sin_Tipo:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_W4IVA04_Coder_No_Sujeta_Sin_Tipo:
  # Art. 7: en un supuesto de no sujeción tampoco hay tipo que aplicar, y la clase del llamador se
  # conserva.
  definition result.operation_qualification equals NotSubject
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.tax_rate_applies = false
  assertion result.applicable_rate_class = GeneralRate
  assertion result.applicable_tax_rate = 0%
```

## 2. Arts. 4 y 5 con el art. 7 y los arts. 20 a 25 — las tres consecuencias de la calificación

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Evento_Sujeta_No_Exenta:
  output result scope Iva_tax_rate.IvaTaxableEvent

scope Test_W4IVA04_Coder_Evento_Sujeta_No_Exenta:
  # Art. 4.uno: la operación está sujeta, no concurre ninguna exención de los arts. 20 a 25 y por
  # tanto es la operación gravada sobre la que se aplica el tipo.
  definition result.operation_qualification equals SubjectAndNotExempt
  assertion result.is_subject_to_tax = true
  assertion result.is_exempt_from_tax = false
  assertion result.is_taxable_operation = true
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Evento_Exenta:
  output result scope Iva_tax_rate.IvaTaxableEvent

scope Test_W4IVA04_Coder_Evento_Exenta:
  # Arts. 20 a 25: la operación está sujeta pero exenta; no es una operación gravada.
  definition result.operation_qualification equals Exempt
  assertion result.is_subject_to_tax = true
  assertion result.is_exempt_from_tax = true
  assertion result.is_taxable_operation = false
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Evento_No_Sujeta:
  output result scope Iva_tax_rate.IvaTaxableEvent

scope Test_W4IVA04_Coder_Evento_No_Sujeta:
  # Art. 7: la operación no está sujeta, así que tampoco está exenta —la exención presupone la
  # sujeción— ni es una operación gravada.
  definition result.operation_qualification equals NotSubject
  assertion result.is_subject_to_tax = false
  assertion result.is_exempt_from_tax = false
  assertion result.is_taxable_operation = false
```

## 3. Art. 90.uno — cuota devengada al 21 por ciento en `u - 0.01`, `u` y `u + 0.01`

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_21_u_menos_0_01:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_21_u_menos_0_01:
  # u - 0,01 de la cuota al 21 %: 99,95 × 0,21 = 20,9895, que redondeado una sola vez es 20,99.
  definition result.taxable_base equals $99.95
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $20.99
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_21_u:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_21_u:
  # u de la cuota al 21 %: 100,00 × 0,21 = 21,00 exactos.
  definition result.taxable_base equals $100.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $21.00
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_21_u_mas_0_01:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_21_u_mas_0_01:
  # u + 0,01 de la cuota al 21 %: 100,05 × 0,21 = 21,0105, que redondeado es 21,01.
  definition result.taxable_base equals $100.05
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $21.01
```

## 4. Art. 91.uno — cuota devengada al 10 por ciento en `u - 0.01`, `u` y `u + 0.01`

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_10_u_menos_0_01:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_10_u_menos_0_01:
  # u - 0,01 de la cuota al 10 %: 999,50 × 0,10 = 99,95 exactos, un céntimo por debajo de 100,00.
  definition result.taxable_base equals $999.50
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $99.95
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_10_u:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_10_u:
  # u de la cuota al 10 %: 1.000,00 × 0,10 = 100,00 exactos.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $100.00
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_10_u_mas_0_01:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_10_u_mas_0_01:
  # u + 0,01 de la cuota al 10 %: 1.000,50 × 0,10 = 100,05 exactos.
  definition result.taxable_base equals $1,000.50
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $100.05
```

## 5. Art. 91.dos — cuota devengada al 4 por ciento en `u - 0.01`, `u` y `u + 0.01`

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_4_u_menos_0_01:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_4_u_menos_0_01:
  # u - 0,01 de la cuota al 4 %: 999,75 × 0,04 = 39,99 exactos.
  definition result.taxable_base equals $999.75
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $39.99
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_4_u:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_4_u:
  # u de la cuota al 4 %: 1.000,00 × 0,04 = 40,00 exactos.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $40.00
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_4_u_mas_0_01:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_4_u_mas_0_01:
  # u + 0,01 de la cuota al 4 %: 1.000,25 × 0,04 = 40,01 exactos.
  definition result.taxable_base equals $1,000.25
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $40.01
```

## 6. Art. 91.cuatro y el umbral `$0` — cuota devengada al 0 por ciento

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_0_en_cero:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_0_en_cero:
  # Umbral `$0` en su punto exacto: con el 0 por ciento del art. 91.cuatro y una base de 0,00
  # euros la cuota devengada es 0,00 euros.
  definition result.taxable_base equals $0.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_0_en_un_centimo:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_0_en_un_centimo:
  # Umbral `$0` en `$0.01`: el 0 por ciento del art. 91.cuatro no genera cuota alguna.
  definition result.taxable_base equals $0.01
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_0_donativo_mil_euros:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_0_donativo_mil_euros:
  # Art. 91.cuatro: la entrega en concepto de donativo a una entidad del art. 2 de la Ley 49/2002
  # está sujeta y no exenta, y su cuota devengada es 0,00 euros aunque la base sean 1.000,00.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $0.00
```

## 7. Umbral `$0` de la base imponible al 21 por ciento

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Base_Cero_Tipo_General:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Base_Cero_Tipo_General:
  # Umbral `$0` de la base con el tipo general: 0,00 × 0,21 = 0,00.
  definition result.taxable_base equals $0.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Base_Un_Centimo_Tipo_General:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Base_Un_Centimo_Tipo_General:
  # Umbral `$0` de la base en `$0.01` con el tipo general: 0,01 × 0,21 = 0,0021, que redondeado al
  # céntimo es 0,00.
  definition result.taxable_base equals $0.01
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $0.00
```

## 8. Operaciones exentas y no sujetas — la cuota devengada es cero

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_Exenta:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_Exenta:
  # Arts. 20 a 25: en una operación exenta no se devenga cuota aunque la base sea de 1.000,00 euros
  # y la clase declarada sea la del 10 por ciento.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals Exempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Cuota_No_Sujeta:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Cuota_No_Sujeta:
  # Art. 7: en un supuesto de no sujeción no se devenga cuota.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals NotSubject
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $0.00
```

## 9. Clase `negative_money` y redondeo único

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Base_Negativa:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Base_Negativa:
  # Clase `negative_money`: los arts. 90 y 91 no acotan la cuota a `$0`, así que una base fuera del
  # dominio de los arts. 78 y 79 conserva el signo y el error de quien llama se ve (ADR 003 §4.1).
  definition result.taxable_base equals -$1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = -$210.00
```

```catala
#[test]
declaration scope Test_W4IVA04_Coder_Redondeo_Unico:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_W4IVA04_Coder_Redondeo_Unico:
  # Redondeo único (ADR 003 §3.d): 123,45 × 0,21 = 25,9245, que se convierte a `money` una sola vez
  # y da 25,92. Encadenar dos productos sobre `money` habría redondeado el tipo antes de multiplicar
  # y el resultado no cambiaría aquí, pero el caso fija la cadena de un solo redondeo.
  definition result.taxable_base equals $123.45
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-06-30|
  assertion result.accrued_vat_amount = $25.92
```
