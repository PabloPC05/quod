> Using Extremadura_veterinary_expenses_deduction
> Using Fiscal_types

# Tests (Coder) — W2-EX-14 Deducción por gastos veterinarios (art. 11 nonies, Extremadura)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$30,000.00` | art. 11 nonies.3, último guión, «no sea superior a 30.000 euros en tributación individual» | `$29,999.99`, `$30,000.00`, `$30,000.01` |
| `$55,000.00` | art. 11 nonies.3, último guión, «o 55.000 euros en caso de tributación conjunta» | `$54,999.99`, `$55,000.00`, `$55,000.01` |

El umbral se mide sobre la **suma** de la base imponible general y de la del ahorro, así que además de
mover la base general se prueba un reparto entre las dos bases que cruza el límite (`$20,000.00` +
`$10,000.01` en individual) y una base general negativa, que se conserva con su signo.

Los importes fijos del art. 11 nonies.1 se prueban cada uno por los dos extremos: el tope de
`$100.00` con gasto solo de animal de compañía y el de `$200.00` en cuanto hay gasto del bloque de
perros de asistencia. La frontera del incremento —no del umbral— es el gasto de perros de asistencia:
`$0.00` deja el tope en 100,00 y `$0.01` ya lo sube a 200,00. El importe `$0` se prueba en `$0` y en
`$0.01`: `$0.00` de gasto da `$0.00` de deducción y `$0.01` da `$0.00` por el redondeo al céntimo (el
30 % de un céntimo es 0,003). El primer céntimo de deducción aparece con `$0.03` de gasto (0,009 →
`$0.01`).

La clase de entrada del ticket, `negative_money`, se cubre con los tres gastos negativos —cada uno
acotado en `$0` por separado, de modo que no restan del otro bloque— y con una base imponible general
negativa, que no impide cumplir el límite de la suma (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1). El
ticket no declara `zero_divisor`: el módulo no divide.

Los importes esperados están calculados a mano desde el art. 11 nonies, sin ejecutar el módulo: el
30 % del total de gastos con un solo redondeo al céntimo, acotado después en el máximo del apartado 1
y en `$0` (ADR 003 §3.d.1 y §4.1).

## Art. 11 nonies.3 — el límite de 30.000 euros en tributación individual

## Test_W2EX14_Individual_29_999_99

```catala
#[test]
declaration scope Test_W2EX14_Individual_29_999_99:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_29_999_99:
  # Frontera inferior del límite individual: con 29.999,99 euros de suma de bases el derecho sigue
  # vivo. Gasto de 600,00 de animal de compañía y 200,00 de perro de asistencia: base 800,00, el 30 %
  # es 240,00 y el tope con perro de asistencia lo deja en 200,00 (caso de control de ADR 007 §2).
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```

## Test_W2EX14_Individual_30_000_00

```catala
#[test]
declaration scope Test_W2EX14_Individual_30_000_00:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_30_000_00:
  # El límite exacto del art. 11 nonies.3 sigue dentro de «no sea superior a 30.000 euros»: la
  # deducción se concede y vale lo mismo, 200,00.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```

## Test_W2EX14_Individual_30_000_01

```catala
#[test]
declaration scope Test_W2EX14_Individual_30_000_01:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_30_000_01:
  # El céntimo siguiente retira el derecho: sin cumplir el último guión del apartado 3 no hay
  # deducción, aunque el gasto y el tope sean los mismos que en los dos casos anteriores.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## Test_W2EX14_Individual_Suma_De_Bases_Cruza_El_Limite

```catala
#[test]
declaration scope Test_W2EX14_Individual_Suma_De_Bases_Cruza_El_Limite:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_Suma_De_Bases_Cruza_El_Limite:
  # El límite se mide sobre la suma de las dos bases imponibles: 20.000,00 de base general más
  # 10.000,01 de base del ahorro son 30.000,01 y dejan la deducción en cero.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## Test_W2EX14_Individual_Suma_De_Bases_No_Cruza_El_Limite

```catala
#[test]
declaration scope Test_W2EX14_Individual_Suma_De_Bases_No_Cruza_El_Limite:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_Suma_De_Bases_No_Cruza_El_Limite:
  # La misma suma un céntimo por debajo —20.000,00 más 10.000,00— cumple el límite y la deducción
  # vuelve a 200,00.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```

