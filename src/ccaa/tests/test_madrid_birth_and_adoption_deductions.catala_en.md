> Using Madrid_birth_and_adoption_deductions
> Using Fiscal_types

# Tests (Coder) — W2-M-05 Deducción por nacimiento o adopción de hijos y por adopción internacional (arts. 4 y 5)

Los tres importes del ticket son **cuantías fijas**, no umbrales de comparación: 721,70 euros por
hijo (arts. 4.1 y 5.1), los 721,70 euros adicionales por hijo que duplican la cuantía en el primer
período de un parto o adopción múltiple (art. 4.2) y el incremento del 50 % del art. 5.3 (1.082,55
euros por hijo). Ninguno se compara con una base, así que no hay `u - 0,01` / `u` / `u + 0,01` que
probar y cada test afirma el importe exacto que resulta del supuesto. Las fronteras que sí existen en
el texto son las del número de hijos (0, 1, 2 y 3), la del parto múltiple en el primer período y en
los siguientes y la de la modalidad de tributación con y sin prorrateo.

Cubren además la clase de entrada del ticket, `zero_divisor`: `taxpayers_sharing_deduction = 0` está
fuera de contrato (la precondición es un entero ≥ 1) y el módulo lo acota a 1 con
`Integer.max of (…, 1)`, de modo que no divide por cero. Los dos límites de base imponible del
art. 18.1 llegan como booleanos del ticket W2-M-17 y se prueban en sus tres combinaciones: solo el
primero incumplido, solo el segundo y los dos.

El prorrateo del art. 4.3 y del art. 5.3 exige convivencia con los dos progenitores **y** tributación
individual: en tributación conjunta, y también con un solo progenitor en tributación individual, la
deducción es única y el número de contribuyentes no se consulta.

## Artículo 4 — deducción por nacimiento o adopción de hijos

### Art. 4.1 — cuantía por hijo, sin incremento ni prorrateo

```catala
#[test]
declaration scope Test_Art4_One_Child_Single_Parent:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_One_Child_Single_Parent:
  # Art. 4.1: 721,70 euros por un hijo, sin prorrateo (convivencia con un solo progenitor).
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Art4_Zero_Children:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Zero_Children:
  # Frontera inferior del número de hijos: sin hijos nacidos o adoptados no hay cuantía.
  definition result.children_count equals 0
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art4_Two_Children_Single_Parent:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Two_Children_Single_Parent:
  # La cuantía es por hijo: 2 x 721,70 = 1.443,40 euros.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $1,443.40
```

```catala
#[test]
declaration scope Test_Art4_Three_Children_Single_Parent_Individual:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Three_Children_Single_Parent_Individual:
  # Con un solo progenitor no hay prorrateo aunque se tribute individualmente: el art. 4.3
  # lo condiciona a que los hijos convivan con ambos progenitores. 3 x 721,70 = 2.165,10.
  definition result.children_count equals 3
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $2,165.10
```

### Art. 4.2 — parto o adopción múltiple en el primer período

```catala
#[test]
declaration scope Test_Art4_Multiple_First_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Multiple_First_Period:
  # Art. 4.2: la cuantía del primer período se incrementa en 721,70 euros por cada hijo,
  # es decir, se duplica: 2 hijos x (721,70 + 721,70) = 2.886,80 euros, sin prorrateo.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $2,886.80
```

```catala
#[test]
declaration scope Test_Art4_Multiple_Second_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Multiple_Second_Period:
  # Art. 4.2: el incremento solo alcanza al primer período impositivo en que se aplica la
  # deducción; en los dos siguientes la cuantía vuelve a 721,70 euros por hijo (1.443,40).
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $1,443.40
```

```catala
#[test]
declaration scope Test_Art4_First_Period_Not_Multiple:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_First_Period_Not_Multiple:
  # El art. 4.2 exige parto o adopción múltiple: el primer período de un parto simple no
  # duplica nada.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

### Art. 4.3 — prorrateo por partes iguales en tributación individual

```catala
#[test]
declaration scope Test_Art4_Both_Parents_Individual_Prorated:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Both_Parents_Individual_Prorated:
  # Art. 4.3: convivencia con ambos progenitores y tributación individual. 721,70 / 2 = 360,85.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $360.85
