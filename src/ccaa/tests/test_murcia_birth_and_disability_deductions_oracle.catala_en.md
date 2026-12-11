> Using Murcia_birth_and_disability_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-MU-11 Deducciones por nacimiento o adopción y para contribuyentes con discapacidad

Oracle ciego del ticket `W2-MU-11` (arts. 1.Nueve y 1.Diez del texto refundido de las disposiciones
legales de la Comunidad Autónoma de la Región de Murcia en materia de tributos cedidos, aprobado por
Decreto Legislativo 1/2010 y modificado por la Ley 4/2011). Los valores esperados de este fichero
están deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada caso, y no
proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), líneas 373-388 para el art. 1.Nueve y 389-394 para el
art. 1.Diez. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/murcia.json`, con huella
`c1120387b034bfe9b4de120a1b83e7b691288c2757cb8692dea7c6e9bda27f23`.

## 1. El texto que fija las cuantías

### Nueve. Deducción por nacimiento o adopción.

1\. Los contribuyentes podrán deducir, por cada hijo nacido o adoptado en el período impositivo en el que se produzca el nacimiento o la adopción, las siguientes cantidades:

a) 100 euros si se trata del primer hijo.

b) 200 euros si se trata del segundo hijo.

c) 300 euros si se trata del tercer hijo o sucesivos.

2\. Será requisito para la aplicación de la deducción que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere la cantidad de 30.000 euros, en declaraciones individuales, y 50.000 euros en declaraciones conjuntas.

3\. Cuando los hijos nacidos o adoptados en el periodo impositivo convivan con ambos progenitores o adoptantes y estos sean declarantes con derecho a la aplicación de la deducción, el importe de la misma se practicará por mitad en la declaración de cada uno de los progenitores o adoptantes, salvo que estos tributen presentando una única declaración conjunta, en cuyo caso se aplicará en la misma la totalidad del importe que corresponda por esta deducción.

4\. En el caso de que el número de hijos de cada progenitor dé lugar a la aplicación de un importe diferente, ambos se aplicarán la deducción que corresponda en función del número de hijos preexistente. Si dándose esta circunstancia la declaración fuere conjunta, la deducción será la suma de lo que a cada uno correspondería si la declaración fuera individual, según lo dispuesto en el párrafo anterior.

### Diez. Deducción autonómica para contribuyentes con discapacidad.

1\. Los contribuyentes que tengan acreditado un grado de discapacidad igual o superior al 33 % tendrán derecho a aplicar en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas una deducción de 150 euros.

2\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 40.000 euros, ya sea tributación individual o conjunta.

## 2. Reglas de traducción aplicadas

| Fórmula del BOE | Operador que se prueba | Fuente |
| :--- | :--- | :--- |
| «100 euros si se trata del primer hijo», «200 euros si se trata del segundo hijo», «300 euros si se trata del tercer hijo o sucesivos» (art. 1.Nueve.1) | cuantía fija seleccionada por `child_birth_order`: 1 → 100, 2 → 200, ≥ 3 → 300 | lectura literal |
| «no supere la cantidad de 30.000 euros, en declaraciones individuales, y 50.000 euros en declaraciones conjuntas» (art. 1.Nueve.2) | `individual`: suma ≤ 30.000,00; `joint`: suma ≤ 50.000,00 | ADR 003 §1.1, fila «no supere U»: el valor exacto queda dentro |
| «se practicará por mitad en la declaración de cada uno de los progenitores» (art. 1.Nueve.3) | división por `taxpayers_sharing_deduction`, con el divisor blindado a ≥ 1 | lectura literal + ADR 003 §3.e.2 |
| «salvo que estos tributen presentando una única declaración conjunta, en cuyo caso se aplicará en la misma la totalidad» (art. 1.Nueve.3) | en `joint` el importe llega íntegro (`taxpayers_sharing_deduction = 1`) | lectura literal |
| «igual o superior al 33 %» (art. 1.Diez.1) | `Between33And65` y `AtLeast65` cumplen; `None` no | ADR 003 §1.1, fila «igual o superior a U» |
| «no sea superior a 40.000 euros, ya sea tributación individual o conjunta» (art. 1.Diez.2) | suma ≤ 40.000,00, sin distinguir modalidad | lectura literal |
| toda deducción en cuota | suelo en `$0`, sumando a sumando | ADR 003 §4.1 |

Convenciones que fijan los esperados:

- **El límite del art. 1.Nueve.2 es un techo y su valor exacto entra.** «No supere la cantidad de
  30.000 euros» alcanza a los 30.000,00 clavados: en individual 30.000,00 cobra y 30.000,01 no; lo
  mismo con 50.000,00 / 50.000,01 en conjunta. Cada modalidad tiene **su** umbral y solo el suyo: en
  individual los 50.000 euros del apartado 2 no existen como techo, y en conjunta la deducción no se
  pierde al pasar de 30.000.
- **La suma del apartado 2 es una suma, no una renta depurada.** El precepto dice «la cantidad
  resultante de la suma de la base imponible general y de la base imponible del ahorro», sin restar
  mínimos personales ni familiares: los casos con las dos bases reparten el mismo total entre los dos
  sumandos y dan el mismo resultado (30.000,00 exactos y 30.000,01 una sola vez).
- **Un importe negativo cumple el techo.** El precepto solo pone un máximo («no supere»), así que una
  base imponible general negativa —compensación de pérdidas— cumple el requisito y la deducción se
  aplica íntegra.
- **La mitad del art. 1.Nueve.3 es una división, no un descuento.** 100,00 / 2 = 50,00, 200,00 / 2 =
  100,00 y 300,00 / 2 = 150,00, exactos en céntimos porque las tres cuantías legales son pares. Con
  un número de declarantes distinto de dos (fuera del dominio del precepto, que habla de «ambos
  progenitores») la división deja de ser exacta y se comprueba la regla de redondeo único de ADR 003
  §3.d: la proporción se compone en `decimal` y se convierte a `money` una sola vez, redondeando a
  céntimos: 100,00 / 3 = 33,3333… → 33,33 y 200,00 / 3 = 66,6666… → 66,67.
- **El divisor del prorrateo se blinda.** `taxpayers_sharing_deduction` es un entero ≥ 1 (número de
  declarantes con derecho); un 0 o un negativo están fuera del contrato y se acotan a 1
  (`Integer.max of (n, 1)`, ADR 003 §3.e.2), sin invertir el signo del importe.
- **El límite del art. 1.Diez.2 es único.** «Ya sea tributación individual o conjunta»: el `scope`
  no tiene `filing_mode` y 40.000,00 cobra en los dos casos, 40.000,01 no cobra en ninguno.
- **El umbral del 33 % es el borde inferior del enumerado.** `DisabilityLevel` no tiene un valor
  «32 %»: `None` es «sin grado acreditado» (por tanto, menos del 33 %) y `Between33And65` arranca en
  el 33 % exacto del art. 1.Diez.1, que es «igual o superior». El caso atestigua los tres valores del
  enumerado.
- **Los `internal` no son asertables.** `clerk typecheck` rechaza `result.income_limit_met` con «is
  not a declared output», así que el cumplimiento del límite de renta se comprueba solo por el
  importe (la cuantía íntegra cuando se cumple y `$0.00` cuando no), en los tres puntos de cada
  umbral.

## 3. `MurciaBirthOrAdoptionDeduction` — cuantía por orden del hijo (art. 1.Nueve.1)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Order_First_Child:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Order_First_Child:
  # Art. 1.Nueve.1.a): primer hijo → 100,00. Suma de bases 25.000,00 ≤ 30.000,00 en individual y un
  # solo declarante con derecho, así que no hay mitad que practicar.
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Order_Second_Child:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Order_Second_Child:
  # Art. 1.Nueve.1.b): segundo hijo → 200,00.
  definition result.child_birth_order equals 2
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Order_Third_Child:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Order_Third_Child:
  # Art. 1.Nueve.1.c): tercer hijo → 300,00. Es la frontera inferior de «tercer hijo o sucesivos».
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Order_Fifth_Child_Successive:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Order_Fifth_Child_Successive:
  # Art. 1.Nueve.1.c): «o sucesivos» no escala con el orden: el quinto hijo cobra los mismos
  # 300,00 que el tercero, no 500,00.
  definition result.child_birth_order equals 5
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

## 4. `MurciaBirthOrAdoptionDeduction` — fronteras del límite de 30.000 euros en individual

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Individual_29999_99:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Individual_29999_99:
  # 29.999,99 ≤ 30.000,00 → requisito cumplido → 300,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Individual_30000_00:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Individual_30000_00:
  # El umbral exacto entra: «no supere la cantidad de 30.000 euros» → 30.000,00 cumple → 300,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Individual_30000_01:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Individual_30000_01:
  # Un céntimo por encima: 30.000,01 > 30.000,00 → sin deducción → 0,00 (suelo de ADR 003 §4.1).
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## 5. `MurciaBirthOrAdoptionDeduction` — fronteras del límite de 50.000 euros en conjunta

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Joint_49999_99:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Joint_49999_99:
  # 49.999,99 ≤ 50.000,00 en conjunta → 300,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Joint_50000_00:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Joint_50000_00:
  # El umbral exacto entra: 50.000,00 cumple el requisito en conjunta → 300,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Joint_50000_01:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Joint_50000_01:
  # 50.000,01 > 50.000,00 → sin deducción → 0,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $50,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## 6. `MurciaBirthOrAdoptionDeduction` — cada modalidad con su umbral y solo el suyo

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Joint_Does_Not_Use_30000:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Joint_Does_Not_Use_30000:
  # En conjunta el techo es 50.000: una suma de 30.000,01 que en individual quedaría fuera sigue
  # cobrando la cuantía íntegra del primer hijo → 100,00.
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Individual_Does_Not_Use_50000:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Individual_Does_Not_Use_50000:
  # Y al revés: en individual los 50.000 euros del apartado 2 no son techo; 50.000,00 > 30.000,00 →
  # 0,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## 7. `MurciaBirthOrAdoptionDeduction` — la suma de las dos bases (art. 1.Nueve.2)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Split_Bases_Reach_Threshold:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Split_Bases_Reach_Threshold:
  # 20.000,00 de base general + 10.000,00 del ahorro = 30.000,00 ≤ 30.000,00 → 300,00. El requisito
  # se cumple por la suma de las dos casillas, no por cada una.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Split_Bases_Over_Threshold:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Split_Bases_Over_Threshold:
  # 10.000,00 + 20.000,01 = 30.000,01 > 30.000,00 → 0,00. El céntimo de la base del ahorro basta
  # para perder la deducción.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $20,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_General_Alone_At_Threshold_Plus_Cent:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_General_Alone_At_Threshold_Plus_Cent:
  # El techo es de la suma: 30.000,00 de base general + 0,01 del ahorro = 30.000,01 > 30.000,00 →
  # 0,00. La base general sola está en el límite; la suma no.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## 8. `MurciaBirthOrAdoptionDeduction` — la mitad del art. 1.Nueve.3

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_First_Child_Halved:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_First_Child_Halved:
  # «se practicará por mitad»: 100,00 / 2 = 50,00 en la declaración de cada progenitor.
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Second_Child_Halved:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Second_Child_Halved:
  # 200,00 / 2 = 100,00.
  definition result.child_birth_order equals 2
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Third_Child_Halved:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Third_Child_Halved:
  # 300,00 / 2 = 150,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Joint_Full_Amount_Not_Halved:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Joint_Full_Amount_Not_Halved:
  # En conjunta «se aplicará en la misma la totalidad del importe»: 300,00 íntegros, aunque haya dos
  # progenitores.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Sharing_Not_Met_Limit_Halved_Zero:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Sharing_Not_Met_Limit_Halved_Zero:
  # El prorrateo no resucita una deducción perdida: 0,00 / 2 = 0,00, con el suelo del ADR 003 §4.1.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $0.00
```

