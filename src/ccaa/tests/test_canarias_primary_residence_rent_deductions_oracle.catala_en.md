> Using Canarias_primary_residence_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CA-08 Deducciones por el alquiler de la vivienda habitual (art. 15) y por el arrendamiento vinculado a la dación en pago (art. 15 bis)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículo **15** (líneas 579-605), artículo **15 bis**
(líneas 607-615) y artículo **17** (líneas 769-773). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/canarias.json`, con huella
`a714cac1cd492fa5a025aa92cec07e5f94c7f9d04713e10f15695634d00db627`.

## 0. Texto de los artículos que gobiernan cada frontera

### Artículo 15.1 párrafo primero (línea 581)

«Los contribuyentes podrán deducirse el 24% de las cantidades satisfechas en el periodo impositivo,
con un máximo de 740 euros anuales, por el alquiler de su vivienda habitual, siempre que concurran
los siguientes requisitos:».

### Artículo 15.1.a) (líneas 583-585)

«a) Que no hayan obtenido rentas superiores a 46.455 euros en el periodo impositivo.»

«Este importe se incrementará en 15.315 euros en el supuesto de opción por la tributación conjunta.»

### Artículo 15.1.b) (líneas 587-589)

«b) Que las cantidades satisfechas en concepto de alquiler excedan del 10% de las rentas obtenidas en
el periodo impositivo, que a estos efectos se descontará, si lo hubiere, en el importe de las
subvenciones que por este concepto hubiera percibido el arrendatario.»

### Artículo 15.1, párrafo del máximo incrementado (línea 591)

«El importe de la deducción prevista tendrá un máximo de 760 euros anuales si el contribuyente tiene
una edad inferior a 40 años o una edad igual o superior a 75 años y cumple los anteriores requisitos.»

### Artículo 15 bis (línea 609)

«En los supuestos de arrendamiento vinculados a determinadas operaciones de dación en pago
contempladas en el artículo 35 bis de este texto refundido, los arrendatarios podrán deducirse el 25%
de las cantidades satisfechas durante el ejercicio correspondiente, por el arrendamiento de la
vivienda habitual, con un máximo de 1.200 euros anuales y con un nivel de renta no superior a 46.455
euros. Este importe se incrementará en 15.315 euros en el supuesto de opción por la tributación
conjunta.»

### Artículo 17 (línea 771), concepto de «renta»

«A los efectos de la aplicación de las deducciones autonómicas de la Comunidad Autónoma de Canarias
en el impuesto sobre la renta de las personas físicas, las referencias contenidas a la expresión
“renta” en las normas reguladoras de las mismas deberán entenderse hechas a la base imponible general
y del ahorro definida en la Ley 35/2006».

## 1. Convenciones con las que se fijan los valores esperados

1. **«renta» es la suma de las dos bases imponibles (art. 17).** Todo umbral y todo porcentaje de
   estos dos artículos se mide sobre `rentas = general_tax_base + savings_tax_base`, no sobre una
   sola de las dos bases. Los casos de §4.7 lo prueban partiendo la misma renta entre las dos
   bases.
2. **«no hayan obtenido rentas superiores a U» → `rentas <= U`** y **«nivel de renta no superior a
   U» → `rentas <= U`** (ADR 003 §1.1, fila «no supere / no exceda»): el valor exacto del umbral
   **sí** cumple el requisito. Así, 46.455,00 deduce y 46.455,01 no; en conjunta, 61.770,00 deduce y
   61.770,01 no.
3. **«excedan del 10% de las rentas» → `rent_paid > 10 % × rentas_netas`**, estricto (ADR 003 §1.1,
   fila «exceda de U»): el alquiler exactamente igual al 10 % **no** da derecho a la deducción del
   art. 15 (§4.2). El 15 bis **no tiene este requisito** (§11.14).
4. **Las subvenciones reducen las rentas, no el alquiler.** `rentas_netas = rentas −
   housing_subsidies_received` y el 10 % se calcula sobre esa renta neta (§4.4, §4.5, §4.8).
5. **La comparación con porcentajes se hace en `decimal`** (ADR 003 §3.a): `money * decimal`
   redondearía a céntimos **antes** de comparar y desplazaría el umbral del 10 %.
6. **«inferior a 40 años» → `edad < 40`** y **«igual o superior a 75 años» → `edad >= 75`** (ADR 002,
   integrado en ADR 003 §1.3): 39 años alcanza el máximo de 760 €, 40 años vuelve al de 740 €, 74
   años se queda en 740 € y 75 años alcanza los 760 €. La edad es la cumplida a la fecha de devengo
   (art. 61.3.ª LIRPF), y la calcula el llamador con `Fiscal_types.CompletedAge`: el contrato se fija
   en §10 con las fechas de frontera.
7. **Un solo producto y un solo redondeo** (ADR 003 §3.c.1 y §3.d, `rounding_notes` del ticket): el
   porcentaje se compone en `decimal` sobre la cantidad satisfecha y se convierte a `money` **una
   sola vez**; después se aplica el tope anual en `money`. En los dos *scopes* el redondeo y el tope
   conmutan —el tope es un importe limpio, así que redondear antes o después da el mismo céntimo—,
   de modo que ningún caso de este fichero depende de ese orden (§5.4 y §11.4).
8. **El redondeo de `money` es al céntimo más próximo y mitad alejándose de cero** (ADR 003 §3.d.1 y
   `src/core/fiscal_types.catala_en.md` §4). Ejemplos usados aquí: `1.234,55 × 24 % = 296,292` →
   `$296.29`; `1.234,62 × 24 % = 296,3088` → `$296.31`; `100,02 × 25 % = 25,005` → `$25.01`;
   `100,06 × 25 % = 25,015` → `$25.02`.
9. **El 24 % nunca cae en un medio céntimo.** Con la cantidad satisfecha en céntimos, el producto
   por 0,24 tiene como fracción un múltiplo de 0,0024, y `0,0024 × k` nunca vale exactamente 0,005:
   el reparto entre «redondear» y «truncar» apenas desplaza un céntimo y ningún caso del art. 15
   depende de un empate. El 25 % del art. 15 bis **sí** empata (§12.3 y §12.4), y ahí la mitad va
   hacia
   arriba.
10. **Suelo `$0` en la deducción** (ADR 003 §4.1, «regla de las deducciones» de la Oleada 2): una
    cantidad satisfecha negativa o una renta negativa son datos fuera de dominio del llamador y la
    deducción, que minora la cuota, nunca es negativa. §4.8, §9.1 y §12.6 lo fijan.
11. **No hay ninguna escala autonómica en estos dos *scopes*.** Ni el art. 15 ni el 15 bis piden la
    cuota íntegra autonómica ni una base liquidable: la deducción se calcula solo con la cantidad
    satisfecha, las dos bases imponibles, el modo de tributación, las subvenciones y la edad. Por eso
    este fichero no contiene tramos de escala ni la comprobación de la columna «cuota íntegra» del
    cuadro del BOE: no hay magnitud donde meterlos, y un test sobre la escala de Canarias pertenece
    al ticket de `Canarias_scale`.
12. **No hay cadena de excepciones que probar.** Los requisitos del art. 15.1 son copulativos (a) y
    b), y el 15 bis tiene un único requisito de renta: ningún `label` del texto hace prevalecer un
    supuesto sobre otro. La prueba de que el modelo no inventa prelación es que cada requisito
    fallido hunde el importe **en solitario**, con el resto cumplido (§4.2, §7.2, §7.5, §7.7, §11.7,
    §11.10, §11.12).
13. **El supuesto de dación en pago y la condición de vivienda habitual son hechos que acredita el
    llamador** (ADR 003 §4.4). El art. 15 bis exige que el arrendamiento esté vinculado a una
    operación de dación en pago del art. 35 bis, y el art. 15 exige residencia «por un plazo superior
    a un año» y la declaración del NIF del arrendador, de la referencia catastral y del canon: la
    `catala-metadata` congelada no los recibe como entrada, así que quien invoca el *scope* afirma
    que concurren y este fichero no puede hacerlos fallar.

## 2. Aritmética a mano de los dos artículos

| Artículo | Fórmula | Tope / suelo |
| :--- | :--- | ---: |
| 15.1 con 15.1.a) y 15.1.b) | si `rentas <= 46.455` (individual) o `<= 61.770` (conjunta) **y** `rent_paid > 10 % × (rentas − subvenciones)`, entonces `24 % × rent_paid`; si no, `$0.00` | tope `$740.00`, o `$760.00` si `edad < 40` o `edad >= 75`; suelo `$0.00` |
| 15 bis | si `rentas <= 46.455` (individual) o `<= 61.770` (conjunta), entonces `25 % × rent_paid`; si no, `$0.00` | tope `$1.200.00`; suelo `$0.00` |

El incremento de 15.315 € de los dos artículos es el mismo número: `46.455,00 + 15.315,00 =
61.770,00` es el umbral de la tributación conjunta, y la frontera se mide en el céntimo (§7.4 a
§7.6, §11.9 a §11.11).

Los tres topes anuales y los tres límites de renta, con sus dos puntos de frontera vecinos:

| Tope anual | u − 0,01 | u | u + 0,01 | Casos |
| :--- | ---: | ---: | ---: | :--- |
| «740 euros anuales» (edad de 40 a 74) | $739.99 | $740.00 | $740.01 | §5 |
| «760 euros anuales» (edad < 40 o >= 75) | $759.99 | $760.00 | $760.01 | §6 |
| «1.200 euros anuales» (art. 15 bis) | $1,199.99 | $1,200.00 | $1,200.01 | §11 |

| Límite de renta | u − 0,01 | u | u + 0,01 | Casos |
| :--- | ---: | ---: | ---: | :--- |
| «46.455 euros» (individual) | $46,454.99 | $46,455.00 | $46,455.01 | §7.1 a §7.3, §11.6 a §11.8 |
| «15.315 euros» (incremento de la conjunta) | $15,314.99 | $15,315.00 | $15,315.01 | §7.4 a §7.6, §11.9 a §11.11 |
| «46.455 + 15.315» (conjunta) | $61,769.99 | $61,770.00 | $61,770.01 | §7.4 a §7.7, §11.9 a §11.12 |

Los puntos `u − 0,01` y `u + 0,01` de los topes se dibujan sobre la cantidad satisfecha que produce
justo ese importe, porque el tope no es una entrada: 3.083,29 / 3.083,33 / 3.083,37 para 740,00;
3.166,62 / 3.166,66 / 3.166,67 para 760,00; y 4.799,96 / 4.800,00 / 4.800,04 para 1.200,00. Los de los
límites de renta se dibujan sobre la suma de las dos bases imponibles, que sí es una entrada.

## 3. Scope 1 — aritmética del 24 % y fronteras de `$0`

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Rent_Zero_Income_Zero:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Rent_Zero_Income_Zero:
  # Renta 0,00 + 0,00 = 0,00; el 10 % de 0,00 es 0,00 y el alquiler de 0,00 no
  # lo excede (0,00 > 0,00 es falso). Deducción $0.00.
  definition result.rent_paid equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Rent_One_Cent_Income_Zero:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Rent_One_Cent_Income_Zero:
  # Frontera inferior del importe: renta 0,00, el 10 % es 0,00 y 0,01 sí lo
  # excede, pero 0,01 × 24 % = 0,0024 y el céntimo más próximo es 0,00.
  definition result.rent_paid equals $0.01
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 30
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Percent_24_Clean:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Percent_24_Clean:
  # 500,00 × 24 % = 120,00 exactos. Renta 1.000,00, el 10 % son 100,00 y 500,00
  # lo excede. Tope 740,00 (45 años): no muerde.
  definition result.rent_paid equals $500.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Percent_24_Rounding_Down:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Percent_24_Rounding_Down:
  # 1.234,55 × 24 % = 296,2920 → $296.29 (tercer decimal 2, baja). Renta
  # 1.000,00: el 10 % son 100,00 y 1.234,55 lo excede. Tope 740,00 (45 años).
  definition result.rent_paid equals $1,234.55
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $296.29
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Percent_24_Rounding_Up:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Percent_24_Rounding_Up:
  # 1.234,62 × 24 % = 296,3088 → $296.31 (tercer decimal 8, sube). Mismas
  # entradas que §3.4 salvo la cantidad satisfecha.
  definition result.rent_paid equals $1,234.62
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $296.31
```