```

```catala
#[test]
declaration scope Test_Art4_Both_Parents_Joint_Not_Prorated:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Both_Parents_Joint_Not_Prorated:
  # Art. 4.3: el prorrateo solo opera «si optaran por tributación individual»; en conjunta la
  # declaración es única y la cuantía se practica entera aunque el número de contribuyentes sea 2.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Art4_Multiple_First_Period_Both_Parents_Individual:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Multiple_First_Period_Both_Parents_Individual:
  # Art. 4.2 y 4.3 juntos: 2 hijos x 2 x 721,70 / 2 contribuyentes = 1.443,40 euros.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $1,443.40
```

```catala
#[test]
declaration scope Test_Art4_Prorated_Three_Taxpayers_Single_Rounding:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Prorated_Three_Taxpayers_Single_Rounding:
  # Art. 4.1 y 4.3: 721,70 / 3 = 240,5666... euros. Un solo redondeo (ADR 003 §3.c.1): 240,57 y
  # no 240,56, que es lo que daría truncar o redondear por pasos.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $240.57
```

```catala
#[test]
declaration scope Test_Art4_Zero_Divisor:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Zero_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es una precondición (entero >= 1) y el
  # valor fuera de contrato 0 se acota a 1 con `Integer.max of (..., 1)`, sin dividir por cero:
  # el importe queda entero (721,70) en lugar de desbordarse.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

### Art. 18.1 — límites de base imponible del art. 4

```catala
#[test]
declaration scope Test_Art4_Article_4_Income_Limit_Not_Met:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Article_4_Income_Limit_Not_Met:
  # Art. 18.1, párrafo segundo: base imponible superior a 30.930 euros individuales (o a
  # 37.322,20 conjuntos) y no hay derecho a la deducción. Se parte de una cuantía de 360,85
  # euros para que el test no pueda pasar por el valor cero de la regla base.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals false
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art4_Family_Unit_Income_Limit_Not_Met:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Family_Unit_Income_Limit_Not_Met:
  # Art. 18.1, párrafo tercero: suma de las bases imponibles de la unidad familiar superior a
  # 61.860 euros. Opera aunque se cumpla el límite del párrafo segundo.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals false
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art4_Both_Income_Limits_Not_Met:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Both_Income_Limits_Not_Met:
  # Los dos límites del art. 18.1 incumplidos a la vez: las excepciones están encadenadas, no
  # hermanadas, de modo que concurrir no lanza `Conflict` y el importe es cero.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals false
  definition result.family_unit_income_limit_met equals false
  assertion result.birth_or_adoption_deduction = $0.00
```

## Artículo 5 — deducción por adopción internacional de niños

### Art. 5.1 — cuantía por hijo adoptado

```catala
#[test]
declaration scope Test_Art5_One_Adopted_Child_Single_Parent:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_One_Adopted_Child_Single_Parent:
  # Art. 5.1: 721,70 euros por un hijo adoptado, sin incremento del art. 5.3 ni prorrateo.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Art5_Zero_Adopted_Children:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Zero_Adopted_Children:
  # Frontera inferior del número de hijos adoptados: sin adopción internacional no hay cuantía.
  definition result.adopted_children_count equals 0
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art5_Two_Adopted_Children_Single_Parent:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Two_Adopted_Children_Single_Parent:
  # La cuantía es por hijo adoptado: 2 x 721,70 = 1.443,40 euros.
  definition result.adopted_children_count equals 2
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $1,443.40
```

### Art. 5.3 — incremento del 50 % por convivencia con ambos padres adoptivos

```catala
#[test]
declaration scope Test_Art5_Both_Adoptive_Parents_Joint:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Both_Adoptive_Parents_Joint:
  # Art. 5.3: 721,70 x 1,5 = 1.082,55 euros por hijo. En tributación conjunta no hay prorrateo.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $1,082.55
```

```catala
#[test]
declaration scope Test_Art5_Both_Adoptive_Parents_Individual_Prorated:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Both_Adoptive_Parents_Individual_Prorated:
  # Art. 5.3: incremento del 50 % y prorrateo por partes iguales en tributación individual.
  # 1.082,55 / 2 = 541,275 euros, que con el redondeo único al céntimo son 541,28.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $541.28
```

