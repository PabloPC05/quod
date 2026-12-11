> Using Catalonia_widowhood_and_celiac_deductions

# Tests (Coder) — W2-CT-04 Deducción por viudedad y deducción por enfermedad celiaca (arts. 612-2 y 612-15)

Las tres cuantías del ticket —150 euros del art. 612-2.1, 300 euros del art. 612-2.2 y 250 euros del
art. 612-15.1— son **importes fijos**, no umbrales contra los que se compare una base, así que no hay
operador de desigualdad que elegir en la tabla §1.1 del ADR 003. Lo que se fija aquí es el importe
exacto de cada supuesto con sus dos céntimos vecinos —`$149.99`, `$150.00` y `$150.01`; `$299.99`,
`$300.00` y `$300.01`; `$249.99`, `$250.00` y `$250.01`—, que es donde se vería una cuantía mal
copiada o un redondeo indebido, más el suelo `$0` con su vecino `$0.01`.

La frontera que sí tiene el texto es la ventana del art. 612-2.1: «el ejercicio en que los
contribuyentes queden viudos y […] los dos ejercicios inmediatamente posteriores». `years_since_widowhood`
vale 0 en el ejercicio de la viudedad, 1 y 2 en los dos siguientes y 3 ya fuera de la ventana; se
prueban los cuatro valores, el límite por los dos lados y el caso de un contador negativo fuera de
dominio.

Cubren también la clase de entrada del ticket, `zero_divisor`: `taxpayers_sharing_deduction` es una
precondición (entero ≥ 1) y el valor fuera de contrato 0 se acota a 1 con `Integer.max of (…, 1)`, de
modo que el importe queda entero en lugar de dividir por cero (ADR 003 §4.4). El número de personas
celiacas es otra precondición (entero ≥ 0) y un valor negativo se acota en 0, porque una deducción en
cuota nunca es negativa (ADR 003 §4.1).

## Art. 612-2.1 — 150 euros en el ejercicio de la viudedad

```catala
#[test]
declaration scope Test_W2CT04_Art612_2_1_Widowhood_Year:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_W2CT04_Art612_2_1_Widowhood_Year:
  # Art. 612-2.1: el ejercicio en que el contribuyente queda viudo es el año 0 de la ventana y
  # la cuantía general es de 150 euros.
  definition result.years_since_widowhood equals 0
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $150.00
  # Los dos céntimos vecinos de la cuantía de 150 euros: no es 149,99 ni 150,01.
  assertion result.widowhood_deduction != $149.99
  assertion result.widowhood_deduction != $150.01
  # Y no se confunde con la cuantía del apartado 2.
  assertion result.widowhood_deduction != $299.99
  assertion result.widowhood_deduction != $300.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_2_1_First_Following_Year:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_W2CT04_Art612_2_1_First_Following_Year:
  # Art. 612-2.1: «los dos ejercicios inmediatamente posteriores» incluyen el primero, año 1.
  definition result.years_since_widowhood equals 1
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $150.00
  assertion result.widowhood_deduction != $149.99
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_2_1_Second_Following_Year_Boundary:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_W2CT04_Art612_2_1_Second_Following_Year_Boundary:
  # Frontera superior de la ventana: el segundo ejercicio posterior (año 2) todavía tiene
  # derecho a la deducción; el límite pertenece al tramo que cierra (ADR 003 §1.1 y §1.2).
  definition result.years_since_widowhood equals 2
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $150.00
  assertion result.widowhood_deduction != $149.99
  assertion result.widowhood_deduction != $150.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_2_1_Third_Year_Out_Of_Window:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_W2CT04_Art612_2_1_Third_Year_Out_Of_Window:
  # El tercer ejercicio posterior (año 3) ya está fuera de la ventana: la deducción no existe y
  # la salida vale $0, no el céntimo vecino.
  definition result.years_since_widowhood equals 3
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $0.00
  assertion result.widowhood_deduction != $0.01
```

## Art. 612-2.2 — 300 euros con descendientes a cargo

```catala
#[test]
declaration scope Test_W2CT04_Art612_2_2_Dependent_Descendants:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_W2CT04_Art612_2_2_Dependent_Descendants:
  # Art. 612-2.2: con uno o más descendientes a cargo que computan en el mínimo por
  # descendientes, la cuantía es de 300 euros en el mismo ejercicio de la viudedad.
  definition result.years_since_widowhood equals 0
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $300.00
  # Los dos céntimos vecinos de la cuantía de 300 euros: no es 299,99 ni 300,01.
  assertion result.widowhood_deduction != $299.99
  assertion result.widowhood_deduction != $300.01
  # Y no se queda en la cuantía general del apartado 1.
  assertion result.widowhood_deduction != $149.99
  assertion result.widowhood_deduction != $150.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_2_2_Last_Year_Of_Window:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_W2CT04_Art612_2_2_Last_Year_Of_Window:
  # El apartado 2 se aplica «en la declaración correspondiente al ejercicio en que queda viuda y
  # en los dos ejercicios inmediatamente posteriores, siempre que los descendientes mantengan los
  # requisitos»: el último año de la ventana sigue dando 300 euros.
  definition result.years_since_widowhood equals 2
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $300.00
  assertion result.widowhood_deduction != $299.99
  assertion result.widowhood_deduction != $300.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_2_2_Dependents_Out_Of_Window:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_W2CT04_Art612_2_2_Dependents_Out_Of_Window:
  # El apartado 2 es una excepción del apartado 1 y comparte su ventana: fuera de ella no hay
  # deducción aunque el contribuyente tenga descendientes a cargo. La excepción no arrastra la
  # cuantía de 300 euros más allá del año 2.
  definition result.years_since_widowhood equals 3
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $0.00
  assertion result.widowhood_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_2_1_Negative_Year_Is_Out_Of_Domain:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_W2CT04_Art612_2_1_Negative_Year_Is_Out_Of_Domain:
  # Un número de ejercicios negativo no es un supuesto regulado (ADR 003 §4.4) y no entra en la
  # ventana de la deducción: la salida se queda en el suelo legal y no hereda ningún signo.
  definition result.years_since_widowhood equals -1
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $0.00
  assertion result.widowhood_deduction > -$0.01
```

