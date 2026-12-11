> Using LaRioja_birth_and_adoption_deduction
> Using Fiscal_types

# Tests (Coder) — W2-LR-04 Deducción por nacimiento y adopción de hijos (art. 32.1 de La Rioja)

El único umbral del ticket es el «tercero y sucesivos» del art. 32.1.c): no es un umbral en dinero
sino un número de orden entero, de modo que sus puntos de frontera son los órdenes 2 (el segundo
hijo, 750,00 euros), 3 (el tercero, ya en la cuantía de 900,00) y 4 (el cuarto, que sigue en 900,00);
no existen `u - 0,01` ni `u + 0,01` en un ordinal y se prueban los tres valores enteros. Las cuantías
de 600, 750, 900 y 60 euros son importes fijos, no umbrales de comparación, y se prueban por su valor
exacto y por los que resultan de repartirlos.

El reparto del párrafo segundo se prueba en las dos modalidades: `taxpayers_sharing_deduction = 2` en
las declaraciones individuales de los dos progenitores —600 / 2 = 300,00 euros y 750 / 2 = 375,00— y
`taxpayers_sharing_deduction = 1` en la conjunta, que aplica la totalidad. El párrafo tercero se
prueba con el ejemplo publicado del Manual de Renta 2025: un hijo que es el primero para la madre y el
segundo para el padre da 300,00 + 375,00 = **675,00** euros en la declaración conjunta, y cuando los
dos órdenes coinciden la suma de las dos mitades devuelve la totalidad. Las tres clases de entrada del
ticket se cubren así: `empty_and_singleton_list` con la lista vacía y con listas de un solo hijo;
`zero_divisor` con `taxpayers_sharing_deduction` a 0, que es la precondición entero ≥ 1 que el módulo
blinda con `Integer.max`; y `boundary_dates` con la fecha de devengo del ejercicio, `|2026-12-31|`,
que es la fecha a la que el art. 32.1 exige la convivencia con el hijo y que el llamador acredita
antes de construir la lista.

Los importes esperados están calculados a mano desde el art. 32.1, sin ejecutar el módulo.

## Lista vacía — clase `empty_and_singleton_list`

```catala
#[test]
declaration scope Test_W2LR04_Empty_List_Individual:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Empty_List_Individual:
  # Sin hijos nacidos o adoptados en el período no hay cuantía que sumar: la deducción es $0.00.
  definition result.born_or_adopted_children equals
      []
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR04_Empty_List_Joint:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Empty_List_Joint:
  # La lista vacía tampoco aporta nada en la declaración conjunta: la modalidad reparte el importe de
  # los hijos, y sin hijos no hay importe.
  definition result.born_or_adopted_children equals
      []
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## Art. 32.1.a) — el primer hijo, 600 euros

```catala
#[test]
declaration scope Test_W2LR04_First_Child_Single_Taxpayer:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_First_Child_Single_Taxpayer:
  # Art. 32.1.a): «600 euros, cuando se trate del primero». Un solo contribuyente con derecho y un
  # hijo que no convive con un segundo progenitor: 600,00 euros íntegros en la declaración
  # individual.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR04_First_Child_Shared_Individual:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_First_Child_Shared_Individual:
  # Art. 32.1, párrafo segundo: el hijo convive con los dos progenitores y la declaración es
  # individual, de modo que el importe «se practicará por mitad»: 600 / 2 = 300,00 euros. Es la
  # mitad que el Manual de Renta 2025 atribuye a la madre con un hijo común.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Present content 1 }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR04_First_Child_Differing_Order_Individual:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_First_Child_Differing_Order_Individual:
  # Art. 32.1, párrafo tercero: «ambos se aplicarán la deducción que corresponda en función del
  # número de hijos preexistente». En la declaración individual de este contribuyente el hijo es el
  # primero y su mitad es 600 / 2 = 300,00 euros, aunque para el otro progenitor sea el segundo: el
  # orden ajeno solo interviene en la declaración conjunta.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Present content 2 }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $300.00
```

## Art. 32.1.b) — el segundo hijo, 750 euros

```catala
#[test]
declaration scope Test_W2LR04_Second_Child_Single_Taxpayer:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Second_Child_Single_Taxpayer:
  # Art. 32.1.b): «750 euros, cuando se trate del segundo». Es el punto inferior de la frontera del
  # «tercero y sucesivos»: el segundo hijo todavía cobra la cuantía intermedia.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2LR04_Second_Child_Shared_Individual:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Second_Child_Shared_Individual:
  # Art. 32.1.b) y párrafo segundo: 750 / 2 = 375,00 euros en la declaración individual. Es la mitad
  # que el Manual de Renta 2025 atribuye al padre con un hijo preexistente y un nacimiento común.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Present content 1 }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $375.00
```

## Art. 32.1.c) — el tercero y sucesivos, 900 euros

```catala
#[test]
declaration scope Test_W2LR04_Third_Child_Boundary:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Third_Child_Boundary:
  # Frontera del «tercero y sucesivos» en su valor exacto: art. 32.1.c), «900 euros, cuando se trate
  # del tercero y sucesivos». Es el punto u del umbral.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2LR04_Fourth_Child_Boundary:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Fourth_Child_Boundary:
  # El valor siguiente al umbral: el cuarto hijo sigue en los 900,00 euros de la letra c) («y
  # sucesivos»), sin cuantía nueva.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 4 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
