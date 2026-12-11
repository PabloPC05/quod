> Using Cantabria_young_home_acquisition_deduction
> Using Fiscal_types

# Tests de frontera — W2-CB-10. Deducciones por adquisición o rehabilitación de vivienda habitual
# y por depósitos en cuentas para menores de 36 años (art. 2.19)

Los umbrales del ticket se prueban en `u-0.01`, `u` y `u+0.01` con el valor que el texto legal les
da. El 15 % no es un umbral de comparación sino el tipo aplicable: se prueba en su valor exacto
—1.000 euros de base dan 150,00—. Los 36 años se prueban con la edad cumplida a la fecha de
devengo: 35 años y 364 días (da derecho), 36 años justo el día del devengo (no da derecho) y 36
años y un día. Los dos umbrales de base liquidable se prueban en `22.945,99 / 22.946,00 / 22.946,01`
en tributación individual y en `31.484,99 / 31.485,00 / 31.485,01` en tributación conjunta, leídos
como «sea inferior a», es decir `<` (ADR 003 §1.1). El `$0` se prueba en `$0.00` y en `$0.01`. Las
dos bases máximas —9.000 euros en el apartado 1 y 6.000 en el apartado 2— se prueban por su valor
exacto y por encima: acotan la base antes del 15 %, no la cuota, de modo que un céntimo por encima
del tope no cambia el resultado y solo una base claramente superior muestra el tope actuando.

Los importes esperados están calculados a mano desde el texto de los dos apartados, sin ejecutar el
módulo. La cadena es `15 % × min(base; 9.000 o 6.000)`, con una sola conversión a `money` al final y
el resultado acotado en `$0` (ADR 003 §3.d.1 y §4.1); los requisitos de edad y de base liquidable
del párrafo final son condición de derecho, no del importe, y su incumplimiento deja `$0.00`.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con cantidades satisfechas y
depósitos negativos que dejan la deducción en `$0.00` (ADR 003 §4.1 y §4.4) y con una base
liquidable negativa después del mínimo, que cumple el límite sin recortarse y sí da derecho a la
deducción; y `boundary_dates`, con nacimientos el 31 de diciembre —el aniversario cae en la propia
fecha de devengo—, el 1 de enero —el día anterior al aniversario— y el 29 de febrero de un año
bisiesto, con la fecha de devengo del 31 de diciembre de 2026.

## Artículo 2.19.1. Adquisición o rehabilitación de vivienda habitual

