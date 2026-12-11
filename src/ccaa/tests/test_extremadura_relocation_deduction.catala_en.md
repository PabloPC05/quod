> Using Extremadura_relocation_deduction

# Tests de frontera — W2-EX-12. Deducción por traslado de la residencia habitual a Extremadura (art. 11 sexies)

Los importes esperados están calculados a mano desde el texto del art. 11 sexies, sin ejecutar el
módulo. La deducción es el 50 % de la cuota íntegra autonómica en el período impositivo del traslado
y en los dos siguientes (art. 11 sexies.1) y se eleva al 75 % cuando el contribuyente tiene menos de
36 años a la fecha del devengo (art. 11 sexies.2).

**El único umbral del ticket son los 36 años de edad.** La edad cumplida es un `integer`, así que la
frontera no se prueba con céntimos sino con los enteros contiguos —35, 36 y 37— a una misma fecha de
devengo, que es lo que el protocolo pide con `u - 0,01`, `u` y `u + 0,01` cuando la magnitud no admite
decimales. «Menos de 36 años» es `completed_age < 36` (ADR 003 §1.1, fila «menor de N años»), de modo
que los 36 años exactos quedan fuera del incremento y aplican el 50 %.

| Umbral del texto | Valor de dentro (75 %) | Valor exacto (50 %) | Valor de fuera (50 %) |
| :--- | :--- | :--- | :--- |
| «menos de 36 años a la fecha del devengo» (art. 11 sexies.2), en años cumplidos | 35 años | 36 años | 37 años |

El suelo en `$0` se fija en los dos extremos que pide el protocolo: deducciones en `$0.00` (cuota
íntegra autonómica de `$0` y requisitos del art. 11 sexies.1 incumplidos) y deducciones en `$0.01`
(una cuota íntegra autonómica de un céntimo, que ya genera un céntimo de deducción).

Las dos clases de entrada del ticket se cubren así: `negative_money` con una cuota íntegra autonómica
negativa, que el módulo acota en `$0` porque la deducción es una minoración (ADR 003 §4.1), y
`boundary_dates` con el 29 de febrero de un año bisiesto —nacido el 29 de febrero, el aniversario de
un año no bisiesto se recorta al 28 de febrero, de modo que |2024-02-28| deja la edad en 35 años y
|2024-02-29| en 36— y con el fin de año |2026-12-31| como fecha de devengo de todos los casos.

**Lo que el módulo no puede probar.** El traslado por causas familiares, personales o profesionales
—o con gasto o inversión de naturaleza no empresarial—, el cómputo del traslado del art. 72 LIRPF y
la permanencia de tres años entran agregados en `relocation_requirements_met` por la
`catala-metadata` congelada (ADR 003 §4.2). El ejercicio de la ventana lo controla el llamador: el
`scope` no recibe la fecha del traslado (nota 5). La regularización del art. 11 sexies.3 opera sobre
una liquidación posterior y no condiciona el importe del devengo (nota 7).

## 1. Art. 11 sexies.2. La edad a la fecha de devengo: 36 años

```catala
#[test]
declaration scope Test_W2EX12_Coder_Edad_Treinta_Y_Cinco:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Edad_Treinta_Y_Cinco:
  # Art. 11 sexies.2: nacido el 1 de enero de 1991, a la fecha de devengo |2026-12-31| el
  # contribuyente tiene 35 años cumplidos, un año por debajo del umbral: aplica el 75 %. Con una
  # cuota íntegra autonómica de 10.000,00 euros, 0,75 × 10.000,00 = 7.500,00 euros.
  definition result.regional_gross_tax equals $10,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Edad_Treinta_Y_Seis_Exacta:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Edad_Treinta_Y_Seis_Exacta:
  # Art. 11 sexies.2: «menos de 36 años» es `<` (ADR 003 §1.1). Nacido el 31 de diciembre de 1990,
  # el contribuyente cumple los 36 años precisamente el día de devengo |2026-12-31| y el valor
  # exacto del umbral queda fuera del incremento: aplica el 50 %, 0,50 × 10.000,00 = 5.000,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Edad_Treinta_Y_Siete:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Edad_Treinta_Y_Siete:
  # Art. 11 sexies.2: nacido el 31 de diciembre de 1989, a la fecha de devengo |2026-12-31| el
  # contribuyente tiene 37 años cumplidos, por encima del umbral: aplica el 50 %,
  # 0,50 × 10.000,00 = 5.000,00 euros.
  definition result.regional_gross_tax equals $10,000.00
  definition result.taxpayer_birth_date equals |1989-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Edad_Un_Dia_Antes_Del_Aniversario:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Edad_Un_Dia_Antes_Del_Aniversario:
  # Art. 11 sexies.2 y art. 61.3.ª LIRPF: la edad se mide a la fecha de devengo. Nacido el 1 de
  # enero de 1990, el día |2025-12-31| todavía no ha cumplido los 36 años —el aniversario es el día
  # siguiente—, así que aplica el 75 %: 0,75 × 10.000,00 = 7.500,00 euros.
  definition result.regional_gross_tax equals $10,000.00
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Edad_El_Dia_Del_Aniversario:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Edad_El_Dia_Del_Aniversario:
  # Art. 11 sexies.2: el mismo contribuyente del caso anterior, con la fecha de devengo trasladada
  # al día de su aniversario |2026-01-01|, ya tiene 36 años cumplidos y pasa al 50 %:
  # 0,50 × 10.000,00 = 5.000,00 euros.
  definition result.regional_gross_tax equals $10,000.00
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2026-01-01|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $5,000.00
```

## 2. Art. 11 sexies.2. El aniversario del 29 de febrero (`boundary_dates`)

