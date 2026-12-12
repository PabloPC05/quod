> Using Iva_tax_rate

# Tests (Oracle) — W4-IVA-04 Tipos impositivos: tipo general del 21 por ciento, tipos reducidos del 10, 4 y 0 por ciento y calificación de la operación

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada por el Planner, con la aritmética escrita al lado de cada caso. No
procede de ninguna ejecución y no se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §2 y
§5.2): si un caso falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con
el cierre JSON del ticket sin ajustar el caso.

Texto fijado (el único admisible):

- `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, commit
  `0867881142a53c353d9a33b19995bfa3eec1d349`) — art. 90 en las líneas 3703-3722, art. 91 en las
  líneas 3723-3932, art. 4.uno en la línea 325, art. 7 en las líneas 425-427 y art. 20.uno en las
  líneas 1043-1045.
- `sources/liva_37_1992/2026/BOE-A-1992-28925.md` (BOE-A-1992-28925, commit
  `4e90a689cede4a4fd9acced448678cc731698503`) — RIVA 1624/1992, citado solo por la nota del
  art. 91 que el Planner resolvió en el ADR 014.

Interfaz que se prueba: la `catala-metadata` congelada en `docs/wave4_backlog/iva_nucleo.json`,
huella `01632e13c0c55c3d8d6eabcb897a3c340260fbe0a2dc4a2514aeb36a9336047c`, con los *scopes*
`IvaTaxableEvent`, `IvaTaxRate` e `IvaTaxAmount`.

## 0. Texto fijado (cita literal de los pasajes que resuelven los casos)

### Artículo 90 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:3703-3717`

```text
###### Artículo 90. Tipo impositivo general.

Uno. El Impuesto se exigirá al tipo del 21 por ciento, salvo lo dispuesto en el artículo siguiente.

Dos. El tipo impositivo aplicable a cada operación será el vigente en el momento del devengo.

Tres. En las reimportaciones de bienes que hayan sido exportados temporalmente fuera de la Comunidad y que se efectúen después de haber sido objeto en un país tercero de trabajos de reparación, transformación, adaptación, ejecuciones de obra o incorporación de otros bienes, se aplicará el tipo impositivo que hubiera correspondido a las operaciones indicadas si se hubiesen realizado en el territorio de aplicación del Impuesto.

En las operaciones asimiladas a las importaciones de bienes que hayan sido exclusivamente objeto de servicios exentos mientras han permanecido vinculados a los regímenes o situaciones a que se refieren los artículos 23 y 24 de esta Ley, se aplicará el tipo impositivo que hubiera correspondido a los citados servicios si no hubiesen estado exentos.
```

Nota de consolidación del BOE, copiada sin el `>` inicial porque en un `.catala_en.md` un `>`
inicial es directiva de módulo: el apartado 1 surte efectos desde el 1 de septiembre de 2012 y se
modificó por el art. 23.2 del Real Decreto-ley 20/2012, de 13 de julio (BOE-A-2012-9364).

### Artículo 91 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:3723-3725`, `3855`, `3927-3932`

```text
###### Artículo 91. Tipos impositivos reducidos.

Uno. Se aplicará el tipo del 10 por ciento a las operaciones siguientes:
```

```text
Dos. Se aplicará el tipo del 4 por ciento a las operaciones siguientes:
```

```text
Tres. Lo dispuesto en los apartados uno.1 y dos.1 de este artículo será también aplicable a las ejecuciones de obra que sean prestaciones de servicios, de acuerdo con lo previsto en el artículo 11 de esta Ley, y tengan como resultado inmediato la obtención de alguno de los bienes a cuya entrega resulte aplicable uno de los tipos reducidos previstos en dichos preceptos.

El contenido del párrafo anterior no será de aplicación a las ejecuciones de obra que tengan por objeto la construcción o rehabilitación de viviendas de protección oficial de régimen especial o de promoción pública a que se refiere el apartado uno.3 de este artículo.
```

```text
Cuatro. Se aplicará el tipo del 0 por ciento a las entregas de bienes realizadas en concepto de donativos a las entidades sin fines lucrativos definidas de acuerdo con lo dispuesto en el artículo 2 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que se destinen por las mismas a los fines de interés general que desarrollen de acuerdo con lo dispuesto por el artículo 3, apartado 1.º, de dicha Ley.
```