```catala
#[test]
declaration scope Test_Art5_Two_Adopted_Children_Both_Parents_Individual:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Two_Adopted_Children_Both_Parents_Individual:
  # Art. 5.1 y 5.3: 2 hijos x 721,70 x 1,5 / 2 contribuyentes = 1.082,55 euros. La cadena se
  # compone en `decimal` y se redondea una sola vez (ADR 003 §3.c.1).
  definition result.adopted_children_count equals 2
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $1,082.55
```

```catala
#[test]
declaration scope Test_Art5_Both_Adoptive_Parents_Zero_Divisor:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Both_Adoptive_Parents_Zero_Divisor:
  # Clase `zero_divisor`: el valor fuera de contrato 0 se acota a 1 y el importe queda entero
  # (1.082,55) en lugar de dividir por cero.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $1,082.55
```

```catala
#[test]
declaration scope Test_Art5_Single_Parent_Individual_Not_Prorated:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Single_Parent_Individual_Not_Prorated:
  # El prorrateo del art. 5.3 exige que el niño conviva con ambos padres adoptivos: con un solo
  # progenitor la deducción es única aunque se tribute individualmente y el número de
  # contribuyentes sea 2.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $721.70
```

## Saneamiento de la tanda 2B (ADR 003 §4.1) — contadores de hijos negativos

El número de hijos es una precondición del llamador (entero ≥ 0) y, además, se acota con
`Integer.max of (…, 0)` en las cuatro ramas del `amount_coefficient`: el importe de una deducción en
cuota nunca es negativo, y en la rama del art. 4.2 el factor 2,0 del incremento amplificaría el signo.
El recorte no toca el prorrateo de los arts. 4.3 y 5.3 ni las excepciones de los límites del art. 18.1,
de modo que ningún caso genera `Conflict`.

```catala
#[test]
declaration scope Test_Art4_Negative_Children_Count:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Negative_Children_Count:
  definition result.children_count equals -1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  # 721,70 × (-1) serían -721,70: el contador acotado a 0 deja la deducción en 0,00.
  assertion result.birth_or_adoption_deduction = $0.00

#[test]
declaration scope Test_Art4_Negative_Children_Count_Multiple_First_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Negative_Children_Count_Multiple_First_Period:
  definition result.children_count equals -2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  # La rama del art. 4.2 duplica la cuantía (2,0 × -2 = -4) y el contador acotado a 0 la deja en
  # 0,00, sin que el incremento multiplique el signo.
  assertion result.birth_or_adoption_deduction = $0.00

#[test]
declaration scope Test_Art4_Negative_Children_Count_Prorated:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Negative_Children_Count_Prorated:
  definition result.children_count equals -1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  # El prorrateo del art. 4.3 se mantiene: -1 ÷ 2 = -0,5 y el contador acotado da 0,00.
  assertion result.birth_or_adoption_deduction = $0.00

#[test]
declaration scope Test_Art4_Negative_Children_Count_Limit_Not_Met:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Art4_Negative_Children_Count_Limit_Not_Met:
  definition result.children_count equals -1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals false
  definition result.family_unit_income_limit_met equals true
  # La excepción del art. 18.1 sigue siendo la que fija el resultado y no hay `Conflict` con la
  # regla general del art. 4.1: las dos condiciones no se solapan.
  assertion result.birth_or_adoption_deduction = $0.00

#[test]
declaration scope Test_Art5_Negative_Adopted_Children_Count:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Negative_Adopted_Children_Count:
  definition result.adopted_children_count equals -1
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # 721,70 × (-1) serían -721,70: el contador acotado a 0 deja la deducción en 0,00.
  assertion result.international_adoption_deduction = $0.00

#[test]
declaration scope Test_Art5_Negative_Adopted_Children_Count_Both_Parents:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Art5_Negative_Adopted_Children_Count_Both_Parents:
  definition result.adopted_children_count equals -2
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # La rama del art. 5.3 incrementa un 50 % (1,5 × -2 = -3) y prorratea entre dos: 1,5 × 0 ÷ 2 =
  # 0,00.
  assertion result.international_adoption_deduction = $0.00
```
