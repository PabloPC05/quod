> Using Cantabria_sport_and_environment_deductions
> Using Fiscal_types

# Tests de frontera — W2-CB-17. Deducción para fomentar el ejercicio físico y la práctica deportiva
# y deducción por compromiso medioambiental (arts. 2.18 y 2.20)

Los dos apartados se añadieron al art. 2 de la Ley 9/2008 de Cantabria por la Ley 5/2026 y no
tienen página en el Manual práctico de Renta 2025, así que los importes esperados de este fichero
están calculados a mano desde el texto fijado, sin ejecutar el módulo.

**Art. 2.18.** Sus dos umbrales monetarios son la base liquidable del párrafo octavo —22.946 euros en
tributación individual y 31.485 en conjunta— y se prueban en `u-0.01`, `u` y `u+0.01`. «Inferior a»
es `<` en los dos (ADR 003 §1.1), de modo que el valor exacto queda fuera del derecho y la deducción
es `$0.00`. El 30 % es un tipo fijo: su frontera no son dos valores contiguos del BOE, sino la
granularidad monetaria del gasto —se prueba en `$0.00` y en `$0.01`— y el punto en que la fracción
de céntimo del producto cambia el resultado, que es el que fija la regla de redondeo único
(ADR 003 §3.d.1). El tope de 150 euros se prueba en su valor exacto (30 % de 500,00 euros son
150,00), un céntimo de gasto por debajo —149,99— y otro por encima, ya absorbido por el tope. El
prorrateo «por partes iguales» de las cantidades satisfechas y del límite se prueba con dos
contribuyentes y con siete, este último con el tope repartido en 21,428571 euros, donde el resultado
legal es 21,43 y no el 21,42 del truncamiento.

**Art. 2.20.** La deducción no tiene porcentaje: su límite es doble —la tasa municipal efectivamente
satisfecha y 100 euros por actuación— y se prueba la frontera de los 100 euros en `99,99`, `100,00` y
`100,01`, además de la tasa en `$0.00` y `$0.01`. El prorrateo entre todos los propietarios o
arrendatarios con derecho se prueba con dos cotitulares.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con un gasto negativo en el
art. 2.18 y una tasa negativa en el art. 2.20 —los dos datos fuera de dominio, que el suelo en `$0`
del ADR 003 §4.1 lleva a 0,00 y no a un importe negativo—; y `zero_divisor`, con
`taxpayers_with_right_to_the_deduction` en 0 en las dos deducciones, un incumplimiento de la
precondición del contrato que la acotación `Integer.max of (n, 1)` convierte en un reparto entre uno
en lugar de una división por cero.

## Artículo 2.18. Deducción para fomentar el ejercicio físico y la práctica deportiva

### El 30 % de los gastos

```catala
#[test]
declaration scope Test_W2CB17_2_18_Treinta_Por_Ciento:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Treinta_Por_Ciento:
  # Art. 2.18, párrafo primero: «el 30 % de los gastos [...] en servicios relativos al ejercicio
  # físico y la práctica deportiva». Un contribuyente con derecho, base liquidable por debajo del
  # límite individual: el 30 % de 200,00 euros son 60,00.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Gasto_Cero:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Gasto_Cero:
  # Frontera inferior del gasto: `$0.00` de gastos dan `$0.00` de deducción, con la base liquidable
  # dentro del límite para que el test aísle el producto y no el requisito.
  definition result.sport_and_physical_activity_expenses_paid equals $0.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Gasto_Un_Centimo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Gasto_Un_Centimo:
  # Un céntimo de gasto: el 30 % son 0,003 euros, que la conversión única a `money` lleva a `$0.00`.
  definition result.sport_and_physical_activity_expenses_paid equals $0.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Gasto_Negativo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Gasto_Negativo:
  # Clase `negative_money`: con la base liquidable dentro del límite, un gasto de -50,00 euros es un
  # dato fuera de dominio del llamador (ADR 003 §4.4) y el suelo en `$0` del ADR 003 §4.1 impide que
  # la deducción en cuota sea negativa: la salida es `$0.00` y no -15,00.
  definition result.sport_and_physical_activity_expenses_paid equals -$50.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

### El tope de 150 euros anuales

```catala
#[test]
declaration scope Test_W2CB17_2_18_Tope_Justo_Debajo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Tope_Justo_Debajo:
  # Frontera inferior del tope: el 30 % de 499,96 euros son 149,988, es decir 149,99, por debajo de
  # los 150 euros anuales del art. 2.18, párrafo segundo.
  definition result.sport_and_physical_activity_expenses_paid equals $499.96
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Tope_En_El_Limite:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Tope_En_El_Limite:
  # El tope en su valor exacto: el 30 % de 500,00 euros son 150,00, que es justo «el límite máximo
  # de esta deducción [...] 150 euros anuales».
  definition result.sport_and_physical_activity_expenses_paid equals $500.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Tope_Justo_Encima:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Tope_Justo_Encima:
  # Frontera superior del tope: el 30 % de 500,04 euros son 150,012, y el máximo de 150 euros deja
  # la deducción en 150,00.
  definition result.sport_and_physical_activity_expenses_paid equals $500.04
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Tope_Absorbe_Gasto_Alto:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Tope_Absorbe_Gasto_Alto:
  # El tope es anual y no proporcional al gasto: el 30 % de 1.000,00 euros serían 300,00 y la
  # deducción se queda en los 150,00 euros del art. 2.18, párrafo segundo.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