### Artículos 4, 7 y 20 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:323-325`, `425-427`, `1043-1045`

```text
###### Artículo 4. Hecho imponible.

Uno. Estarán sujetas al impuesto las entregas de bienes y prestaciones de servicios realizadas en el ámbito espacial del impuesto por empresarios o profesionales a título oneroso, con carácter habitual u ocasional, en el desarrollo de su actividad empresarial o profesional, incluso si se efectúan en favor de los propios socios, asociados, miembros o partícipes de las entidades que las realicen.
```

```text
###### Artículo 7. Operaciones no sujetas al impuesto.

No estarán sujetas al impuesto:
```

```text
###### Artículo 20. Exenciones en operaciones interiores.

Uno. Estarán exentas de este impuesto las siguientes operaciones:
```

## 1. Cómo se deducen los valores esperados

1. **El tipo es una fracción en `[0, 1]`** (ADR 003 §3.e.2): «el 21 por ciento» es `21%` y nunca se
   convierte a `money`. La cuota es un único producto `money × decimal` con un único redondeo al
   céntimo (ADR 003 §3.c.1 y §3.d.1), «al céntimo más próximo (mitad al alza)» (ADR 003 §3.d.1).
2. **Art. 90.uno y 91: el porcentaje depende de la clase de la operación y de nada más.** El art. 90
   fija el 21 por ciento «salvo lo dispuesto en el artículo siguiente», y el art. 91 fija el 10, el 4
   y el 0 por ciento. Ni el art. 90 ni el art. 91 contienen escala, tramo, límite ni cuota íntegra
   acumulada: la comprobación de la columna «cuota íntegra» del BOE (ADR 003 §1.2) es vacía en este
   ticket, y se deja razonada en §3 para que el Auditor no la eche en falta.
3. **Art. 90.dos: el tipo es el vigente en el devengo.** El Planner resuelve en el ADR 014 §1 que el
   módulo no compara la fecha con ninguna entrada en vigor porque los tipos de 2026 no cambian dentro
   del año; los casos de §4.4 y §4.5 fijan esa lectura con la fecha de la nota del art. 91 —cuyo
   apartado 2.º, 6.º y 10.º se actualizan con efectos 1 de diciembre de 2026— y con el 29 de febrero
   bisiesto.
4. **Arts. 4, 7 y 20: la tabla de verdad de la calificación.** La enumeración congelada de tres
   clases traduce esos tres preceptos: `SubjectAndNotExempt` es el art. 4.uno sin exención;
   `Exempt` es el art. 20.uno, que exime «de este impuesto» una operación que el art. 4.uno ya hace
   nacer sujeta; `NotSubject` es el art. 7, que declara la operación fuera del hecho imponible. De
   ahí: `is_subject_to_tax` = la clase no es `NotSubject`; `is_exempt_from_tax` = la clase es
   `Exempt`; `is_taxable_operation` = la clase es `SubjectAndNotExempt`. Una operación no sujeta no
   puede estar exenta —la exención dispensa de un tributo que ya se devenga— y por eso
   `is_exempt_from_tax` es `false` en `NotSubject`.

## 2. `IvaTaxableEvent` — arts. 4.uno, 7 y 20.uno

Los tres valores de la enumeración congelada, uno por caso. La consecuencia no depende de ningún
importe: es la tabla del §1.4.

```catala
#[test]
declaration scope Test_IvaTaxRate_TaxableEvent_Subject_And_Not_Exempt:
  output result scope Iva_tax_rate.IvaTaxableEvent

scope Test_IvaTaxRate_TaxableEvent_Subject_And_Not_Exempt:
  # Art. 4.uno: entrega sujeta sin exención del art. 20 ni no sujeción del art. 7.
  definition result.operation_qualification equals SubjectAndNotExempt
  assertion result.is_subject_to_tax = true
  assertion result.is_exempt_from_tax = false
  assertion result.is_taxable_operation = true

#[test]
declaration scope Test_IvaTaxRate_TaxableEvent_Exempt:
  output result scope Iva_tax_rate.IvaTaxableEvent

scope Test_IvaTaxRate_TaxableEvent_Exempt:
  # Art. 20.uno: la operación nace sujeta por el art. 4.uno y queda exenta; no hay cuota.
  definition result.operation_qualification equals Exempt
  assertion result.is_subject_to_tax = true
  assertion result.is_exempt_from_tax = true
  assertion result.is_taxable_operation = false

#[test]
declaration scope Test_IvaTaxRate_TaxableEvent_Not_Subject:
  output result scope Iva_tax_rate.IvaTaxableEvent

scope Test_IvaTaxRate_TaxableEvent_Not_Subject:
  # Art. 7: «No estarán sujetas al impuesto»; sin sujeción no hay exención que aplicar.
  definition result.operation_qualification equals NotSubject
  assertion result.is_subject_to_tax = false
  assertion result.is_exempt_from_tax = false
  assertion result.is_taxable_operation = false
```