## Test_W2EX14_Conjunta_54_999_99

```catala
#[test]
declaration scope Test_W2EX14_Conjunta_54_999_99:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Conjunta_54_999_99:
  # Frontera inferior del límite de la tributación conjunta, que es 55.000 euros y no 30.000: el
  # mismo gasto del caso de control se concede en conjunta con 54.999,99 euros de base.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $200.00
```

## Test_W2EX14_Conjunta_55_000_00

```catala
#[test]
declaration scope Test_W2EX14_Conjunta_55_000_00:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Conjunta_55_000_00:
  # El límite exacto de la conjunta conserva el derecho: 200,00.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $200.00
```

## Test_W2EX14_Conjunta_55_000_01

```catala
#[test]
declaration scope Test_W2EX14_Conjunta_55_000_01:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Conjunta_55_000_01:
  # El céntimo siguiente de la conjunta retira el derecho, igual que en la individual.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $0.00
```

## Test_W2EX14_Modo_Elige_El_Umbral

```catala
#[test]
declaration scope Test_W2EX14_Modo_Elige_El_Umbral:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Modo_Elige_El_Umbral:
  # La modalidad elige el umbral: 30.000,01 euros de base caen fuera del límite individual, pero en
  # conjunta el mismo importe está muy por debajo de 55.000 y la deducción se concede entera.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $200.00
```

## Test_W2EX14_Base_Imponible_Negativa_Cumple_El_Limite

```catala
#[test]
declaration scope Test_W2EX14_Base_Imponible_Negativa_Cumple_El_Limite:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Base_Imponible_Negativa_Cumple_El_Limite:
  # Una base imponible general negativa se conserva con su signo y la suma queda por debajo del
  # límite, así que la deducción se concede (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1). Con 400,00 de
  # gasto solo de animal de compañía el 30 % es 120,00 y el tope lo deja en 100,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```

## Art. 11 nonies.1 — el máximo de 100 euros y su incremento a 200 euros

## Test_W2EX14_Tope_100_Solo_Animal_De_Compania

```catala
#[test]
declaration scope Test_W2EX14_Tope_100_Solo_Animal_De_Compania:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Tope_100_Solo_Animal_De_Compania:
  # Caso de control de ADR 007 §2 con un solo bloque de gasto: 400,00 de animal de compañía y nada
  # de perro de asistencia dan 120,00 antes del tope, y el máximo de 100 euros por declaración deja
  # la deducción en 100,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```

## Test_W2EX14_Tope_200_Con_Un_Centimo_De_Perro_De_Asistencia

```catala
#[test]
declaration scope Test_W2EX14_Tope_200_Con_Un_Centimo_De_Perro_De_Asistencia:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Tope_200_Con_Un_Centimo_De_Perro_De_Asistencia:
  # La frontera del incremento es el gasto del bloque de perros de asistencia: con `$0.01` el tope ya
  # es 200,00 y el 30 % de 400,01 —120,00 tras el redondeo— no lo alcanza, así que la deducción es
  # 120,00 y no 100,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $120.00
```

## Test_W2EX14_Tope_200_No_Se_Alcanza

```catala
#[test]
declaration scope Test_W2EX14_Tope_200_No_Se_Alcanza:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Tope_200_No_Se_Alcanza:
  # Con 500,00 de animal de compañía y 100,00 de perro de asistencia la base es 600,00 y el 30 % es
  # 180,00, por debajo del máximo de 200,00: el tope no recorta.
  definition result.companion_animal_veterinary_expenses equals $500.00
  definition result.assistance_dog_veterinary_expenses equals $100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $180.00
```

## Test_W2EX14_Tope_200_Recorta_La_Deduccion

```catala
#[test]
declaration scope Test_W2EX14_Tope_200_Recorta_La_Deduccion:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Tope_200_Recorta_La_Deduccion:
  # Con 600,00 y 200,00 la base es 800,00 y el 30 % es 240,00; el tope de 200,00 recorta. Si el
  # incremento fuera un segundo tramo sumable la deducción sería 240,00, y con 1.000 euros de gasto
  # sería 300,00: el módulo da 200,00 en los dos casos (ADR 007 §2).
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```