```

## Art. 32.1, párrafo cuarto — nacimientos o adopciones múltiples, +60 euros por hijo

```catala
#[test]
declaration scope Test_W2LR04_Multiple_Birth_First_Child:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Multiple_Birth_First_Child:
  # Art. 32.1, párrafo cuarto: «En caso de nacimientos o adopciones múltiples, la deducción que
  # corresponde a cada hijo se incrementará en 60 euros»: 600,00 + 60,00 = 660,00 euros.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: true -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2LR04_Multiple_Birth_Third_Child_Shared_Individual:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Multiple_Birth_Third_Child_Shared_Individual:
  # El incremento se suma a la cuantía del hijo antes del reparto del párrafo segundo:
  # (900,00 + 60,00) / 2 = 480,00 euros en la declaración individual de cada progenitor.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: true -- other_parent_child_order: Present content 3 }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $480.00
```

## Párrafo segundo y tercero — la declaración conjunta

```catala
#[test]
declaration scope Test_W2LR04_Joint_Same_Order:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Joint_Same_Order:
  # Art. 32.1, párrafo segundo: en la conjunta «se aplicará en la misma la totalidad del importe que
  # corresponda por esta deducción». Con el mismo orden para los dos progenitores, la suma de las
  # dos mitades del párrafo tercero —(600,00 + 600,00) / 2— devuelve esa totalidad: 600,00 euros.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Present content 1 }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR04_Joint_Differing_Orders:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Joint_Differing_Orders:
  # Art. 32.1, párrafo tercero: con números de orden distintos, la conjunta aplica «la suma de lo que
  # a cada uno correspondería si la declaración fuera individual»: 600 / 2 + 750 / 2 = 300,00 + 375,00
  # = 675,00 euros. Es el ejemplo publicado del Manual de Renta 2025.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Present content 2 }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $675.00
```

```catala
#[test]
declaration scope Test_W2LR04_Joint_Single_Parent_Third_Child:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Joint_Single_Parent_Third_Child:
  # Con un solo progenitor con derecho —el hijo no convive con un segundo progenitor— la conjunta
  # aplica la totalidad del art. 32.1.c): 900,00 euros.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2LR04_Joint_Multiple_Birth:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Joint_Multiple_Birth:
  # Art. 32.1, párrafos tercero y cuarto, con el mismo orden: (600,00 + 60,00) dos veces, por mitad,
  # da la totalidad incrementada del hijo múltiple: 660,00 euros.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: true -- other_parent_child_order: Present content 1 }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $660.00
```

## Suma de varios hijos y orden del redondeo

```catala
#[test]
declaration scope Test_W2LR04_Two_Children_Shared_Individual:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Two_Children_Shared_Individual:
  # Dos hijos compartidos con el otro progenitor y órdenes coincidentes: 600 / 2 + 750 / 2 =
  # 300,00 + 375,00 = 675,00 euros en la declaración individual de este contribuyente.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Present content 1 };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Present content 2 }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $675.00
```

```catala
#[test]
declaration scope Test_W2LR04_Single_Rounding_At_End:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Single_Rounding_At_End:
  # ADR 003 §3.d: los repartos se arrastran en `decimal` y la conversión a `money` es única, al
  # final. Con dos hijos de 600,00 y 750,00 euros repartidos entre siete contribuyentes la suma es
  # 600 / 7 + 750 / 7 = 192,857…, que redondeada una sola vez da 192,86 euros; redondear cada mitad
  # por separado habría dado 192,85 (85,71 + 107,14). El reparto entre siete está fuera de la
  # precondición del llamador y solo fija el orden del redondeo.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Present content 1 };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Present content 2 }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.birth_or_adoption_deduction = $192.86
```

## Clase `zero_divisor` — contribuyentes con derecho fuera de la precondición

```catala
#[test]
declaration scope Test_W2LR04_Zero_Taxpayers_Sharing:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Zero_Taxpayers_Sharing:
  # `taxpayers_sharing_deduction` es una precondición de la spec (entero ≥ 1). Un cero fuera de
  # contrato no llega al denominador porque el módulo lo acota con `Integer.max of (…, 1)` (ADR 003
  # §3.e.2): el hijo se trata como no compartido y la deducción es 600,00 euros, no un error.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction = $600.00
```

## Clase `boundary_dates` — la fecha de devengo del ejercicio

```catala
#[test]
declaration scope Test_W2LR04_Accrual_Date_End_Of_Period:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_W2LR04_Accrual_Date_End_Of_Period:
  # Art. 32.1: el hijo tiene que «conviva con el contribuyente en la fecha de devengo del impuesto»,
  # que es el fin del período impositivo, |2026-12-31| (art. 61.3.ª LIRPF). La convivencia es un
  # hecho del llamador y la lista llega ya filtrada por esa fecha: el único hijo computado —nacido el
  # |2026-01-31|, esto es, dentro del período y con convivencia a su cierre— aporta la cuantía del
  # primer hijo, 600,00 euros.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```