## 3. `IvaTaxRate` — art. 90.uno: los cuatro porcentajes

El tipo general del art. 90.uno (21 por ciento) y los tres reducidos del art. 91: 10 por ciento
(apartado uno), 4 por ciento (apartado dos) y 0 por ciento (apartado cuatro). Una operación sujeta y
no exenta de cada clase. `applicable_rate_class` devuelve la clase del bien o servicio y
`applicable_tax_rate` su fracción.

**Frontera de las fronteras de este ticket.** Los umbrales del backlog son `21 %`, `10 %`, `4 %` y
`0 %`: no son umbrales abiertos de un importe, sino los valores exactos que el precepto asigna a
cada clase, y la enumeración congelada es cerrada, de modo que no existe un tipo intermedio que
probar en `u-0.01` o `u+0.01`. Lo que sí tiene frontera es la base sobre la que el tipo se aplica y
el paso de $0.00 a $0.01 de cuota; ambas se prueban en §5.

```catala
#[test]
declaration scope Test_IvaTaxRate_General_Rate_Taxable_Operation:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_General_Rate_Taxable_Operation:
  # Art. 90.uno: «El Impuesto se exigirá al tipo del 21 por ciento».
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.applicable_rate_class = GeneralRate
  assertion result.applicable_tax_rate = 21%
  assertion result.tax_rate_applies = true

#[test]
declaration scope Test_IvaTaxRate_Reduced_Rate_Taxable_Operation:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Reduced_Rate_Taxable_Operation:
  # Art. 91.uno: «Se aplicará el tipo del 10 por ciento a las operaciones siguientes».
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.applicable_rate_class = ReducedRate
  assertion result.applicable_tax_rate = 10%
  assertion result.tax_rate_applies = true

#[test]
declaration scope Test_IvaTaxRate_Super_Reduced_Rate_Taxable_Operation:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Super_Reduced_Rate_Taxable_Operation:
  # Art. 91.dos: «Se aplicará el tipo del 4 por ciento a las operaciones siguientes».
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.applicable_rate_class = SuperReducedRate
  assertion result.applicable_tax_rate = 4%
  assertion result.tax_rate_applies = true

#[test]
declaration scope Test_IvaTaxRate_Zero_Rate_Taxable_Operation:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Zero_Rate_Taxable_Operation:
  # Art. 91.cuatro: «Se aplicará el tipo del 0 por ciento» a las entregas en concepto de donativos.
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.applicable_rate_class = ZeroRate
  assertion result.applicable_tax_rate = 0%
  assertion result.tax_rate_applies = true
```

## 4. `IvaTaxRate` — art. 90.dos y la calificación de la operación

### 4.1 Una operación que no se grava no tiene tipo aplicable

El art. 90.uno exige el impuesto «al tipo del 21 por ciento» y el art. 91 aplica los reducidos «a las
operaciones siguientes»: los dos presuponen una operación gravada. Una operación exenta por el
art. 20.uno no devenga cuota y una no sujeta por el art. 7 ni siquiera entra en el impuesto, así que
`tax_rate_applies` es `false` en las dos. Este fichero **no aserta** el valor de
`applicable_rate_class` ni el de `applicable_tax_rate` en esos dos casos: la spec congelada no dice
qué publica un tipo que no se aplica y la enumeración no tiene un valor de ausencia; se deja como
duda abierta del cierre (severidad media, sin ADR: la lectura queda dentro del ADR 014 §1, que es de
tipos y no de calificación).

