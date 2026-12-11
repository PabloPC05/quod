> Using Catalonia_birth_and_foster_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CT-03 Deducción por nacimiento o adopción de un hijo o de una hija o por acogimiento (art. 612-1)

Los tres importes del ticket son **cuantías fijas**, no umbrales de comparación: 300 euros en la
declaración conjunta de los progenitores (art. 612-1.1.a), 150 euros por progenitor en la
declaración individual (art. 612-1.1.b) y 300 euros en la declaración del progenitor de una familia
monoparental (art. 612-1.1.c). Ninguna se compara con una base, así que el ticket no declara
`boundary_thresholds`; lo que se fija aquí es el importe exacto de cada supuesto y sus dos céntimos
vecinos —`$299.99`, `$300.00` y `$300.01` para las cuantías de 300 euros, `$149.99`, `$150.00` y
`$150.01` para la de 150 euros—, que es donde se vería una cuantía mal copiada o un redondeo
indebido, más el suelo `$0` con su vecino `$0.01`.

Las fronteras que sí existen en el texto son las del supuesto: la modalidad de tributación
(conjunta frente a individual), la familia monoparental dentro de la declaración individual
(art. 612-1.1.c como excepción de la letra b) y el número de hijos o de menores acogidos (0, 1, 2 y
un contador negativo fuera de dominio). El apartado 2 extiende la misma deducción y las mismas
cuantías al acogimiento familiar de personas menores de edad, y el apartado 3 hace incompatibles la
deducción por adopción y la de acogimiento: la entrada `fostered_minors_not_adopted_in_period` ya
excluye a los adoptados en el período, de modo que el mismo menor no suma en las dos salidas.

Cubren también la clase de entrada del ticket, `negative_money`: los dos contadores son datos del
llamador y un valor negativo está fuera de contrato, así que el módulo lo acota en 0
(`Integer.max of (…, 0)`) y la deducción no hereda el signo (ADR 003 §4.1 y §4.4). Se prueba con un
contador negativo en las dos entradas y con la invariante `> -$0.01` sobre las dos salidas.

## Art. 612-1.1.a) — declaración conjunta de los progenitores: 300 euros por hijo

```catala
#[test]
declaration scope Test_Art612_1_1_a_Joint_One_Child:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_1_a_Joint_One_Child:
  # Art. 612-1.1.a): 300 euros en la declaración conjunta de los progenitores, por un hijo.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $300.00
  # Los dos céntimos vecinos de la cuantía de 300 euros: no es 299,99 ni 300,01.
  assertion result.birth_or_adoption_deduction != $299.99
  assertion result.birth_or_adoption_deduction != $300.01
```

```catala
#[test]
declaration scope Test_Art612_1_1_a_Joint_Two_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_1_a_Joint_Two_Children:
  # La cuantía es por cada hijo (ADR 005 §11): 2 × 300 = 600 euros en la conjunta.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Art612_1_1_a_Joint_With_Single_Parent_Flag:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_1_a_Joint_With_Single_Parent_Flag:
  # La familia monoparental de la letra c) es un supuesto de la declaración individual y no
  # altera la conjunta: la cuantía sigue siendo la de la letra a), 300 euros. El caso fija
  # que las tres ramas del apartado 1 son disjuntas y que no hay `Conflict` que silenciar.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $300.00
```

## Art. 612-1.1.b) — declaración individual: 150 euros por progenitor y por hijo

```catala
#[test]
declaration scope Test_Art612_1_1_b_Individual_One_Child:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_1_b_Individual_One_Child:
  # Art. 612-1.1.b): 150 euros para cada progenitor en la declaración individual, por un hijo.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $150.00
  # Los dos céntimos vecinos de la cuantía de 150 euros: no es 149,99 ni 150,01.
  assertion result.birth_or_adoption_deduction != $149.99
  assertion result.birth_or_adoption_deduction != $150.01
```

```catala
#[test]
declaration scope Test_Art612_1_1_b_Individual_Two_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_1_b_Individual_Two_Children:
  # La letra b) ya reparte los 300 euros de la conjunta entre los dos progenitores, y el
  # módulo no vuelve a prorratear: 2 × 150 = 300 euros para un progenitor.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $300.00
```

## Art. 612-1.1.c) — progenitor de una familia monoparental: 300 euros por hijo