## 4. Scope 1 — requisito b): el 10 % de las rentas, descontadas las subvenciones

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Ten_Percent_Below:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Ten_Percent_Below:
  # u − 0,01 del umbral del 10 %: renta 10.000,00, el 10 % son 1.000,00 y el
  # alquiler de 999,99 no lo excede, así que el requisito b) no se cumple y no
  # hay deducción aunque 999,99 × 24 % serían 239,9976.
  definition result.rent_paid equals $999.99
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Ten_Percent_At:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Ten_Percent_At:
  # u del umbral del 10 %: «excedan del 10%» es estricto (ADR 003 §1.1), de modo
  # que 1.000,00 exactos NO dan derecho: deducción $0.00 y no 240,00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Ten_Percent_Over:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Ten_Percent_Over:
  # u + 0,01: 1.000,01 > 1.000,00, el requisito b) se cumple y
  # 1.000,01 × 24 % = 240,0024 → $240.00.
  definition result.rent_paid equals $1,000.01
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $240.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Subsidies_At_Threshold:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Subsidies_At_Threshold:
  # Subvenciones frente al umbral: rentas 10.000,00 − subvenciones 2.000,00 =
  # 8.000,00, el 10 % son 800,00 y el alquiler de 800,00 NO lo excede. Sin
  # descontar la subvención el umbral sería 1.000,00 y este caso deduciría
  # 192,00: por eso el valor esperado es $0.00.
  definition result.rent_paid equals $800.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $2,000.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Subsidies_Over_Threshold:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Subsidies_Over_Threshold:
  # Un céntimo por encima del mismo umbral con subvenciones: 800,01 > 800,00 y
  # 800,01 × 24 % = 192,0024 → $192.00.
  definition result.rent_paid equals $800.01
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $2,000.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $192.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Subsidies_Equivalent_Without_Subsidy:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Subsidies_Equivalent_Without_Subsidy:
  # Equivalencia: renta 8.000,00 sin subvención es la misma renta neta que
  # 10.000,00 con 2.000,00 de subvención (§4.5), así que el mismo alquiler de
  # 800,01 da los mismos $192.00.
  definition result.rent_paid equals $800.01
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $192.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Rent_Is_Sum_Of_Both_Bases:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Rent_Is_Sum_Of_Both_Bases:
  # El art. 17 suma las dos bases imponibles: 5.000,00 + 5.000,00 = 10.000,00,
  # el 10 % son 1.000,00 y el alquiler de 1.000,00 no lo excede. Si el módulo
  # solo mirase la base general, el umbral sería 500,00 y deduciría 240,00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Subsidies_Over_Income_Negative_Rent:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Subsidies_Over_Income_Negative_Rent:
  # Subvención mayor que la renta (dato fuera de dominio del llamador): renta
  # neta 0,00 − 2.000,00 = −2.000,00, el 10 % es −200,00 y −100,00 lo excede,
  # pero −100,00 × 24 % = −24,00 y la deducción se acota en $0.00 (ADR 003 §4.1).
  definition result.rent_paid equals -$100.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $2,000.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $0.00