```catala
#[test]
declaration scope Test_IvaTaxRate_Exempt_Operation_Rate_Does_Not_Apply:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Exempt_Operation_Rate_Does_Not_Apply:
  # Art. 20.uno con el art. 90.uno: la operación está exenta, así que no hay tipo que exigir.
  definition result.operation_qualification equals Exempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.tax_rate_applies = false

#[test]
declaration scope Test_IvaTaxRate_Not_Subject_Operation_Rate_Does_Not_Apply:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Not_Subject_Operation_Rate_Does_Not_Apply:
  # Art. 7 con el art. 91.uno: fuera del hecho imponible no se aplica ni el 10 por ciento.
  definition result.operation_qualification equals NotSubject
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.tax_rate_applies = false
```

### 4.2 El tipo es el vigente en el devengo (art. 90.dos)

Art. 90.dos: «El tipo impositivo aplicable a cada operación será el vigente en el momento del
devengo». En 2026 los cuatro porcentajes no cambian dentro del año: la nota de consolidación del
art. 91 que produce efectos el 1 de diciembre de 2026 (Real Decreto-ley 26/2026) reescribe los
apartados uno.2.º, uno.10.º y dos.6.º —listas de bienes y servicios— y el apartado dos.1.6.º, sin
tocar ningún porcentaje (ADR 014 §3). Los casos fijan los dos lados de esa fecha, el fin de mes y el
29 de febrero bisiesto.

```catala
#[test]
declaration scope Test_IvaTaxRate_Accrual_Before_The_December_2026_Note:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Accrual_Before_The_December_2026_Note:
  # 2026-11-30, víspera de la fecha de efectos de la nota del art. 91: el general sigue en 21.
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-11-30|
  assertion result.applicable_tax_rate = 21%
  assertion result.tax_rate_applies = true

#[test]
declaration scope Test_IvaTaxRate_Accrual_On_The_December_2026_Note:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Accrual_On_The_December_2026_Note:
  # 2026-12-01: la nota cambia las listas del art. 91, no los porcentajes; el 10 por ciento sigue.
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-12-01|
  assertion result.applicable_tax_rate = 10%
  assertion result.tax_rate_applies = true

#[test]
declaration scope Test_IvaTaxRate_Accrual_Last_Day_Of_Year:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Accrual_Last_Day_Of_Year:
  # 2026-12-31, último día del ejercicio: el general del art. 90.uno no se ha movido.
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-12-31|
  assertion result.applicable_tax_rate = 21%
  assertion result.tax_rate_applies = true

#[test]
declaration scope Test_IvaTaxRate_Accrual_Leap_Day:
  output result scope Iva_tax_rate.IvaTaxRate

scope Test_IvaTaxRate_Accrual_Leap_Day:
  # 2024-02-29, bisiesto: la fecha no altera el porcentaje del 4 por ciento del art. 91.dos.
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2024-02-29|
  assertion result.applicable_tax_rate = 4%
  assertion result.tax_rate_applies = true
```

## 5. `IvaTaxAmount` — la cuota devengada de los arts. 90 y 91

`cuota = base imponible × tipo`, en un solo producto `money × decimal` con un único redondeo al
céntimo más próximo, mitad al alza (ADR 003 §3.c.1 y §3.d.1). Cada caso escribe el producto exacto al
lado de la aserción. El tipo nunca se convierte a `money` (ADR 003 §3.e.2).

Umbrales en dinero del ticket: `$0` se prueba en `$0.00` y en `$0.01` (el punto inferior sería un
importe negativo, que no es una base liquidable) y el negativo se prueba en §5.4 como base de una
rectificación.

```catala
#[test]
declaration scope Test_IvaTaxRate_Amount_General_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_General_Rate:
  # Art. 90.uno: 1.000,00 × 0,21 = 210,00 exactos.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $210.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Reduced_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Reduced_Rate:
  # Art. 91.uno: 1.000,00 × 0,10 = 100,00 exactos.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $100.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Super_Reduced_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Super_Reduced_Rate:
  # Art. 91.dos: 1.000,00 × 0,04 = 40,00 exactos.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $40.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Zero_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Zero_Rate:
  # Art. 91.cuatro: 1.000,00 × 0,00 = 0,00; el donativo lleva tipo, pero del cero por ciento.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00
```

### 5.1 El umbral `$0` en `$0.00` y en `$0.01`

