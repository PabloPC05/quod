> Using Catalonia_master_loan_and_multipayer_deductions

# Tests (Coder) — W2-CT-07. Intereses de préstamos de máster y doctorado y diferencia de cuotas por más de un pagador (arts. 612-5 y 612-10)

El único umbral en dinero del ticket es `$0`, el suelo de la diferencia de cuotas del art. 612-10.1
(«siempre que la diferencia sea positiva»), y se prueba en los tres puntos de la tabla del backlog:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$0.00` | art. 612-10.1, «siempre que la diferencia sea positiva» | `-$0.01`, `$0.00` y `$0.01` |

«Positiva» es `>` estricto sobre `$0` (ADR 003 §1.1 y §1.2): con una diferencia de 0,00 euros no hay
deducción y con 0,01 euros sí; la diferencia negativa tampoco devenga nada y no se compensa. El
art. 612-5 no tiene umbral ni tope, así que su frontera es el suelo en cero de la deducción (ADR 003
§4.1), que se prueba en `$0.00` y en `$0.01` de intereses.

La clase de entrada del ticket, `negative_money`, se cubre por los dos lados: intereses pagados
negativos —`-$0.01` y `-$1,000.00`, que el suelo deja en `$0.00` en lugar de restar de la cuota— y
cuotas íntegras negativas, fuera de la precondición del llamador (ninguna cuota es negativa), que no
inventan una deducción: una cuota autonómica negativa frente a una estatal de `$0.00` da una diferencia
negativa y, por tanto, `$0.00`.

Ninguna de las dos deducciones tiene tipo porcentual: el art. 612-5 deduce «el importe de los intereses
pagados» y el art. 612-10 «el importe que resulte de restar» las dos cuotas, de modo que los casos de
importe comprueban que la salida es el importe íntegro y no un porcentaje suyo ni un importe recortado
por un tope que el texto no fija. Los importes están calculados a mano desde los arts. 612-5 y 612-10.

## 1. Art. 612-5 — el importe íntegro de los intereses, sin tipo ni tope

```catala
#[test]
declaration scope Test_W2CT07_Art612_5_Interes_Cero:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction

scope Test_W2CT07_Art612_5_Interes_Cero:
  # Art. 612-5.1: sin intereses pagados no hay importe que deducir.
  # -- ageur_loan_interest_paid: $0.00
  definition result.ageur_loan_interest_paid equals $0.00
  assertion result.master_loan_interest_deduction = $0.00
  # El céntimo vecino por arriba no se confunde con el suelo.
  assertion result.master_loan_interest_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_5_Interes_Un_Centimo:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction

scope Test_W2CT07_Art612_5_Interes_Un_Centimo:
  # Art. 612-5.1: el extremo superior del suelo; el importe se deduce íntegro.
  # -- ageur_loan_interest_paid: $0.01
  definition result.ageur_loan_interest_paid equals $0.01
  assertion result.master_loan_interest_deduction = $0.01
  assertion result.master_loan_interest_deduction != $0.00
  assertion result.master_loan_interest_deduction != $0.02
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_5_Interes_Negativo_Un_Centimo:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction

scope Test_W2CT07_Art612_5_Interes_Negativo_Un_Centimo:
  # ADR 003 §4.1: el suelo `$0` de toda deducción, con su céntimo vecino negativo.
  # Un interés negativo es un error de quien llama (ADR 003 §4.4).
  # -- ageur_loan_interest_paid: -$0.01
  definition result.ageur_loan_interest_paid equals -$0.01
  assertion result.master_loan_interest_deduction = $0.00
  assertion result.master_loan_interest_deduction != -$0.01
  assertion result.master_loan_interest_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_5_Interes_Negativo_Mil_Euros:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction

scope Test_W2CT07_Art612_5_Interes_Negativo_Mil_Euros:
  # El suelo no es una tolerancia de un céntimo: un importe negativo grande también se acota en cero
  # y no resta nada de la cuota.
  # -- ageur_loan_interest_paid: -$1,000.00
  definition result.ageur_loan_interest_paid equals -$1,000.00
  assertion result.master_loan_interest_deduction = $0.00
  assertion result.master_loan_interest_deduction != -$1,000.00
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_5_Importe_Integro:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction

scope Test_W2CT07_Art612_5_Importe_Integro:
  # Art. 612-5.1: «deducir el importe de los intereses pagados». Ni un 15 por 100 (185,18) ni un
  # 20 por 100 (246,91) del importe, ni un tope: 1.234,56 euros de intereses devengan 1.234,56.
  # -- ageur_loan_interest_paid: $1,234.56
  definition result.ageur_loan_interest_paid equals $1,234.56
  assertion result.master_loan_interest_deduction = $1,234.56
  assertion result.master_loan_interest_deduction != $1,234.55
  assertion result.master_loan_interest_deduction != $1,234.57
  # El importe no es un porcentaje suyo.
  assertion result.master_loan_interest_deduction != $185.18
  assertion result.master_loan_interest_deduction != $246.91
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_5_Sin_Tope_Propio:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction

scope Test_W2CT07_Art612_5_Sin_Tope_Propio:
  # Art. 612-5.1: el precepto no fija tope propio. Con 12.000 euros de intereses la deducción sigue
  # siendo el importe íntegro y no se recorta en 1.000 ni en 9.040 euros (los límites de los arts.
  # 612-3 y 612-4, que son de otras deducciones).
  # -- ageur_loan_interest_paid: $12,000.00
  definition result.ageur_loan_interest_paid equals $12,000.00
  assertion result.master_loan_interest_deduction = $12,000.00
  assertion result.master_loan_interest_deduction != $1,000.00
  assertion result.master_loan_interest_deduction != $9,040.00
```

## 2. Art. 612-10 — la diferencia positiva de cuotas

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_Diferencia_Positiva:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_Diferencia_Positiva:
  # Art. 612-10.1: 10.000,00 − 8.000,00 = 2.000,00; la diferencia es positiva y se deduce entera,
  # sin porcentaje ni tope.
  # -- regional_gross_tax: $10,000.00 (cuota íntegra autonómica, art. 73 LIRPF)
  # -- state_gross_tax: $8,000.00 (cuota íntegra estatal, arts. 62 a 66 LIRPF)
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_gross_tax equals $8,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $2,000.00
  assertion result.multiple_payers_deduction != $1,999.99
  assertion result.multiple_payers_deduction != $2,000.01
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_Diferencia_Cero:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_Diferencia_Cero:
  # Frontera del umbral `$0`: una diferencia de 0,00 euros no es positiva y no devenga deducción
  # (ADR 003 §1.1 y §1.2).
  # -- regional_gross_tax: $5,000.00
  # -- state_gross_tax: $5,000.00
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals $5,000.00
  definition result.state_gross_tax equals $5,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
  assertion result.multiple_payers_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_Diferencia_Un_Centimo:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_Diferencia_Un_Centimo:
  # El límite pertenece al tramo que cierra: con 0,01 euros la diferencia ya es positiva y se
  # deduce entera.
  # -- regional_gross_tax: $8,000.01
  # -- state_gross_tax: $8,000.00
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals $8,000.01
  definition result.state_gross_tax equals $8,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.01
  assertion result.multiple_payers_deduction != $0.00
  assertion result.multiple_payers_deduction != $0.02
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_Diferencia_Negativa_Un_Centimo:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_Diferencia_Negativa_Un_Centimo:
  # El vecino por debajo del umbral: −0,01 euros de diferencia no es una diferencia positiva, así
  # que la deducción es cero y el céntimo negativo no se arrastra.
  # -- regional_gross_tax: $7,999.99
  # -- state_gross_tax: $8,000.00
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals $7,999.99
  definition result.state_gross_tax equals $8,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
  assertion result.multiple_payers_deduction != -$0.01
  assertion result.multiple_payers_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_Diferencia_Negativa:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_Diferencia_Negativa:
  # Art. 612-10.1: «siempre que la diferencia sea positiva». Con la cuota estatal por encima de la
  # autonómica no hay deducción, y el exceso no se compensa con nada.
  # -- regional_gross_tax: $1,000.00
  # -- state_gross_tax: $5,000.00
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_gross_tax equals $5,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
  assertion result.multiple_payers_deduction != $4,000.00
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_Centimos_Exactos:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_Centimos_Exactos:
  # La resta es exacta en céntimos: no hay redondeo intermedio que pueda mover un céntimo.
  # -- regional_gross_tax: $12,371.98
  # -- state_gross_tax: $12,000.00
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals $12,371.98
  definition result.state_gross_tax equals $12,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $371.98
  assertion result.multiple_payers_deduction != $371.97
  assertion result.multiple_payers_deduction != $371.99
```