### El requisito de base liquidable en tributación individual: 22.946 euros

```catala
#[test]
declaration scope Test_W2CB17_2_18_Base_Individual_Justo_Debajo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Base_Individual_Justo_Debajo:
  # 22.945,99 euros están por debajo del límite individual del art. 2.18: la deducción se aplica
  # entera, el 30 % de 200,00 euros.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Base_Individual_En_El_Limite:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Base_Individual_En_El_Limite:
  # «Inferior a 22.946 euros» es `<` (ADR 003 §1.1): los 22.946,00 euros exactos quedan fuera del
  # derecho y la deducción es `$0.00`.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Base_Individual_Justo_Encima:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Base_Individual_Justo_Encima:
  # 22.946,01 euros superan el límite individual en un céntimo: no hay deducción.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

### El requisito de base liquidable en tributación conjunta: 31.485 euros

```catala
#[test]
declaration scope Test_W2CB17_2_18_Base_Conjunta_Justo_Debajo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Base_Conjunta_Justo_Debajo:
  # 31.484,99 euros están por debajo del límite conjunto: la modalidad de tributación elige el
  # umbral de 31.485 euros y la deducción es el 30 % de 200,00.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  definition result.filing_mode equals Joint
  assertion result.sport_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Base_Conjunta_En_El_Limite:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Base_Conjunta_En_El_Limite:
  # Los 31.485,00 euros exactos quedan fuera del derecho, igual que los 22.946 en individual.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  definition result.filing_mode equals Joint
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Base_Conjunta_Justo_Encima:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Base_Conjunta_Justo_Encima:
  # 31.485,01 euros superan el límite conjunto en un céntimo: no hay deducción.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  definition result.filing_mode equals Joint
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Limite_Conjunto_No_Aplica_En_Individual:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Limite_Conjunto_No_Aplica_En_Individual:
  # Los dos umbrales no son alternativos: 30.000,00 euros están por debajo de los 31.485 de la
  # declaración conjunta y por encima de los 22.946 de la individual, así que en tributación
  # individual la deducción es `$0.00`.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

### El prorrateo por partes iguales

```catala
#[test]
declaration scope Test_W2CB17_2_18_Prorrateo_Dos_Contribuyentes:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Prorrateo_Dos_Contribuyentes:
  # Art. 2.18, párrafo tercero: el gasto y el límite se prorratean por partes iguales. Con 400,00
  # euros de gasto el 30 % son 120,00 y la mitad son 60,00; el tope repartido, 75,00, no llega a
  # aplicarse.
  definition result.sport_and_physical_activity_expenses_paid equals $400.00
  definition result.taxpayers_with_right_to_the_deduction equals 2
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Prorrateo_Siete_Contribuyentes:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Prorrateo_Siete_Contribuyentes:
  # El tope repartido entre siete contribuyentes es 150 / 7 = 21,428571 euros y el 30 % del gasto
  # repartido es 42,857: manda el tope. Un solo redondeo (ADR 003 §3.d.1) da 21,43; redondear el
  # tope a céntimos antes de dividir o truncar daría 21,42.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 7
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $21.43
```