```

## 5. Scope 1 — tope de `$740.00` (edad de 40 a 74 años)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Cap_740_Binds:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Cap_740_Binds:
  # 5.000,00 × 24 % = 1.200,00 > 740,00: el tope muerde y la deducción es
  # $740.00. Renta 10.000,00 (10 % = 1.000,00, excedido), edad 40 (no es
  # «inferior a 40»).
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Cap_740_Below:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Cap_740_Below:
  # u − 0,01 del tope: 3.083,29 × 24 % = 739,9896 → $739.99, por debajo de
  # 740,00. Edad 40.
  definition result.rent_paid equals $3,083.29
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $739.99
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Cap_740_At:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Cap_740_At:
  # u del tope: 3.083,33 × 24 % = 739,9992 → $740.00 por redondeo, exactamente
  # el tope sin que llegue a recortar.
  definition result.rent_paid equals $3,083.33
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Cap_740_Over:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Cap_740_Over:
  # u + 0,01 del tope: 3.083,37 × 24 % = 740,0088 → $740.01 ; el tope lo
  # recorta a $740.00.
  definition result.rent_paid equals $3,083.37
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

## 6. Scope 1 — tope de `$760.00` y las fronteras de 40 y 75 años

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Age_39_Cap_760:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Age_39_Cap_760:
  # «edad inferior a 40 años» → 39 cumple. 5.000,00 × 24 % = 1.200,00 y el
  # tope es 760,00: deducción $760.00.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_rent_deduction = $760.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Age_40_Cap_740:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Age_40_Cap_740:
  # Frontera de los 40 años: 40 ya no es «inferior a 40», así que el tope vuelve
  # a 740,00 y los mismos 1.200,00 se recortan a $740.00 (20,00 menos que §6.1).
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Age_74_Cap_740:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Age_74_Cap_740:
  # u − 1 de los 75 años: 74 no alcanza «una edad igual o superior a 75 años»,
  # tope 740,00 → $740.00.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 74
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Age_75_Cap_760:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Age_75_Cap_760:
  # u de los 75 años: «igual o superior a 75» es `>=` (ADR 002), así que 75
  # alcanza el tope de 760,00 → $760.00.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 75
  assertion result.primary_residence_rent_deduction = $760.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Cap_760_Below:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Cap_760_Below:
  # u − 0,01 del tope de 760 con 39 años: 3.166,62 × 24 % = 759,9888 → $759.99,
  # por debajo del tope.
  definition result.rent_paid equals $3,166.62
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_rent_deduction = $759.99
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Cap_760_At:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Cap_760_At:
  # u del tope de 760 con 39 años: 3.166,66 × 24 % = 759,9984 → $760.00.
  definition result.rent_paid equals $3,166.66
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_rent_deduction = $760.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Cap_760_Over:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Cap_760_Over:
  # u + 0,01 del tope de 760 con 39 años: 3.166,67 × 24 % = 760,0008 → $760.00,
  # que el tope deja igual.
  definition result.rent_paid equals $3,166.67
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_rent_deduction = $760.00
```

