> Using Cantabria_new_residents_deductions

# Tests de frontera — W2-CB-16. Deducción por inversiones de nuevos contribuyentes procedentes del
# extranjero y deducción para compensar los gastos de desplazamiento y permanencia de nuevos
# residentes (arts. 2.15 y 2.16)

Los umbrales que el texto legal no deja en el importe —los cinco años sin residencia en España del
art. 2.15.2.d), los seis años de mantenimiento de la inversión del art. 2.15.2.c), el 40 % del
capital social o de los derechos de voto del art. 2.15.2.b), los cuatro años sin residencia habitual
en Cantabria del art. 2.16.1.a) y los tres años de mantenimiento de la residencia del art. 2.16.1.b)—
llegan ya depurados en `requirements_met` (ADR 003 §4.2): este `scope` recibe el hecho acreditado y
no ve años ni porcentajes de participación. Los dos casos con el requisito incumplido dejan escrito,
en su comentario, qué valor del umbral representa el lado que falla. El 20 % del art. 2.15.1 y el
10 % y el 25 % del art. 2.16.4 sí se prueban en el importe: cada tipo se fija en el céntimo exacto que
produce —`u - 0.01`, `u` y `u + 0.01` sobre la deducción resultante— y en los dos topes del art.
2.16.4, que son importes legales de 1.000 y 1.500 euros.

Los importes esperados están calculados a mano desde el texto de los dos preceptos, sin ejecutar el
módulo: el 20 % del valor de adquisición sin tope, el 10 % —o el 25 % si el traslado es laboral— de
los gastos con el tope de 1.000 o de 1.500 euros, una sola conversión a `money` al final (ADR 003
§3.d.1) y el suelo en `$0` (ADR 003 §4.1).

La clase de entrada del ticket se cubre así: `negative_money`, con un valor de adquisición negativo
y unos gastos negativos —el suelo en `$0` impide que la deducción en cuota minore más que cero—, en
los dos `scope` y en las dos variantes del art. 2.16.4.

## Artículo 2.15. Deducción por inversiones de nuevos contribuyentes procedentes del extranjero

```catala
#[test]
declaration scope Test_W2CB16_1_Sin_Requisitos:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_W2CB16_1_Sin_Requisitos:
  definition result.acquired_assets_value equals $1,000.00
  definition result.requirements_met equals false
  # Requisitos del art. 2.15.2 y 2.15.4 incumplidos: la participación supera el 40 % del capital
  # social —el caso representa el 40,01 %, el lado que falla del umbral— y no se acreditan los cinco
  # años sin residencia en España ni los seis de mantenimiento de la inversión. Sin derecho a la
  # deducción, la salida es 0,00 aunque el 20 % de la base sean 200,00.
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB16_1_Valor_Cero:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_W2CB16_1_Valor_Cero:
  definition result.acquired_assets_value equals $0.00
  definition result.requirements_met equals true
  # Frontera inferior del importe en `$0`: el 20 % de 0,00 es 0,00 y la deducción no se inventa
  # cuantía alguna.
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB16_1_Valor_Un_Centimo:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_W2CB16_1_Valor_Un_Centimo:
  definition result.acquired_assets_value equals $0.01
  definition result.requirements_met equals true
  # Primer céntimo de base: el 20 % de 0,01 son 0,002 y la conversión única a `money` redondea a
  # 0,00 (ADR 003 §3.d.1), no a un céntimo de deducción.
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB16_1_Veinte_Por_Ciento_Frontera_Baja:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_W2CB16_1_Veinte_Por_Ciento_Frontera_Baja:
  definition result.acquired_assets_value equals $999.95
  definition result.requirements_met equals true
  # Frontera del 20 % un céntimo por debajo: 20 % de 999,95 son 199,99 exactos, el importe que
  # queda justo bajo la deducción redonda de 200,00.
  assertion result.foreign_new_taxpayer_investment_deduction = $199.99
```
```catala
#[test]
declaration scope Test_W2CB16_1_Veinte_Por_Ciento_Exacto:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_W2CB16_1_Veinte_Por_Ciento_Exacto:
  definition result.acquired_assets_value equals $1,000.00
  definition result.requirements_met equals true
  # El 20 % del art. 2.15.1 en su valor exacto: 20 % de 1.000,00 son 200,00.
  assertion result.foreign_new_taxpayer_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2CB16_1_Veinte_Por_Ciento_Frontera_Alta:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_W2CB16_1_Veinte_Por_Ciento_Frontera_Alta:
  definition result.acquired_assets_value equals $1,000.05
  definition result.requirements_met equals true
  # Frontera del 20 % un céntimo por encima: 20 % de 1.000,05 son 200,01 exactos.
  assertion result.foreign_new_taxpayer_investment_deduction = $200.01
```
```catala
#[test]
declaration scope Test_W2CB16_1_Redondeo_Unico:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_W2CB16_1_Redondeo_Unico:
  definition result.acquired_assets_value equals $1,234.57
  definition result.requirements_met equals true
  # Un solo redondeo (ADR 003 §3.d.1): 20 % de 1.234,57 son 246,914 y la conversión única al céntimo
  # más próximo lleva la deducción a 246,91.
  assertion result.foreign_new_taxpayer_investment_deduction = $246.91
```
```catala
#[test]
declaration scope Test_W2CB16_1_Valor_Negativo:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_W2CB16_1_Valor_Negativo:
  definition result.acquired_assets_value equals -$1,000.00
  definition result.requirements_met equals true
  # `negative_money`: un valor de adquisición negativo es un dato fuera de dominio del llamador y
  # el 20 % daría -200,00; el suelo en `$0` del ADR 003 §4.1 deja la deducción en 0,00 porque una
  # deducción en cuota nunca minora negativamente.
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```