## Art. 612-15.1 — 250 euros por cada persona celiaca de la unidad familiar

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_1_One_Celiac_Member:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_1_One_Celiac_Member:
  # Art. 612-15.1: 250 euros por cada persona integrante de la unidad familiar con enfermedad
  # celiaca diagnosticada, con un solo contribuyente con derecho al reparto.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $250.00
  # Los dos céntimos vecinos de la cuantía de 250 euros: no es 249,99 ni 250,01.
  assertion result.celiac_deduction != $249.99
  assertion result.celiac_deduction != $250.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_1_Two_Celiac_Members:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_1_Two_Celiac_Members:
  # La cuantía es por cada persona con derecho y no por declaración: 2 × 250 = 500 euros.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $500.00
  # El importe no se confunde con una sola persona ni con su vecino.
  assertion result.celiac_deduction != $249.99
  assertion result.celiac_deduction != $250.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_1_No_Celiac_Member:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_1_No_Celiac_Member:
  # Suelo: sin personas celiacas en la unidad familiar no hay deducción, con la deducción en
  # vigor. Es una deducción nula por falta de personas con derecho, no por la condición de
  # vigencia.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
  assertion result.celiac_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_1_Negative_Members_Clamped_To_Zero:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_1_Negative_Members_Clamped_To_Zero:
  # Un contador de personas negativo es un error de quien llama (ADR 003 §4.4): se acota en 0 y
  # la deducción no hereda el signo, porque una minoración en cuota nunca es negativa
  # (ADR 003 §4.1).
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals -2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
  assertion result.celiac_deduction > -$0.01
```

## Art. 612-15.3 — reparto por partes iguales, con un solo redondeo

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_3_Two_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_3_Two_Taxpayers:
  # Art. 612-15.3: «su importe se distribuirá por partes iguales» entre los contribuyentes con
  # derecho por razón de una misma persona. 250 / 2 = 125 euros exactos.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_3_Three_Taxpayers_Rounds_Once:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_3_Three_Taxpayers_Rounds_Once:
  # 250 / 3 = 83,333… se arrastra en `decimal` y se redondea una sola vez al céntimo: 83,33
  # (ADR 003 §3.c.1 y §3.d.1). Los dos vecinos fijan el sentido del redondeo.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $83.33
  assertion result.celiac_deduction != $83.32
  assertion result.celiac_deduction != $83.34
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_3_Two_Members_Three_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_3_Two_Members_Three_Taxpayers:
  # La cadena es (250 × personas) / contribuyentes y no dos redondeos: 500 / 3 = 166,666… da
  # 166,67 y no 166,66, que es lo que saldría si se redondeara 250 / 3 antes de multiplicar.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $166.67
  assertion result.celiac_deduction != $166.66
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_3_Zero_Divisor:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_3_Zero_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es una precondición (entero >= 1) y el
  # valor fuera de contrato 0 se acota a 1 con `Integer.max of (..., 1)`, sin dividir por cero:
  # el importe queda entero (250,00) en lugar de desbordarse.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_deduction = $250.00
```

## Vigencia condicionada del art. 612-15 (ADR 005 §10)

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_1_Not_In_Force:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_1_Not_In_Force:
  # La disposición final 8.2 de la Ley 11/2026 condiciona la entrada en vigor del artículo: si el
  # hecho es falso, la deducción es $0 aunque haya personas celiacas con derecho.
  definition result.celiac_deduction_in_force equals false
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
  assertion result.celiac_deduction != $0.01
  assertion result.celiac_deduction != $249.99
  assertion result.celiac_deduction != $250.01
```

```catala
#[test]
declaration scope Test_W2CT04_Art612_15_1_Not_In_Force_With_Two_Members:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Art612_15_1_Not_In_Force_With_Two_Members:
  # La condición de vigencia no depende del número de personas con derecho: con dos personas
  # celiacas y el artículo fuera de vigor, la salida sigue siendo $0.
  definition result.celiac_deduction_in_force equals false
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
  assertion result.celiac_deduction != $0.01
```

## Las dos deducciones son independientes

```catala
#[test]
declaration scope Test_W2CT04_Widowhood_And_Celiac_Are_Separate:
  output widowhood scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
  output celiac scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_W2CT04_Widowhood_And_Celiac_Are_Separate:
  # Los dos artículos son deducciones distintas y el módulo no las suma ni las condiciona entre
  # sí: un viudo con dos años de ventana y un descendiente a cargo que además tiene una persona
  # celiaca en la unidad familiar devenga 300,00 y 250,00 euros por separado.
  definition widowhood.years_since_widowhood equals 1
  definition widowhood.dependent_descendants_computing_for_allowance equals true
  definition celiac.celiac_deduction_in_force equals true
  definition celiac.celiac_family_members equals 1
  definition celiac.taxpayers_sharing_deduction equals 1
  assertion widowhood.widowhood_deduction = $300.00
  assertion celiac.celiac_deduction = $250.00
```