## 7. Scope 1 — límite de rentas: `$46,455.00` + `$15,315.00` = `$61,770.00`

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Income_Limit_Individual_At:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Income_Limit_Individual_At:
  # u del límite en individual: 40.000,00 + 6.455,00 = 46.455,00 exactos, que
  # «no superiores a» deja dentro (ADR 003 §1.1). El 10 % son 4.645,50 y los
  # 5.000,00 lo exceden; 5.000,00 × 24 % = 1.200,00 → tope 740,00 (40 años).
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Income_Limit_Individual_Over:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Income_Limit_Individual_Over:
  # u + 0,01 en individual: 46.455,01 sí es superior y el requisito a) no se
  # cumple, así que la deducción es $0.00 con el resto de requisitos iguales.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Income_Limit_Individual_Below:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Income_Limit_Individual_Below:
  # u − 0,01 en individual: 46.454,99 cumple y la deducción vuelve a $740.00.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,454.99
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Income_Limit_Joint_At:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Income_Limit_Joint_At:
  # u del límite en conjunta: 46.455,00 + 15.315,00 = 61.770,00 y
  # 50.000,00 + 11.770,00 = 61.770,00 exactos lo cumplen. El 10 % son 6.177,00 y
  # los 7.000,00 lo exceden; 7.000,00 × 24 % = 1.680,00 → tope 740,00 (40 años).
  definition result.rent_paid equals $7,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Income_Limit_Joint_Over:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Income_Limit_Joint_Over:
  # u + 0,01 en conjunta: 61.770,01 supera el límite incrementado → $0.00.
  definition result.rent_paid equals $7,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.01
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Income_Limit_Joint_Below:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Income_Limit_Joint_Below:
  # u − 0,01 en conjunta: 61.769,99 cumple → $740.00.
  definition result.rent_paid equals $7,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,769.99
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Income_Limit_Individual_Not_Extended:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Income_Limit_Individual_Not_Extended:
  # El incremento de 15.315 euros es solo «en el supuesto de opción por la
  # tributación conjunta»: 20.000,00 + 41.770,00 = 61.770,00 en declaración
  # INDIVIDUAL no da derecho → $0.00.
  definition result.rent_paid equals $7,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $41,770.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Income_Limit_Joint_Extended:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Income_Limit_Joint_Extended:
  # Los 46.456,00 que en individual superan el límite de 46.455,00 (§7.2) en
  # conjunta sí cumplen, porque el límite es 61.770,00. El 10 % son 4.645,60 y 5.000,00 lo exceden →
  # 1.200,00 → tope 740,00.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,456.00
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 40
  assertion result.primary_residence_rent_deduction = $740.00