## 9. `MurciaBirthOrAdoptionDeduction` — clases de entrada: divisor a cero, a negativo e importe negativo

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Sharing_Zero_Clamped_To_One:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Sharing_Zero_Clamped_To_One:
  # Un 0 en `taxpayers_sharing_deduction` está fuera del contrato del campo (número de declarantes
  # con derecho, entero ≥ 1) y la división se blinda con `Integer.max of (n, 1)`: la deducción del
  # tercer hijo llega íntegra, 300,00, y no hay división por cero.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Sharing_Negative_Clamped_To_One:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Sharing_Negative_Clamped_To_One:
  # Un divisor negativo tampoco está en el contrato: se acota a 1 y el importe no cambia de signo
  # (300,00, nunca -150,00).
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Negative_General_Base:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Negative_General_Base:
  # La base imponible general puede ser negativa por compensación de pérdidas y el art. 1.Nueve.2
  # solo pone un techo: -10.000,00 + 0,00 = -10.000,00 ≤ 30.000,00 → 300,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Negative_Savings_Base:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Negative_Savings_Base:
  # 25.000,00 + (-1.234,56) = 23.765,44 ≤ 30.000,00 → 300,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals -$1,234.56
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Split_Bases_Negative_Sum_Halved:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Split_Bases_Negative_Sum_Halved:
  # Las dos clases a la vez: suma negativa y dos declarantes. -30.000,00 + 5.000,00 = -25.000,00 ≤
  # 30.000,00 → importe del segundo hijo 200,00 / 2 = 100,00.
  definition result.child_birth_order equals 2
  definition result.general_tax_base equals -$30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $100.00