## 3. Art. 612-10.2 — la exclusión del procedimiento especial de retenciones

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_2_Procedimiento_Especial_Excluido:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_2_Procedimiento_Especial_Excluido:
  # Art. 612-10.2: «no resulta aplicable a los contribuyentes que se hayan acogido o se puedan
  # acoger al procedimiento especial de retenciones». La diferencia es positiva y generosa, y la
  # deducción es cero igualmente.
  # -- regional_gross_tax: $10,000.00
  # -- state_gross_tax: $8,000.00
  # -- special_withholding_procedure_applies: true
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_gross_tax equals $8,000.00
  definition result.special_withholding_procedure_applies equals true
  assertion result.multiple_payers_deduction = $0.00
  assertion result.multiple_payers_deduction != $0.01
  assertion result.multiple_payers_deduction != $2,000.00
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_2_Procedimiento_Especial_Descartado:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_2_Procedimiento_Especial_Descartado:
  # El booleano del apartado 2 es la única diferencia con el caso anterior: sin el procedimiento
  # especial, la misma diferencia de 2.000,00 euros se deduce entera.
  # -- regional_gross_tax: $10,000.00
  # -- state_gross_tax: $8,000.00
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_gross_tax equals $8,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $2,000.00
  assertion result.multiple_payers_deduction != $0.00
```

## 4. Clase `negative_money` — cuotas íntegras negativas

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_Cuota_Autonomica_Negativa:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_Cuota_Autonomica_Negativa:
  # Una cuota íntegra autonómica negativa está fuera de la precondición del llamador (ninguna cuota
  # es negativa) y no puede inventar una deducción: la diferencia es negativa y la salida es $0.00.
  # -- regional_gross_tax: -$1,000.00
  # -- state_gross_tax: $0.00
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals -$1,000.00
  definition result.state_gross_tax equals $0.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
  assertion result.multiple_payers_deduction != -$1,000.00
```

```catala
#[test]
declaration scope Test_W2CT07_Art612_10_Dos_Cuotas_Negativas:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Art612_10_Dos_Cuotas_Negativas:
  # Con las dos cuotas negativas la diferencia es cero: no es positiva y no hay deducción.
  # -- regional_gross_tax: -$1,500.00
  # -- state_gross_tax: -$1,500.00
  # -- special_withholding_procedure_applies: false
  definition result.regional_gross_tax equals -$1,500.00
  definition result.state_gross_tax equals -$1,500.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
  assertion result.multiple_payers_deduction != $0.01
```

## 5. Las dos deducciones son independientes

```catala
#[test]
declaration scope Test_W2CT07_Las_Dos_Deducciones_Son_Separadas:
  output master scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
  output payers scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction

scope Test_W2CT07_Las_Dos_Deducciones_Son_Separadas:
  # Los dos artículos son deducciones distintas de la cuota íntegra autonómica y el módulo no las
  # suma ni las condiciona entre sí: cada una publica su importe por separado.
  # -- ageur_loan_interest_paid: $300.00
  # -- regional_gross_tax: $9,000.00
  # -- state_gross_tax: $8,500.00
  # -- special_withholding_procedure_applies: false
  definition master.ageur_loan_interest_paid equals $300.00
  definition payers.regional_gross_tax equals $9,000.00
  definition payers.state_gross_tax equals $8,500.00
  definition payers.special_withholding_procedure_applies equals false
  assertion master.master_loan_interest_deduction = $300.00
  assertion payers.multiple_payers_deduction = $500.00
  # No se agregan en ninguna de las dos salidas.
  assertion master.master_loan_interest_deduction != $800.00
  assertion payers.multiple_payers_deduction != $800.00
```