```

## 8. Scope 1 — tributación conjunta: el tope es por contribuyente, no por declaración

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Joint_Does_Not_Double_Cap_740:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Joint_Does_Not_Double_Cap_740:
  # Conjunta: renta 40.000,00 + 5.000,00 = 45.000,00 (el 10 % son 4.500,00 y
  # 10.000,00 lo exceden). 10.000,00 × 24 % = 2.400,00 y el tope de 740,00 es
  # «anuales» por contribuyente: el *scope* devuelve la deducción de este
  # contribuyente, $740.00, no 1.480,00.
  definition result.rent_paid equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $740.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Joint_Does_Not_Double_Cap_760:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Joint_Does_Not_Double_Cap_760:
  # El mismo supuesto con 35 años: el tope incrementado es 760,00, tampoco se
  # dobla → $760.00.
  definition result.rent_paid equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 35
  assertion result.primary_residence_rent_deduction = $760.00
```

## 9. Scope 1 — importes negativos y datos fuera de dominio

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Negative_Rent_Paid:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Negative_Rent_Paid:
  # Cantidad satisfecha negativa: −1.000,00 no excede el 10 % de 10.000,00 y,
  # además, −1.000,00 × 24 % = −240,00 se acota en $0.00.
  definition result.rent_paid equals -$1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Negative_General_Base:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_Oracle_Canarias_W2CA08_Negative_General_Base:
  # Base imponible general negativa: −1.000,00 no es superior a 46.455,00, el
  # 10 % de −1.000,00 es −100,00 y 500,00 lo excede, así que la deducción es
  # 500,00 × 24 % = $120.00. El signo de la base se conserva (ADR 003 §4.1) y no
  # anula la deducción.
  definition result.rent_paid equals $500.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 45
  assertion result.primary_residence_rent_deduction = $120.00