```

## 10. `MurciaBirthOrAdoptionDeduction` — valor de la base en `$0` y en `$0.01`

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Zero_Bases:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Zero_Bases:
  # 0,00 + 0,00 = 0,00 ≤ 30.000,00 → 300,00. No hay aportación del llamador que se pierda.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Cent_Bases:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Cent_Bases:
  # 0,01 + 0,00 = 0,01 ≤ 30.000,00 → 300,00.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

## 11. `MurciaBirthOrAdoptionDeduction` — prorrateo fuera de dominio: redondeo único a céntimos

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Sharing_Third_Does_Not_Floor:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Sharing_Third_Does_Not_Floor:
  # El art. 1.Nueve.3 solo conoce la mitad (dos progenitores), así que tres declarantes es un caso
  # fuera de dominio que sirve para fijar la aritmética: 100,00 / 3 = 33,3333…, que redondeado una
  # sola vez a céntimos es 33,33 (nunca 33,00 por truncamiento ni 33,34).
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction = $33.33
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Sharing_Third_Rounds_Up:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction
scope Test_Oracle_Murcia_W2MU11_Sharing_Third_Rounds_Up:
  # 200,00 / 3 = 66,6666… → 66,67 a céntimos (redondeo alejándose de cero, §4 de
  # `src/core/fiscal_types.catala_en.md`), no 66,66.
  definition result.child_birth_order equals 2
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction = $66.67
```