```catala
#[test]
declaration scope Test_W2EX12_Coder_Edad_Nacido_En_Bisiesto_Vigilia:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Edad_Nacido_En_Bisiesto_Vigilia:
  # Art. 11 sexies.2 y `Fiscal_types.CompletedAge`: nacido el 29 de febrero de 1988, el aniversario
  # de 2024 existe —es bisiesto— y cae el |2024-02-29|. En la vigilia, |2024-02-28|, el
  # contribuyente tiene 35 años cumplidos y aplica el 75 %: 0,75 × 10.000,00 = 7.500,00 euros.
  definition result.regional_gross_tax equals $10,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-28|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Edad_Nacido_En_Bisiesto_Aniversario:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Edad_Nacido_En_Bisiesto_Aniversario:
  # Art. 11 sexies.2: el mismo contribuyente nacido el 29 de febrero de 1988, con la fecha de
  # devengo en el |2024-02-29|, cumple los 36 años y queda fuera del incremento: aplica el 50 %,
  # 0,50 × 10.000,00 = 5.000,00 euros.
  definition result.regional_gross_tax equals $10,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $5,000.00
```

## 3. Art. 11 sexies.1. Requisitos del traslado y suelo en `$0`

```catala
#[test]
declaration scope Test_W2EX12_Coder_Requisitos_No_Cumplidos:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Requisitos_No_Cumplidos:
  # Art. 11 sexies.1: sin traslado por las causas del precepto, o sin la permanencia de tres años, no
  # hay supuesto de hecho. El contribuyente tiene 31 años y la cuota íntegra autonómica es holgada,
  # pero el requisito no concurre y la deducción es 0,00 euros.
  definition result.regional_gross_tax equals $10,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals false
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Cuota_Cero:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Cuota_Cero:
  # Art. 11 sexies.1: el porcentaje de una cuota íntegra autonómica de $0 es $0. Con los requisitos
  # cumplidos y el contribuyente por debajo de los 36 años, la deducción es 0,00 euros.
  definition result.regional_gross_tax equals $0.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Cuota_Un_Centimo:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Cuota_Un_Centimo:
  # Art. 11 sexies.2: el suelo del protocolo en $0,01. Un céntimo de cuota íntegra autonómica al
  # 75 % son 0,0075 euros, que redondean al céntimo más próximo: 0,01 euros.
  definition result.regional_gross_tax equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Cuota_Negativa:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Cuota_Negativa:
  # ADR 003 §4.1: la deducción en cuota es una minoración y nunca es negativa. Una cuota íntegra
  # autonómica negativa es un dato fuera de dominio del llamador y el importe se acota en $0:
  # -0,50 × 1.234,56 se queda en 0,00 euros.
  definition result.regional_gross_tax equals -$1,234.56
  definition result.taxpayer_birth_date equals |1989-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.00
```

## 4. Art. 11 sexies.1 y 11 sexies.2. Un solo redondeo sobre la cuota

```catala
#[test]
declaration scope Test_W2EX12_Coder_Redondeo_Unico_Al_Setenta_Y_Cinco:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Redondeo_Unico_Al_Setenta_Y_Cinco:
  # ADR 003 §3.d: la cadena se arrastra exacta y se redondea una sola vez al céntimo más próximo.
  # 0,75 × 1.000,03 = 750,0225, que redondea a 750,02 euros: el producto de un `money` por un
  # coeficiente `decimal` es la única operación de la cadena, así que no hay segundo redondeo que
  # pueda desplazar el céntimo.
  definition result.regional_gross_tax equals $1,000.03
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $750.02
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Redondeo_Unico_Al_Cincuenta:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Redondeo_Unico_Al_Cincuenta:
  # ADR 003 §3.d y §4.1: con el 50 % sobre una cuota de 5 céntimos, 0,50 × 0,05 = 0,025 euros, que
  # redondea al céntimo más próximo (mitad al alza) y da 0,03 euros. La fracción de céntimo es real y
  # el resultado no es ni el suelo ni el importe de partida.
  definition result.regional_gross_tax equals $0.05
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $0.03
```

## 5. Art. 11 sexies.1. La edad se recalcula en cada ejercicio de la ventana

```catala
#[test]
declaration scope Test_W2EX12_Coder_Ventana_Primer_Ejercicio:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Ventana_Primer_Ejercicio:
  # Arts. 11 sexies.1 y 11 sexies.2: el derecho dura el año del traslado y los dos siguientes, y en
  # cada uno de ellos la edad se mide a su propia fecha de devengo (Manual práctico de Renta 2025).
  # Nacido el 1 de enero de 1991, en el devengo |2026-12-31| tiene 35 años y aplica el 75 %:
  # 0,75 × 20.000,00 = 15.000,00 euros.
  definition result.regional_gross_tax equals $20,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $15,000.00
```

```catala
#[test]
declaration scope Test_W2EX12_Coder_Ventana_Tercer_Ejercicio:
  output result scope Extremadura_relocation_deduction.ExtremaduraRelocationDeduction

scope Test_W2EX12_Coder_Ventana_Tercer_Ejercicio:
  # Arts. 11 sexies.1 y 11 sexies.2: el mismo contribuyente en el tercer ejercicio de la ventana
  # —devengo |2028-12-31|, 37 años cumplidos— ya no está en el tramo del 75 % y aplica el 50 % sobre
  # la misma cuota: 0,50 × 20.000,00 = 10.000,00 euros. El requisito de edad no se congela en el
  # ejercicio del traslado.
  definition result.regional_gross_tax equals $20,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2028-12-31|
  definition result.relocation_requirements_met equals true
  assertion result.relocation_deduction = $10,000.00
```