```

## 10. Contrato del llamador: edad cumplida a la fecha de devengo (clase `boundary_dates`)

El *scope* recibe `taxpayer_completed_age` como entero (art. 61.3.ª LIRPF: la edad que cuenta es la
cumplida a la fecha de devengo), así que la conversión de la fecha de nacimiento en edad la hace el
llamador. Los seis casos siguientes fijan esa conversión: los dos primeros en el aniversario del
29 de febrero, que se recorta al último día de febrero cuando el año del devengo no es bisiesto; los
dos siguientes en la frontera de los 75 años con el último día de febrero; y los dos últimos en la
frontera de los 40 años con esas mismas fechas de ruptura. El art. 15 no contiene ninguna fecha
propia, de modo que esta es la única evidencia posible de la clase y va en paralelo a los casos de
§6, que ya usan la edad ya calculada.

Las dos fronteras no se pueden medir con un nacimiento el 29 de febrero y el devengo de este
ejercicio: un nacimiento el 29 de febrero solo puede dar 42 o 41 años en el 28 de febrero de 2026, y
los años de nacimiento que darían 40 (1986) y 75 (1951) no fueron bisiestos. Para los 40 años la
incompatibilidad es además estructural —entre dos aniversarios de un 29 de febrero hay un múltiplo de
4 años, y 40 lo es, así que el año en que se cumplen 40 volvería a ser bisiesto y el aniversario no se
recortaría—. Por eso el 29 de febrero se usa para fijar la regla de recorte (42 y 41 años, que es lo
que distingue recortar al 28 de febrero de contar el aniversario el 1 de marzo) y las dos fronteras se
miden con el 28 de febrero y el 1 de marzo.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Leap_Day_Birth_42_Years:
  output age scope Fiscal_types.CompletedAge
scope Test_Oracle_Canarias_W2CA08_Leap_Day_Birth_42_Years:
  # Nacido el 29 de febrero de 1984 y devengo el 28 de febrero de 2026 (último
  # día de febrero de un año no bisiesto): el aniversario se recorta al 28 y los
  # años cumplidos son 2026 − 1984 = 42. Si el llamador contase el aniversario el
  # 1 de marzo, este mismo devengo daría 41: el caso discrimina el recorte.
  definition age.birth_date equals |1984-02-29|
  definition age.reference_date equals |2026-02-28|
  assertion age.completed_age = 42
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Leap_Day_Birth_41_Years:
  output age scope Fiscal_types.CompletedAge
scope Test_Oracle_Canarias_W2CA08_Leap_Day_Birth_41_Years:
  # El día anterior, 27 de febrero de 2026, todavía no ha llegado el aniversario
  # recortado al 28 → 41 años cumplidos.
  definition age.birth_date equals |1984-02-29|
  definition age.reference_date equals |2026-02-27|
  assertion age.completed_age = 41
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Age_75_On_Month_End:
  output age scope Fiscal_types.CompletedAge
scope Test_Oracle_Canarias_W2CA08_Age_75_On_Month_End:
  # Nacido el 28 de febrero de 1951 y devengo el 28 de febrero de 2026: el
  # aniversario cae el mismo último día de febrero → 75, que es el umbral
  # «igual o superior a 75 años» del tope de 760,00 (§6.4).
  definition age.birth_date equals |1951-02-28|
  definition age.reference_date equals |2026-02-28|
  assertion age.completed_age = 75
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Age_74_On_Month_End:
  output age scope Fiscal_types.CompletedAge
scope Test_Oracle_Canarias_W2CA08_Age_74_On_Month_End:
  # Nacido el 1 de marzo de 1951 y devengo el 28 de febrero de 2026: faltan días
  # para el aniversario → 74, y el tope se queda en 740,00 (§6.3).
  definition age.birth_date equals |1951-03-01|
  definition age.reference_date equals |2026-02-28|
  assertion age.completed_age = 74
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Age_40_On_Month_End:
  output age scope Fiscal_types.CompletedAge
scope Test_Oracle_Canarias_W2CA08_Age_40_On_Month_End:
  # Frontera de los 40 años por fecha: nacido el 28 de febrero de 1986, el
  # aniversario cae el mismo último día de febrero de 2026 → 2026 − 1986 = 40.
  # 40 ya no es «inferior a 40», así que el tope es 740,00 (§6.2).
  definition age.birth_date equals |1986-02-28|
  definition age.reference_date equals |2026-02-28|
  assertion age.completed_age = 40
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Age_39_On_Month_End:
  output age scope Fiscal_types.CompletedAge
scope Test_Oracle_Canarias_W2CA08_Age_39_On_Month_End:
  # Nacido un día después (1 de marzo de 1986) y con el mismo devengo del 28 de
  # febrero de 2026: el aniversario aún no ha llegado → 39, que sí es «inferior
  # a 40 años» y alcanza el tope de 760,00 (§6.1).
  definition age.birth_date equals |1986-03-01|
  definition age.reference_date equals |2026-02-28|
  assertion age.completed_age = 39
```