## 12. `MurciaTaxpayerDisabilityDeduction` — la cuantía y el umbral del 33 % (art. 1.Diez.1)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_None_No_Deduction:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_None_No_Deduction:
  # Sin grado acreditado (menos del 33 % que exige el art. 1.Diez.1) no hay deducción, por mucho que
  # la renta esté muy por debajo del límite: 0,00.
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_33_Exact:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_33_Exact:
  # «Igual o superior al 33 %»: el borde inferior del enumerado, `Between33And65`, cobra los 150,00
  # exactos del art. 1.Diez.1.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_65_Or_More:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_65_Or_More:
  # El art. 1.Diez.1 no gradúa la cuantía por el grado: con discapacidad del 65 % o más siguen
  # siendo 150,00, los mismos que con el 33 %.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_Level_And_Limit_Both_Fail:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_Level_And_Limit_Both_Fail:
  # Los dos requisitos son independientes y los dos fallan aquí: sin grado acreditado y con 40.000,01
  # de suma → 0,00.
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $0.00
```

## 13. `MurciaTaxpayerDisabilityDeduction` — fronteras del límite de 40.000 euros (art. 1.Diez.2)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_39999_99:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_39999_99:
  # 39.999,99 ≤ 40.000,00 → 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_40000_00:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_40000_00:
  # El umbral exacto entra: «no sea superior a 40.000 euros» → 40.000,00 cumple → 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_40000_01:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_40000_01:
  # 40.000,01 > 40.000,00 → sin deducción → 0,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_Split_Bases_Reach_Threshold:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_Split_Bases_Reach_Threshold:
  # La suma de las dos bases es la que se compara: 30.000,00 + 10.000,00 = 40.000,00 ≤ 40.000,00 →
  # 150,00. Ninguna de las dos casillas llega sola al límite y eso no importa.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_Split_Bases_Over_Threshold:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_Split_Bases_Over_Threshold:
  # 30.000,00 + 10.000,01 = 40.000,01 > 40.000,00 → 0,00. Es la única frontera del artículo: el
  # art. 1.Diez.2 no distingue individual de conjunta, así que este 40.000,01 no cobra en ninguna de
  # las dos modalidades.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.01
  assertion result.taxpayer_disability_deduction = $0.00
```