```catala
#[test]
declaration scope Test_W2CB17_2_18_Divisor_Cero:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_W2CB17_2_18_Divisor_Cero:
  # Clase `zero_divisor`: el contrato del input exige `taxpayers_with_right_to_the_deduction >= 1`
  # y un cero es un dato fuera de dominio. La acotación `Integer.max of (n, 1)` evita la división
  # por cero y deja el reparto entre uno: el 30 % de 200,00 son 60,00.
  definition result.sport_and_physical_activity_expenses_paid equals $200.00
  definition result.taxpayers_with_right_to_the_deduction equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $60.00
```

## Artículo 2.20. Deducción por compromiso medioambiental

### El límite de la tasa satisfecha

```catala
#[test]
declaration scope Test_W2CB17_2_20_Tasa_Por_Debajo_De_Cien:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Tasa_Por_Debajo_De_Cien:
  # Art. 2.20, párrafo segundo: «El límite de esta deducción será el importe satisfecho por la
  # citada tasa, con un máximo de 100 euros». Una tasa de 50,00 euros y un solo titular dan 50,00.
  definition result.waste_collection_fee_paid equals $50.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_20_Tasa_Cero:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Tasa_Cero:
  # Frontera inferior de la tasa: sin tasa satisfecha no hay deducción.
  definition result.waste_collection_fee_paid equals $0.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_20_Tasa_Un_Centimo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Tasa_Un_Centimo:
  # Un céntimo de tasa: la deducción es ese céntimo, sin porcentaje ni redondeo intermedio.
  definition result.waste_collection_fee_paid equals $0.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CB17_2_20_Tasa_Negativa:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Tasa_Negativa:
  # Clase `negative_money`: una tasa de -50,00 euros es un dato fuera de dominio (ADR 003 §4.4) y el
  # suelo en `$0` del ADR 003 §4.1 deja la deducción en `$0.00`.
  definition result.waste_collection_fee_paid equals -$50.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $0.00
```

### El máximo de 100 euros

```catala
#[test]
declaration scope Test_W2CB17_2_20_Tope_Justo_Debajo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Tope_Justo_Debajo:
  # Frontera inferior del máximo: 99,99 euros de tasa están por debajo de los 100 euros y la
  # deducción es la tasa entera.
  definition result.waste_collection_fee_paid equals $99.99
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CB17_2_20_Tope_En_El_Limite:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Tope_En_El_Limite:
  # Los 100,00 euros exactos son a la vez el importe de la tasa y el máximo del art. 2.20.
  definition result.waste_collection_fee_paid equals $100.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_20_Tope_Justo_Encima:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Tope_Justo_Encima:
  # Frontera superior del máximo: una tasa de 100,01 euros se queda en los 100,00 del tope.
  definition result.waste_collection_fee_paid equals $100.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_20_Tope_Absorbe_Tasa_Alta:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Tope_Absorbe_Tasa_Alta:
  # El máximo de 100 euros es por realización de actuaciones medioambientales: una tasa de 250,00
  # euros deja la deducción en 100,00.
  definition result.waste_collection_fee_paid equals $250.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $100.00
```

### El prorrateo entre propietarios o arrendatarios

```catala
#[test]
declaration scope Test_W2CB17_2_20_Prorrateo_Dos_Cotitulares:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Prorrateo_Dos_Cotitulares:
  # Art. 2.20, párrafo segundo: «En el caso de que varios propietarios o arrendatarios de la
  # vivienda tuviesen derecho a la deducción se prorrateará entre todos ellos». La tasa de 150,00
  # euros se topa en 100,00 y la mitad son 50,00.
  definition result.waste_collection_fee_paid equals $150.00
  definition result.taxpayers_with_right_to_the_deduction equals 2
  assertion result.environmental_commitment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CB17_2_20_Divisor_Cero:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_W2CB17_2_20_Divisor_Cero:
  # Clase `zero_divisor`: el contrato del input exige `taxpayers_with_right_to_the_deduction >= 1`.
  # La acotación `Integer.max of (n, 1)` evita la división por cero y deja la tasa íntegra topada en
  # 100,00.
  definition result.waste_collection_fee_paid equals $100.00
  definition result.taxpayers_with_right_to_the_deduction equals 0
  assertion result.environmental_commitment_deduction = $100.00
```