```catala
#[test]
declaration scope Test_IvaTaxRate_Amount_Zero_Base:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Zero_Base:
  # 0,00 × 0,21 = 0,00: base nula, cuota nula.
  definition result.taxable_base equals $0.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Zero_Base_Zero_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Zero_Base_Zero_Rate:
  # 0,00 × 0,00 = 0,00: el mínimo del umbral por los dos lados.
  definition result.taxable_base equals $0.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00

#[test]
declaration scope Test_IvaTaxRate_Amount_One_Cent_Base_General_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_One_Cent_Base_General_Rate:
  # 0,01 × 0,21 = 0,0021 → 0,00 al céntimo más próximo.
  definition result.taxable_base equals $0.01
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00

#[test]
declaration scope Test_IvaTaxRate_Amount_One_Cent_Base_Zero_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_One_Cent_Base_Zero_Rate:
  # 0,01 × 0,00 = 0,00: el tipo del cero por ciento no genera cuota con ninguna base.
  definition result.taxable_base equals $0.01
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00
```

### 5.2 La frontera de redondeo de cada tipo: de $0.00 a $0.01 de cuota

El único punto donde una base en céntimos cambia la cuota es el paso de $0.00 a $0.01, y depende del
tipo. Se prueba el par de céntimos que lo cruza en cada uno: 21 % en `$0.02` (0,0042 → 0,00) y `$0.03`
(0,0063 → 0,01); 10 % en `$0.04` (0,004 → 0,00) y `$0.06` (0,006 → 0,01); 4 % en `$0.12` (0,0048 →
0,00) y `$0.13` (0,0052 → 0,01). No se usa ninguna base cuya cuota caiga justo en medio céntimo
(0,005 exacto), porque el empate no lo fija el BOE y el ADR 003 §3.d.1 lo resuelve en el redondeo
nativo de `money`: se comprueba en `src/core/fiscal_types.catala_en.md` §4, no aquí.

```catala
#[test]
declaration scope Test_IvaTaxRate_Amount_Rounding_Frontier_General_Rate_Below:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Rounding_Frontier_General_Rate_Below:
  # 0,02 × 0,21 = 0,0042 → 0,00.
  definition result.taxable_base equals $0.02
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Rounding_Frontier_General_Rate_Above:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Rounding_Frontier_General_Rate_Above:
  # 0,03 × 0,21 = 0,0063 → 0,01.
  definition result.taxable_base equals $0.03
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.01

#[test]
declaration scope Test_IvaTaxRate_Amount_Rounding_Frontier_Reduced_Rate_Below:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Rounding_Frontier_Reduced_Rate_Below:
  # 0,04 × 0,10 = 0,004 → 0,00.
  definition result.taxable_base equals $0.04
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Rounding_Frontier_Reduced_Rate_Above:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Rounding_Frontier_Reduced_Rate_Above:
  # 0,06 × 0,10 = 0,006 → 0,01.
  definition result.taxable_base equals $0.06
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.01

#[test]
declaration scope Test_IvaTaxRate_Amount_Rounding_Frontier_Super_Reduced_Rate_Below:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Rounding_Frontier_Super_Reduced_Rate_Below:
  # 0,12 × 0,04 = 0,0048 → 0,00.
  definition result.taxable_base equals $0.12
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Rounding_Frontier_Super_Reduced_Rate_Above:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Rounding_Frontier_Super_Reduced_Rate_Above:
  # 0,13 × 0,04 = 0,0052 → 0,01.
  definition result.taxable_base equals $0.13
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.01
```

### 5.3 Bases con céntimos: el producto no es redondo

```catala
#[test]
declaration scope Test_IvaTaxRate_Amount_Base_With_Cents_General_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Base_With_Cents_General_Rate:
  # 123,45 × 0,21 = 25,9245 → 25,92.
  definition result.taxable_base equals $123.45
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $25.92

#[test]
declaration scope Test_IvaTaxRate_Amount_Base_With_Cents_Reduced_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Base_With_Cents_Reduced_Rate:
  # 99,99 × 0,10 = 9,999 → 10,00.
  definition result.taxable_base equals $99.99
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $10.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Base_With_Cents_Super_Reduced_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Base_With_Cents_Super_Reduced_Rate:
  # 12.345,67 × 0,04 = 493,8268 → 493,83.
  definition result.taxable_base equals $12,345.67
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals SuperReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $493.83
```