## 14. `MurciaTaxpayerDisabilityDeduction` — importes negativos y base en `$0` / `$0.01`

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_Negative_General_Base:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_Negative_General_Base:
  # -10.000,00 + 0,00 = -10.000,00 ≤ 40.000,00 → 150,00. El art. 1.Diez.2 solo pone un techo.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_Negative_Savings_Base:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_Negative_Savings_Base:
  # 40.000,00 + (-1.234,56) = 38.765,44 ≤ 40.000,00 → 150,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals -$1,234.56
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_Zero_Bases:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_Zero_Bases:
  # 0,00 + 0,00 = 0,00 ≤ 40.000,00 → 150,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU11_Disability_Cent_Bases:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction
scope Test_Oracle_Murcia_W2MU11_Disability_Cent_Bases:
  # 0,00 + 0,01 = 0,01 ≤ 40.000,00 → 150,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  assertion result.taxpayer_disability_deduction = $150.00
```

## 15. La escala autonómica y la columna «cuota íntegra» no aplican a este ticket

Ni el art. 1.Nueve ni el art. 1.Diez traen escala, tramos ni tipo alguno: son **cuantías fijas** (100 /
200 / 300 euros y 150 euros) sujetas a un límite de renta, así que la comprobación de la columna
«cuota íntegra» del cuadro del BOE (ADR 003 §1.2) no se puede aplicar aquí y en su lugar se comprueban
los tres puntos de cada umbral (`u - 0.01`, `u`, `u + 0.01`) y el cierre exacto de cada importe. El
límite superior de cada tramo pertenece al tramo inferior porque está implícito en el «igual o
superior al 33 %» del art. 1.Diez.1, que se atestigua con los tres valores del enumerado
`DisabilityLevel` (§12).

## 16. Cadena de excepciones y conflictos

Los dos artículos de este ticket no contienen ninguna excepción ni ningún supuesto de prevalencia:
el art. 1.Nueve.3 y el art. 1.Nueve.4 reparten la deducción entre declarantes, y el art. 1.Diez añade
un requisito de renta, pero ninguno de los dos apartados hace decaer un supuesto frente a otro. Por
eso **no hay ningún `label` que probar** y este fichero no escribe casos de cadena de excepciones: un
`Conflict` en estos dos `scopes` sería un hallazgo de la auditoría, no un comportamiento previsto.

## 17. Resumen de los esperados deducidos a mano

| Caso | Orden / grado | General + ahorro | Modalidad | Divisor | Esperado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Order_First_Child` | 1 | 25.000,00 + 0,00 | Individual | 1 | $100.00 |
| `Order_Second_Child` | 2 | 25.000,00 + 0,00 | Individual | 1 | $200.00 |
| `Order_Third_Child` | 3 | 25.000,00 + 0,00 | Individual | 1 | $300.00 |
| `Order_Fifth_Child_Successive` | 5 | 25.000,00 + 0,00 | Individual | 1 | $300.00 |
| `Individual_29999_99` | 3 | 29.999,99 + 0,00 | Individual | 1 | $300.00 |
| `Individual_30000_00` | 3 | 30.000,00 + 0,00 | Individual | 1 | $300.00 |
| `Individual_30000_01` | 3 | 30.000,01 + 0,00 | Individual | 1 | $0.00 |
| `Joint_49999_99` | 3 | 49.999,99 + 0,00 | Conjunta | 1 | $300.00 |
| `Joint_50000_00` | 3 | 50.000,00 + 0,00 | Conjunta | 1 | $300.00 |
| `Joint_50000_01` | 3 | 50.000,01 + 0,00 | Conjunta | 1 | $0.00 |
| `Joint_Does_Not_Use_30000` | 1 | 30.000,01 + 0,00 | Conjunta | 1 | $100.00 |
| `Individual_Does_Not_Use_50000` | 3 | 50.000,00 + 0,00 | Individual | 1 | $0.00 |
| `Split_Bases_Reach_Threshold` | 3 | 20.000,00 + 10.000,00 | Individual | 1 | $300.00 |
| `Split_Bases_Over_Threshold` | 3 | 10.000,00 + 20.000,01 | Individual | 1 | $0.00 |
| `General_Alone_At_Threshold_Plus_Cent` | 3 | 30.000,00 + 0,01 | Individual | 1 | $0.00 |
| `First_Child_Halved` | 1 | 25.000,00 + 0,00 | Individual | 2 | $50.00 |
| `Second_Child_Halved` | 2 | 25.000,00 + 0,00 | Individual | 2 | $100.00 |
| `Third_Child_Halved` | 3 | 25.000,00 + 0,00 | Individual | 2 | $150.00 |
| `Joint_Full_Amount_Not_Halved` | 3 | 25.000,00 + 0,00 | Conjunta | 1 | $300.00 |
| `Sharing_Not_Met_Limit_Halved_Zero` | 3 | 40.000,00 + 0,00 | Individual | 2 | $0.00 |
| `Sharing_Zero_Clamped_To_One` | 3 | 25.000,00 + 0,00 | Individual | 0 → 1 | $300.00 |
| `Sharing_Negative_Clamped_To_One` | 3 | 25.000,00 + 0,00 | Individual | -2 → 1 | $300.00 |
| `Negative_General_Base` | 3 | -10.000,00 + 0,00 | Individual | 1 | $300.00 |
| `Negative_Savings_Base` | 3 | 25.000,00 + (-1.234,56) | Individual | 1 | $300.00 |
| `Split_Bases_Negative_Sum_Halved` | 2 | -30.000,00 + 5.000,00 | Individual | 2 | $100.00 |
| `Zero_Bases` | 3 | 0,00 + 0,00 | Individual | 1 | $300.00 |
| `Cent_Bases` | 3 | 0,01 + 0,00 | Individual | 1 | $300.00 |
| `Sharing_Third_Does_Not_Floor` | 1 | 25.000,00 + 0,00 | Individual | 3 | $33.33 |
| `Sharing_Third_Rounds_Up` | 2 | 25.000,00 + 0,00 | Individual | 3 | $66.67 |
| `Disability_None_No_Deduction` | None | 0,00 + 0,00 | — | — | $0.00 |
| `Disability_33_Exact` | 33-65 | 20.000,00 + 0,00 | — | — | $150.00 |
| `Disability_65_Or_More` | ≥ 65 | 20.000,00 + 0,00 | — | — | $150.00 |
| `Disability_Level_And_Limit_Both_Fail` | None | 40.000,01 + 0,00 | — | — | $0.00 |
| `Disability_39999_99` | 33-65 | 39.999,99 + 0,00 | — | — | $150.00 |
| `Disability_40000_00` | 33-65 | 40.000,00 + 0,00 | — | — | $150.00 |
| `Disability_40000_01` | 33-65 | 40.000,01 + 0,00 | — | — | $0.00 |
| `Disability_Split_Bases_Reach_Threshold` | 33-65 | 30.000,00 + 10.000,00 | — | — | $150.00 |
| `Disability_Split_Bases_Over_Threshold` | 33-65 | 30.000,00 + 10.000,01 | — | — | $0.00 |
| `Disability_Negative_General_Base` | 33-65 | -10.000,00 + 0,00 | — | — | $150.00 |
| `Disability_Negative_Savings_Base` | ≥ 65 | 40.000,00 + (-1.234,56) | — | — | $150.00 |
| `Disability_Zero_Bases` | 33-65 | 0,00 + 0,00 | — | — | $150.00 |
| `Disability_Cent_Bases` | ≥ 65 | 0,00 + 0,01 | — | — | $150.00 |