```catala
#[test]
declaration scope Test_W2CB10_1_Base_Cero:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Base_Cero:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $0
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Base en `$0`: el 15 % de cero son 0,00 euros: la deducción no llega al céntimo.
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Base_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Base_Un_Centimo:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $0.01
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Un céntimo de base: el 15 % son 0,0015 euros, que la conversión única a `money` redondea a 0,00
  # (ADR 003 §3.d.1).
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Tipo_Quince_Por_Ciento:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Tipo_Quince_Por_Ciento:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Tipo del art. 2.19.1 en su valor exacto: el 15 % de 1.000 euros son 150,00, muy por debajo de
  # la base máxima.
  assertion result.young_home_acquisition_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Edad_Umbral_Menos_Un_Dia:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Edad_Umbral_Menos_Un_Dia:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Frontera de los treinta y seis años, lado que da derecho: el 31 de diciembre de 2026 el
  # contribuyente ha cumplido treinta y cinco años y falta un día para el aniversario, así que es
  # «menor de treinta y seis años a fecha de devengo» (ADR 003 §1.3).
  assertion result.young_home_acquisition_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Edad_Umbral_Exacto:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Edad_Umbral_Exacto:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # El aniversario cae en la propia fecha de devengo: treinta y seis años cumplidos ese día, y el
  # texto pide «menores de treinta y seis», de modo que no hay derecho a la deducción (ADR 003
  # §1.1 y §1.3).
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Edad_Umbral_Mas_Un_Dia:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Edad_Umbral_Mas_Un_Dia:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1990-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Treinta y seis años y un día a la fecha de devengo: fuera del supuesto de hecho, sin deducción.
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Nacido_El_29_De_Febrero:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Nacido_El_29_De_Febrero:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Nacido el 29 de febrero de un año bisiesto: el aniversario se recorta al 28 de febrero en los
  # años no bisiestos (`Fiscal_types.CompletedAge`, ADR 001 y ADR 003 §1.3). El 31 de diciembre de
  # 2026 ha cumplido treinta y cuatro años, así que da derecho a la deducción.
  assertion result.young_home_acquisition_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Umbral_Individual_Menos_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Umbral_Individual_Menos_Un_Centimo:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  definition result.filing_mode equals Individual
  # Un céntimo por debajo de 22.946 euros: el requisito del párrafo final se cumple y la deducción
  # es el 15 % de 1.000 euros.
  assertion result.young_home_acquisition_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Umbral_Individual_Exacto:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Umbral_Individual_Exacto:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946
  definition result.filing_mode equals Individual
  # «Sea inferior a 22.946 euros» es `<`: el valor exacto queda fuera y no hay deducción (ADR 003
  # §1.1).
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Umbral_Individual_Mas_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Umbral_Individual_Mas_Un_Centimo:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  definition result.filing_mode equals Individual
  # Un céntimo por encima del umbral individual: sin derecho a la deducción.
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Umbral_Conjunto_Menos_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Umbral_Conjunto_Menos_Un_Centimo:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  definition result.filing_mode equals Joint
  # En tributación conjunta el umbral es 31.485 euros y no 22.946: una base liquidable de 31.484,99
  # euros, que en individual quedaría muy por encima del límite, aquí sí da derecho.
  assertion result.young_home_acquisition_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Umbral_Conjunto_Exacto:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Umbral_Conjunto_Exacto:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485
  definition result.filing_mode equals Joint
  # El umbral conjunto exacto queda fuera por la desigualdad estricta del texto.
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Umbral_Conjunto_Mas_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Umbral_Conjunto_Mas_Un_Centimo:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  definition result.filing_mode equals Joint
  # Un céntimo por encima del umbral conjunto: sin derecho a la deducción.
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Base_Maxima_Exacta:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Base_Maxima_Exacta:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $9,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Base máxima del apartado 1 en su valor exacto: el 15 % de 9.000 euros son 1.350,00.
  assertion result.young_home_acquisition_deduction = $1,350.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Base_Maxima_Superada:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Base_Maxima_Superada:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $9,500
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # 9.500 euros de cantidades satisfechas: la base se acota en 9.000 y la deducción no pasa de
  # 1.350,00, en lugar de los 1.425,00 del 15 % sin tope.
  assertion result.young_home_acquisition_deduction = $1,350.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Base_Por_Debajo_Del_Tope:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Base_Por_Debajo_Del_Tope:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $8,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Base por debajo del tope: el 15 % de 8.000 euros son 1.200,00.
  assertion result.young_home_acquisition_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Base_Negativa:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Base_Negativa:
  definition result.acquisition_or_rehabilitation_expenses_paid equals -$1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Cantidad satisfecha negativa, fuera de dominio del llamador (ADR 003 §4.4): el suelo en `$0` de
  # toda deducción en cuota impide que la deducción sea negativa (ADR 003 §4.1).
  assertion result.young_home_acquisition_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_1_Base_Liquidable_Negativa:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_W2CB10_1_Base_Liquidable_Negativa:
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals -$1,000
  definition result.filing_mode equals Individual
  # Base liquidable negativa después del mínimo: la renta no se recorta para comparar (ADR 003
  # §4.1) y cumple el límite del párrafo final, de modo que la deducción es el 15 % de 1.000 euros.
  assertion result.young_home_acquisition_deduction = $150.00
```

## Artículo 2.19.2. Depósitos en cuentas en entidades de crédito con convenio