## 11. Scope 2 (art. 15 bis) — el 25 %, el tope de `$1,200.00` y el nivel de renta

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Percent_25_Clean:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Percent_25_Clean:
  # 1.000,00 × 25 % = 250,00 exactos. Renta 10.000,00 <= 46.455,00 y el 15 bis
  # no exige superar el 10 % ni tiene tope por edad.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Cap_Below:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Cap_Below:
  # u − 0,01 del tope: 4.799,96 × 25 % = 1.199,9900 → $1,199.99.
  definition result.rent_paid equals $4,799.96
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Cap_At:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Cap_At:
  # u del tope: 4.800,00 × 25 % = 1.200,00 exactos, el máximo del art. 15 bis.
  definition result.rent_paid equals $4,800.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Cap_Over:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Cap_Over:
  # u + 0,01 del tope: 4.800,04 × 25 % = 1.200,0100 → $1.200.01 ; el tope lo
  # recorta a $1.200.00.
  definition result.rent_paid equals $4,800.04
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Cap_Binds:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Cap_Binds:
  # 6.000,00 × 25 % = 1.500,00 > 1.200,00: el tope muerde → $1.200.00.
  definition result.rent_paid equals $6,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Individual_At:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Individual_At:
  # u del nivel de renta en individual: 40.000,00 + 6.455,00 = 46.455,00, que
  # «no superior a» deja dentro → $250.00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Individual_Over:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Individual_Over:
  # u + 0,01: 46.455,01 supera el nivel de renta → $0.00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Individual_Below:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Individual_Below:
  # u − 0,01: 46.454,99 cumple → $250.00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,454.99
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Joint_At:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Joint_At:
  # u del límite en conjunta: 46.455,00 + 15.315,00 = 61.770,00 y
  # 50.000,00 + 11.770,00 = 61.770,00 exactos → $250.00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Joint_Over:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Joint_Over:
  # u + 0,01 en conjunta: 61.770,01 → $0.00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.01
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Joint_Below:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Joint_Below:
  # u − 0,01 en conjunta: 61.769,99 → $250.00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,769.99
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Individual_Not_Extended:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Individual_Not_Extended:
  # 61.770,00 en declaración INDIVIDUAL: el incremento de 15.315 euros es solo
  # en conjunta → $0.00.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $41,770.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Joint_Extended:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Income_Limit_Joint_Extended:
  # 46.456,00 en conjunta sí cumple (límite 61.770,00) → $250.00, mientras que
  # en individual superaría el límite de 46.455,00 (§11.7 lo prueba en 46.455,01).
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,456.00
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_No_Ten_Percent_Requirement:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_No_Ten_Percent_Requirement:
  # El art. 15 bis NO exige que el alquiler exceda del 10 % de las rentas: con
  # renta 10.000,00 el 10 % serían 1.000,00 y el alquiler es de 500,00, que en
  # el art. 15 no deduciría nada. Aquí 500,00 × 25 % = $125.00.
  definition result.rent_paid equals $500.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Joint_Does_Not_Double_Cap:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Joint_Does_Not_Double_Cap:
  # Conjunta: renta 40.000,00 + 5.000,00 = 45.000,00 y 10.000,00 × 25 % =
  # 2.500,00 se recortan al tope de 1.200,00 por contribuyente → $1.200.00, no
  # 2.400,00.
  definition result.rent_paid equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $1,200.00