## Test_W2EX14_Tope_200_Recorta_Con_Mil_Euros_De_Gasto

```catala
#[test]
declaration scope Test_W2EX14_Tope_200_Recorta_Con_Mil_Euros_De_Gasto:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Tope_200_Recorta_Con_Mil_Euros_De_Gasto:
  # El mismo tope único con 800,00 de animal de compañía y 200,00 de perro de asistencia: base
  # 1.000,00, el 30 % es 300,00 y la deducción se queda en 200,00, no en los 300,00 que daría la
  # lectura de dos topes sumables.
  definition result.companion_animal_veterinary_expenses equals $800.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```

## Test_W2EX14_Tope_100_Exacto_Con_Redondeo_Unico

```catala
#[test]
declaration scope Test_W2EX14_Tope_100_Exacto_Con_Redondeo_Unico:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Tope_100_Exacto_Con_Redondeo_Unico:
  # Con 333,33 de gasto el 30 % es 99,999: un solo redondeo al céntimo lo lleva a 100,00 y el tope
  # de 100,00 no recorta nada. La cadena se compone en `decimal` y se convierte a `money` una vez
  # (ADR 003 §3.d.1).
  definition result.companion_animal_veterinary_expenses equals $333.33
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```

## Test_W2EX14_Tope_100_No_Se_Alcanza

```catala
#[test]
declaration scope Test_W2EX14_Tope_100_No_Se_Alcanza:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Tope_100_No_Se_Alcanza:
  # Con 333,30 de gasto el 30 % es 99,99: por debajo del máximo de 100 euros, la deducción es el
  # producto y no el tope.
  definition result.companion_animal_veterinary_expenses equals $333.30
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $99.99
```

## Test_W2EX14_Gasto_Cero

```catala
#[test]
declaration scope Test_W2EX14_Gasto_Cero:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Gasto_Cero:
  # El importe `$0` se prueba en `$0`: sin gasto de ningún bloque la base es cero y la deducción es
  # `$0.00`.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## Test_W2EX14_Gasto_De_Un_Centimo

```catala
#[test]
declaration scope Test_W2EX14_Gasto_De_Un_Centimo:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Gasto_De_Un_Centimo:
  # El importe `$0` se prueba en `$0.01`: el 30 % de un céntimo es 0,003 y redondea a `$0.00`. El
  # tope ya es el de 200,00 por el gasto de perro de asistencia, pero no hay nada que acotar.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## Test_W2EX14_Primer_Centimo_De_Deduccion

```catala
#[test]
declaration scope Test_W2EX14_Primer_Centimo_De_Deduccion:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Primer_Centimo_De_Deduccion:
  # El primer céntimo de deducción aparece con `$0.03` de gasto: el 30 % es 0,009 y redondea a
  # `$0.01`.
  definition result.companion_animal_veterinary_expenses equals $0.03
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.01
```

## Art. 11 nonies.1 y 4 — gastos negativos (clase `negative_money`)

## Test_W2EX14_Gastos_Negativos_Acotados_A_Cero

```catala
#[test]
declaration scope Test_W2EX14_Gastos_Negativos_Acotados_A_Cero:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Gastos_Negativos_Acotados_A_Cero:
  # Los dos gastos llegan negativos, fuera de dominio: cada uno se acota en `$0` por separado y la
  # deducción es `$0.00`, sin que el negativo de un bloque reste del otro (ADR 003 §4.1).
  definition result.companion_animal_veterinary_expenses equals -$50.00
  definition result.assistance_dog_veterinary_expenses equals -$10.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## Test_W2EX14_Gasto_Negativo_No_Resta_Del_Otro_Bloque

```catala
#[test]
declaration scope Test_W2EX14_Gasto_Negativo_No_Resta_Del_Otro_Bloque:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Gasto_Negativo_No_Resta_Del_Otro_Bloque:
  # Con -50,00 de animal de compañía y 100,00 de perro de asistencia la base es 100,00 y no 50,00:
  # el suelo se aplica a cada sumando antes de sumar, y el 30 % de 100,00 son 30,00.
  definition result.companion_animal_veterinary_expenses equals -$50.00
  definition result.assistance_dog_veterinary_expenses equals $100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```