```catala
#[test]
declaration scope Test_W2CB10_2_Base_Cero:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Base_Cero:
  definition result.deposits_in_qualifying_accounts equals $0
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Sin depósitos no hay base: 15 % de 0 son 0,00.
  assertion result.young_home_deposit_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Base_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Base_Un_Centimo:
  definition result.deposits_in_qualifying_accounts equals $0.01
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Un céntimo depositado: el 15 % son 0,0015 euros, que la conversión única a `money` lleva a
  # 0,00 (ADR 003 §3.d.1).
  assertion result.young_home_deposit_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Tipo_Quince_Por_Ciento:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Tipo_Quince_Por_Ciento:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Tipo del art. 2.19.2 en su valor exacto: 15 % de 1.000 euros son 150,00.
  assertion result.young_home_deposit_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Edad_Umbral_Menos_Un_Dia:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Edad_Umbral_Menos_Un_Dia:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Treinta y cinco años y un día menos de treinta y seis: el contribuyente es «menor de treinta y
  # seis años a fecha de devengo» y da derecho al 15 % de lo depositado.
  assertion result.young_home_deposit_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Edad_Umbral_Exacto:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Edad_Umbral_Exacto:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Treinta y seis años cumplidos justo en la fecha de devengo: fuera del supuesto de hecho del
  # apartado 2, sin deducción.
  assertion result.young_home_deposit_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Umbral_Individual_Menos_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Umbral_Individual_Menos_Un_Centimo:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  definition result.filing_mode equals Individual
  # Un céntimo por debajo del umbral individual del párrafo quinto: se cumple el requisito.
  assertion result.young_home_deposit_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Umbral_Individual_Exacto:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Umbral_Individual_Exacto:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946
  definition result.filing_mode equals Individual
  # 22.946,00 euros exactos: «sea inferior a» es `<` y el requisito no se cumple (ADR 003 §1.1).
  assertion result.young_home_deposit_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Umbral_Individual_Mas_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Umbral_Individual_Mas_Un_Centimo:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  definition result.filing_mode equals Individual
  # Un céntimo por encima del umbral individual: sin deducción.
  assertion result.young_home_deposit_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Umbral_Conjunto_Menos_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Umbral_Conjunto_Menos_Un_Centimo:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  definition result.filing_mode equals Joint
  # El umbral conjunto es 31.485 euros: una base de 31.484,99 euros sí da derecho en conjunta.
  assertion result.young_home_deposit_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Umbral_Conjunto_Exacto:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Umbral_Conjunto_Exacto:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485
  definition result.filing_mode equals Joint
  # El umbral conjunto exacto queda fuera por la desigualdad estricta.
  assertion result.young_home_deposit_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Umbral_Conjunto_Mas_Un_Centimo:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Umbral_Conjunto_Mas_Un_Centimo:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  definition result.filing_mode equals Joint
  # Un céntimo por encima del umbral conjunto: sin deducción.
  assertion result.young_home_deposit_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Base_Maxima_Exacta:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Base_Maxima_Exacta:
  definition result.deposits_in_qualifying_accounts equals $6,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Base máxima del apartado 2 en su valor exacto: el 15 % de 6.000 euros son 900,00.
  assertion result.young_home_deposit_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Base_Maxima_Superada:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Base_Maxima_Superada:
  definition result.deposits_in_qualifying_accounts equals $6,500
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # 6.500 euros depositados: la base se acota en 6.000 y la deducción no pasa de 900,00, en lugar
  # de los 975,00 del 15 % sin tope.
  assertion result.young_home_deposit_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Base_Por_Debajo_Del_Tope:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Base_Por_Debajo_Del_Tope:
  definition result.deposits_in_qualifying_accounts equals $5,500
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Base por debajo del tope: el 15 % de 5.500 euros son 825,00.
  assertion result.young_home_deposit_deduction = $825.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Base_Negativa:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Base_Negativa:
  definition result.deposits_in_qualifying_accounts equals -$1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000
  definition result.filing_mode equals Individual
  # Depósito negativo, fuera de dominio del llamador (ADR 003 §4.4): el suelo en `$0` deja la
  # deducción en 0,00 (ADR 003 §4.1).
  assertion result.young_home_deposit_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB10_2_Base_Liquidable_Negativa:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_W2CB10_2_Base_Liquidable_Negativa:
  definition result.deposits_in_qualifying_accounts equals $1,000
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals -$1,000
  definition result.filing_mode equals Individual
  # Base liquidable negativa después del mínimo: cumple el requisito sin recortarse (ADR 003 §4.1)
  # y la deducción es el 15 % de 1.000 euros.
  assertion result.young_home_deposit_deduction = $150.00
```