### 5.4 `negative_money`: base negativa de una rectificación

Clase de borde `negative_money` del ticket. El art. 80 («Modificación de la base imponible») obliga a
rectificar la base cuando la operación se anula o se devuelve el precio, y el art. 90 aplica el tipo a
la base que resulte; una base negativa devuelve una cuota negativa del mismo porcentaje. No se asertan
dos operaciones encadenadas sobre `money` (ADR 003 §3.d.1): es un único producto.

```catala
#[test]
declaration scope Test_IvaTaxRate_Amount_Negative_Base_General_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Negative_Base_General_Rate:
  # −1.000,00 × 0,21 = −210,00 exactos.
  definition result.taxable_base equals -$1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = -$210.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Negative_Base_Reduced_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Negative_Base_Reduced_Rate:
  # −100,00 × 0,10 = −10,00 exactos.
  definition result.taxable_base equals -$100.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = -$10.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Negative_Base_Zero_Rate:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Negative_Base_Zero_Rate:
  # −50,00 × 0,00 = 0,00: el cero por ciento no admite cuota negativa.
  definition result.taxable_base equals -$50.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals ZeroRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00
```

### 5.5 Sin tipo aplicable no hay cuota

Art. 20.uno (exenta) y art. 7 (no sujeta): la base existe, pero no hay cuota devengada. Es la
consecuencia en dinero del §4.1.

```catala
#[test]
declaration scope Test_IvaTaxRate_Amount_Exempt_Operation:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Exempt_Operation:
  # Operación exenta con base de 1.000,00: la cuota devengada es cero.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals Exempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2026-03-15|
  assertion result.accrued_vat_amount = $0.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Not_Subject_Operation:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Not_Subject_Operation:
  # Operación no sujeta con base de 1.000,00: fuera del hecho imponible no hay cuota.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals NotSubject
  definition result.operation_rate_class equals ReducedRate
  definition result.accrual_date equals |2026-12-31|
  assertion result.accrued_vat_amount = $0.00

#[test]
declaration scope Test_IvaTaxRate_Amount_Taxable_Operation_On_Leap_Day:
  output result scope Iva_tax_rate.IvaTaxAmount

scope Test_IvaTaxRate_Amount_Taxable_Operation_On_Leap_Day:
  # 1.000,00 × 0,21 = 210,00 con devengo en 2024-02-29: la fecha no toca el porcentaje.
  definition result.taxable_base equals $1,000.00
  definition result.operation_qualification equals SubjectAndNotExempt
  definition result.operation_rate_class equals GeneralRate
  definition result.accrual_date equals |2024-02-29|
  assertion result.accrued_vat_amount = $210.00
```

## 6. Lo que este ticket no prueba (y por qué)

1. **No hay escala ni columna «cuota íntegra».** El art. 90 y el art. 91 solo asignan porcentajes a
   clases de operaciones; no hay tramos, límites ni cuota acumulada que contrastar con el BOE, así
   que la regla del ADR 003 §1.2 —el límite pertenece al tramo inferior y la «cuota íntegra» del
   cuadro cierra la comprobación— no tiene objeto aquí. La cuota del art. 90 es un producto único,
   no una escala.
2. **No hay excepciones encadenadas.** El art. 90.uno se remite al art. 91 con «salvo lo dispuesto
   en el artículo siguiente»: es una remisión entre apartados, no un `label`/`exception` dentro del
   módulo, y la clase del art. 91 entra como dato del llamador (ADR 014 §2). No se prueba por tanto
   ningún orden de prelación, porque el texto no crea ninguno que el módulo deba resolver.
3. **No hay divisor.** Los cuatro porcentajes son constantes y no hay cociente, prorrateo ni
   titularidad en este ticket: no procede la evidencia `zero_divisor` ni el suelo `$0` de las
   deducciones (ADR 003 §4.1).
4. **Las listas de bienes del art. 91 no se prueban.** «Susceptibles de ser habitual e idóneamente
   utilizados para la nutrición humana o animal», «libros, periódicos y revistas» o «un grado de
   discapacidad igual o superior al 33 por ciento» son criterios cualitativos que el Planner congeló
   como entrada del llamador (ADR 014 §2); el 33 por ciento del art. 91.dos.1.4.º se acredita con
   certificación y no se calcula en este módulo.