## Artículo 2.16. Deducción para compensar los gastos de desplazamiento y permanencia de nuevos residentes

```catala
#[test]
declaration scope Test_W2CB16_2_Sin_Requisitos:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Sin_Requisitos:
  definition result.relocation_expenses_paid equals $5,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals false
  # Condiciones del art. 2.16.1 incumplidas: el contribuyente tuvo su residencia habitual en
  # Cantabria dentro de los cuatro años anteriores —el caso representa el traslado a los 3,99 años,
  # el lado que falla del umbral— y no acredita los tres años de mantenimiento. Sin derecho a la
  # deducción la salida es 0,00 aunque el 10 % de los gastos sean 500,00.
  assertion result.new_resident_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Gastos_Cero:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Gastos_Cero:
  definition result.relocation_expenses_paid equals $0.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # Frontera inferior del importe en `$0`: sin gastos que compensar, la deducción es 0,00.
  assertion result.new_resident_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Primer_Centimo:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Primer_Centimo:
  definition result.relocation_expenses_paid equals $0.01
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # Primer céntimo de gasto: el 10 % de 0,01 son 0,001 y la conversión única a `money` redondea a
  # 0,00 (ADR 003 §3.d.1).
  assertion result.new_resident_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Diez_Por_Ciento:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Diez_Por_Ciento:
  definition result.relocation_expenses_paid equals $5,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # Art. 2.16.4.a): «Con carácter general, el 10 por 100 de los gastos»; 10 % de 5.000,00 son
  # 500,00, por debajo del tope de 1.000 euros.
  assertion result.new_resident_relocation_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Tope_General_Frontera_Baja:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Tope_General_Frontera_Baja:
  definition result.relocation_expenses_paid equals $9,999.90
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # Tope del art. 2.16.4.a) —«con un máximo anual de 1000 euros»— un céntimo por debajo: 10 % de
  # 9.999,90 son 999,99, todavía sin recortar.
  assertion result.new_resident_relocation_deduction = $999.99
```
```catala
#[test]
declaration scope Test_W2CB16_2_Tope_General_Exacto:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Tope_General_Exacto:
  definition result.relocation_expenses_paid equals $10,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # El tope del art. 2.16.4.a) en su valor exacto: 10 % de 10.000,00 son 1.000,00 y `Money.min` no
  # recorta nada.
  assertion result.new_resident_relocation_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Tope_General_Frontera_Alta:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Tope_General_Frontera_Alta:
  definition result.relocation_expenses_paid equals $10,000.10
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # Tope del art. 2.16.4.a) un céntimo por encima: 10 % de 10.000,10 son 1.000,01 y el tope los
  # recorta a los 1.000,00 legales.
  assertion result.new_resident_relocation_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Tope_General_Muy_Por_Encima:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Tope_General_Muy_Por_Encima:
  definition result.relocation_expenses_paid equals $20,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # El tope es un importe legal y no un porcentaje: 10 % de 20.000,00 son 2.000,00 y la deducción se
  # queda en los 1.000,00 del art. 2.16.4.a).
  assertion result.new_resident_relocation_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Veinticinco_Por_Ciento:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Veinticinco_Por_Ciento:
  definition result.relocation_expenses_paid equals $2,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  # Art. 2.16.4.b): «Cuando el traslado sea por motivos laborales [...] el 25 por 100 % de los
  # gastos»; los mismos 2.000,00 que con el 10 % darían 200,00 dan ahora 500,00. El 25 % sustituye
  # al tipo general y no se le suma.
  assertion result.new_resident_relocation_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Tope_Laboral_Frontera_Baja:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Tope_Laboral_Frontera_Baja:
  definition result.relocation_expenses_paid equals $5,999.96
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  # Tope del art. 2.16.4.b) —«hasta un máximo de 1500 euros»— un céntimo por debajo: 25 % de
  # 5.999,96 son 1.499,99, todavía sin recortar.
  assertion result.new_resident_relocation_deduction = $1,499.99
```
```catala
#[test]
declaration scope Test_W2CB16_2_Tope_Laboral_Exacto:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Tope_Laboral_Exacto:
  definition result.relocation_expenses_paid equals $6,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  # El tope del art. 2.16.4.b) en su valor exacto: 25 % de 6.000,00 son 1.500,00 y `Money.min` no
  # recorta nada.
  assertion result.new_resident_relocation_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Tope_Laboral_Frontera_Alta:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Tope_Laboral_Frontera_Alta:
  definition result.relocation_expenses_paid equals $6,000.04
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  # Tope del art. 2.16.4.b) un céntimo por encima: 25 % de 6.000,04 son 1.500,01 y el tope los
  # recorta a los 1.500,00 legales.
  assertion result.new_resident_relocation_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Redondeo_Unico_Diez_Por_Ciento:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Redondeo_Unico_Diez_Por_Ciento:
  definition result.relocation_expenses_paid equals $1,234.57
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # Un solo redondeo (ADR 003 §3.d.1): 10 % de 1.234,57 son 123,457 y la conversión única al céntimo
  # más próximo lleva la deducción a 123,46.
  assertion result.new_resident_relocation_deduction = $123.46
```
```catala
#[test]
declaration scope Test_W2CB16_2_Redondeo_Unico_Veinticinco_Por_Ciento:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Redondeo_Unico_Veinticinco_Por_Ciento:
  definition result.relocation_expenses_paid equals $1,234.57
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  # Un solo redondeo (ADR 003 §3.d.1): 25 % de 1.234,57 son 308,6425 y la conversión única lleva la
  # deducción a 308,64.
  assertion result.new_resident_relocation_deduction = $308.64
```
```catala
#[test]
declaration scope Test_W2CB16_2_Gastos_Negativos:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Gastos_Negativos:
  definition result.relocation_expenses_paid equals -$1,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  # `negative_money`: unos gastos negativos son un dato fuera de dominio del llamador y el 10 %
  # daría -100,00; el suelo en `$0` del ADR 003 §4.1 deja la deducción en 0,00.
  assertion result.new_resident_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB16_2_Gastos_Negativos_Laboral:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_W2CB16_2_Gastos_Negativos_Laboral:
  definition result.relocation_expenses_paid equals -$1,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  # `negative_money` con la variante del art. 2.16.4.b): el 25 % de -1.000,00 son -250,00 y el suelo
  # en `$0` deja la deducción en 0,00 con cualquiera de los dos topes.
  assertion result.new_resident_relocation_deduction = $0.00
```