```

## 12. Scope 2 — `$0`, redondeo del medio céntimo y datos fuera de dominio

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Rent_Zero:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Rent_Zero:
  # Frontera inferior del importe: 0,00 × 25 % = 0,00 → $0.00.
  definition result.rent_paid equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Rent_One_Cent:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Rent_One_Cent:
  # 0,01 × 25 % = 0,0025 → $0.00 (el céntimo más próximo es cero).
  definition result.rent_paid equals $0.01
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Rounding_Half_Up:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Rounding_Half_Up:
  # Empate exacto en el medio céntimo: 100,02 × 25 % = 25,005 y la mitad va
  # hacia arriba (ADR 003 §3.d.1) → $25.01, no 25,00.
  definition result.rent_paid equals $100.02
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $25.01
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Rounding_Half_Up_Second:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Rounding_Half_Up_Second:
  # Otro empate: 100,06 × 25 % = 25,015 → $25.02.
  definition result.rent_paid equals $100.06
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $25.02
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Zero_Base:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Zero_Base:
  # Las dos bases a cero: 0,00 no es superior a 46.455,00, así que el requisito
  # de renta se cumple y 1.000,00 × 25 % = $250.00. El *scope* del art. 15 bis
  # no divide por ninguna base: no hay cociente que blindar.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Negative_Rent_Paid:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Negative_Rent_Paid:
  # Cantidad satisfecha negativa: −1.000,00 × 25 % = −250,00, acotado en $0.00
  # (ADR 003 §4.1, regla de las deducciones).
  definition result.rent_paid equals -$1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA08_Deed_Negative_General_Base:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_Oracle_Canarias_W2CA08_Deed_Negative_General_Base:
  # Base imponible general negativa: −1.000,00 no es superior a 46.455,00 y
  # 1.000,00 × 25 % = $250.00 (el signo de la base se conserva, ADR 003 §4.1).
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $250.00
```

## 13. Qué cubre este fichero, clase por clase

| Clase de entrada | Evidencia | Casos |
| :--- | :--- | :--- |
| `negative_money` | importes negativos literales `-$100.00`, `-$1,000.00` | §4.8, §9.1, §9.2, §12.6, §12.7 |
| `zero_divisor` | `definition result.general_tax_base equals $0.00` con la renta neta a cero, que es el umbral del 10 % (el *scope* del art. 15 no divide por ninguna base; el 15 bis tampoco) | §3.1, §3.2, §4.8, §12.5 |
| `boundary_dates` | nacimientos `\|1984-02-29\|`, `\|1986-02-28\|` / `\|1986-03-01\|` y `\|1951-02-28\|` / `\|1951-03-01\|` con devengo `\|2026-02-28\|`, y `\|2026-02-27\|` como día anterior | §10 |
| `empty_and_singleton_list` | **no aplica**: la `catala-metadata` congelada no declara ninguna entrada de tipo lista | — |

Umbrales del backlog cubiertos: `$740.00` (§5), `$760.00` (§6), `$1,200.00` (§11), `$46,455.00` y
`$15,315.00` y `$61,770.00` (§7 y §11), `10 %` (§4), `24 %` (§3), `25 %` (§11), `40 años` (§6.1, §6.2
y §10) y `75 años` (§6.3, §6.4 y §10). Cada umbral en dinero se prueba en `u − 0,01`, `u` y `u + 0,01`,
y `$0` en `$0` y `$0.01` (§3.1, §3.2, §12.1, §12.2).