```catala
#[test]
declaration scope Test_Art612_1_1_c_Single_Parent_One_Child:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_1_c_Single_Parent_One_Child:
  # Art. 612-1.1.c): el progenitor de una familia monoparental declara individualmente y
  # percibe la cuantía entera, 300 euros, no los 150 de la letra b).
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $300.00
  assertion result.birth_or_adoption_deduction != $299.99
  assertion result.birth_or_adoption_deduction != $300.01
```

```catala
#[test]
declaration scope Test_Art612_1_1_c_Single_Parent_Two_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_1_c_Single_Parent_Two_Children:
  # La cuantía de la letra c) también es por cada hijo: 2 × 300 = 600 euros.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $600.00
```

## Frontera inferior: sin hijos ni menores acogidos no hay deducción

```catala
#[test]
declaration scope Test_Zero_Children_And_Zero_Fostered:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Zero_Children_And_Zero_Fostered:
  # Suelo de los dos contadores: ni nacimiento ni acogimiento en el período, $0 en las dos
  # salidas y no el céntimo vecino.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $0.00
  assertion result.birth_or_adoption_deduction != $0.01
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction != $0.01
```

```catala
#[test]
declaration scope Test_Zero_Children_Individual_Single_Parent:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Zero_Children_Individual_Single_Parent:
  # El suelo no depende de la modalidad ni de la familia monoparental: sin hijos, $0.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $0.00
```

## Art. 612-1.2 — acogimiento familiar de personas menores de edad

```catala
#[test]
declaration scope Test_Art612_1_2_Foster_One_Minor_Joint:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_2_Foster_One_Minor_Joint:
  # Art. 612-1.2: el acogimiento genera la misma deducción y con las mismas cuantías que el
  # apartado 1, así que en la conjunta son 300 euros por menor acogido y 0 por nacimiento.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 1
  assertion result.birth_or_adoption_deduction = $0.00
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction != $299.99
  assertion result.foster_care_deduction != $300.01
```

```catala
#[test]
declaration scope Test_Art612_1_2_Foster_Two_Minors_Individual_Single_Parent:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_2_Foster_Two_Minors_Individual_Single_Parent:
  # La cuantía del acogimiento es la del apartado 1 que corresponda: con una familia
  # monoparental en declaración individual, 2 × 300 = 600 euros.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 2
  assertion result.foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Art612_1_2_Foster_Individual_One_Minor:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_2_Foster_Individual_One_Minor:
  # En la declaración individual de un progenitor que no forma familia monoparental, el
  # acogimiento vale los 150 euros de la letra b).
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 1
  assertion result.foster_care_deduction = $150.00
  assertion result.foster_care_deduction != $149.99
  assertion result.foster_care_deduction != $150.01
```

## Art. 612-1.3 — adopción y acogimiento son incompatibles: el menor adoptado no computa como acogido

```catala
#[test]
declaration scope Test_Art612_1_3_Adopted_Child_And_Fostered_Minors_Are_Separate:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Art612_1_3_Adopted_Child_And_Fostered_Minors_Are_Separate:
  # Art. 612-1.3: la misma persona menor de edad no puede generar las dos deducciones. El
  # hijo adoptado en el período entra solo por el contador del apartado 1 y el menor acogido
  # solo por el del apartado 2, de modo que cada salida cuenta una persona distinta.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 1
  assertion result.birth_or_adoption_deduction = $300.00
  assertion result.foster_care_deduction = $300.00
```

## Clase `negative_money` — contadores fuera de dominio acotados en 0

```catala
#[test]
declaration scope Test_Negative_Children_Counter_Is_Clamped_To_Zero:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Negative_Children_Counter_Is_Clamped_To_Zero:
  # Un contador negativo es un error de quien llama (ADR 003 §4.4), pero el importe de una
  # deducción en cuota nunca es negativo (ADR 003 §4.1): se acota en 0 y no propaga el signo.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals -3
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $0.00
  assertion result.birth_or_adoption_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Negative_Children_Counter_Individual_Single_Parent:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Negative_Children_Counter_Individual_Single_Parent:
  # El acotado no depende de la cuantía que resulte: con la letra c) y un contador fuera de
  # dominio, la salida sigue en el suelo legal y no en los −300 euros del signo heredado.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals -1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $0.00
  assertion result.birth_or_adoption_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Negative_Fostered_Counter_Is_Clamped_To_Zero:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_Negative_Fostered_Counter_Is_Clamped_To_Zero:
  # El contador de menores acogidos en negativo no puede restar de la deducción del
  # acogimiento: la salida es $0 y la del nacimiento sigue siendo la de su propio supuesto.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals -3
  assertion result.birth_or_adoption_deduction = $300.00
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction > -$0.01
```
