> Using Madrid_education_deductions

# Tests (Coder) — W2-M-11 Deducción por gastos educativos y por cuidado de hijos menores de tres años, mayores dependientes y personas con discapacidad (arts. 11 y 11 bis)

Cubre los nueve umbrales del ticket: los topes de **412,40**, **927,90** y **1.031** euros por hijo
(art. 11.4), los topes de **463,95** y **618,60** euros anuales (art. 11 bis.1) y los porcentajes del

El punto `u+0,01` de los topes no es alcanzable como salida y se documenta por el lado de la entrada: unas aportaciones de $1,855.84 dan $463.96 y se recortan a $463.95; 1.546,54 euros al 40 % dan $618.61 y se recortan a $618.60; y la base del art. 11.4 se recorta a $1,031.00 cuando el producto la supera ($1,031.01). La frontera se prueba en `u-0,01` y `u` en las salidas y en el importe de entrada que haría morder el tope.
**15 %**, **5 %**, **25 %** y **40 %** (arts. 11.3 y 11 bis.1).

Los topes son cotas de la deducción, no importes que se puedan rebasar: `$412.41` o `$927.91` no
existen por construcción, así que el tercer punto de frontera se prueba en el espacio de la entrada
—el gasto o la cuota que queda por encima del tope y que el tope absorbe— y el punto `u - 0,01` se
prueba además en el espacio de la salida, con un gasto o una cuota que producen exactamente un céntimo
menos que el tope. Los porcentajes no son cotas contra las que se compare una base, sino
multiplicadores del importe legal: se fijan con el importe exacto que producen (150,00 y 50,00 euros
sobre 1.000,00; 250,00 y 400,00 euros sobre 1.000,00 de cuotas).

Cada tope del art. 11.4 se prueba con su propio supuesto, porque los tres conviven y se eligen por
hijo: **412,40** cuando solo hay vestuario, **927,90** cuando hay gastos de escolaridad o de idiomas y
**1.031** para el hijo escolarizado en el primer ciclo de Educación Infantil, que sustituye a los dos
anteriores (test `Test_Art11_First_Cycle_Limit_Replaces_The_Nine_Hundred_Twenty_Seven`). Del art. 11
bis se prueba además que el 25 % y el 40 % eligen **cada uno su tope** y que no se pueden intercambiar.

Clases de entrada obligatorias del ticket:

- `zero_divisor`: `taxpayers_sharing_deduction = 0` es un valor fuera de contrato (la precondición del
  *scope* es un entero ≥ 1) y la guarda `Integer.max of (…, 1)` lo convierte en un divisor 1, igual que
  con un número negativo.
- `empty_and_singleton_list`: lista vacía de hijos, que da `$0.00` sin regla aparte, y listas de uno y
  de varios elementos.

Casos propios de estos artículos: la minoración de la base por becas y ayudas del art. 11.2 —que se
imputa primero a la escolaridad y a los idiomas y después al vestuario, y que no puede dejar la base
negativa—, la exclusión del vestuario en la base del primer ciclo de Educación Infantil (art. 11.2,
párrafo segundo), el prorrateo por partes iguales del art. 11.5 y el redondeo único de la lista y del
prorrateo (ADR 003 §3.d.1), que solo se distingue del redondeo por hijo con fracciones de céntimo: tres
hijos con 33,33 euros de vestuario dan 5,00 euros y no 5,01, y 100,05 euros de escolaridad entre dos
progenitores dan 7,50 y no 7,51.

No se prueban becas ni gastos negativos como supuesto regulado: son datos fuera de dominio del
llamador (ADR 003 §4.4), y los tests solo fijan que el *scope* no los convierte en una deducción
negativa (ADR 003 §4.1).

## Artículo 11 — porcentajes del apartado 3

```catala
#[test]
declaration scope Test_Art11_Empty_List:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin hijos que generen derecho no hay ninguna
  # cuantía que sumar y la deducción es cero (art. 11.1).
  definition result.students equals []
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art11_Singleton_Schooling_Fifteen_Percent:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Singleton_Schooling_Fifteen_Percent:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento, y art. 11.3.a): el 15 por ciento
  # de 1.000,00 euros de escolaridad y de enseñanza de idiomas son 150,00 euros, por debajo del tope
  # de 927,90 que abre la presencia de gastos de escolaridad.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Art11_Singleton_Uniform_Five_Percent:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Singleton_Uniform_Five_Percent:
  # Art. 11.3.b): el 5 por ciento de 1.000,00 euros de vestuario de uso exclusivo escolar son 50,00
  # euros. Sin gastos de escolaridad el tope aplicable es el de 412,40 euros, que no llega a morder.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $0.00
       -- school_uniform_amount: $1,000.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Art11_Both_Concepts_Sum:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Both_Concepts_Sum:
  # Art. 11.3: los dos porcentajes se suman sobre sus respectivas bases (150,00 + 50,00 = 200,00);
  # el tope de 927,90 euros que abre la escolaridad está muy por encima.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $1,000.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $200.00
```

## Artículo 11.4 — tope de 412,40 euros (sin gastos de escolaridad)

```catala
#[test]
declaration scope Test_Art11_Limit_412_40_Below:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Limit_412_40_Below:
  # Frontera `u - 0,01` del tope: 8.247,80 euros de vestuario dan el 5 por ciento, 412,39 euros, que
  # queda un céntimo por debajo del tope y es lo que se deduce.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $0.00
       -- school_uniform_amount: $8,247.80
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $412.39
```

```catala
#[test]
declaration scope Test_Art11_Limit_412_40_At:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Limit_412_40_At:
  # Frontera `u` del tope: 8.248,00 euros de vestuario dan exactamente 412,40 euros, que es el tope
  # del art. 11.4 para el hijo sin gastos de escolaridad.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $0.00
       -- school_uniform_amount: $8,248.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $412.40
```

```catala
#[test]
declaration scope Test_Art11_Limit_412_40_Above:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Limit_412_40_Above:
  # Frontera `u + 0,01` del tope en el espacio de la entrada: 8.248,20 euros de vestuario darían
  # 412,41 euros, pero «la cantidad a deducir no excederá de 412,40 euros» y el tope los absorbe.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $0.00
       -- school_uniform_amount: $8,248.20
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $412.40
```

## Artículo 11.4 — tope de 927,90 euros (con gastos de escolaridad)

```catala
#[test]
declaration scope Test_Art11_Limit_927_90_Below:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Limit_927_90_Below:
  # Frontera `u - 0,01` del tope de escolaridad: 6.185,93 euros dan el 15 por ciento, 927,8895 euros,
  # que redondea a 927,89 con el único redondeo de la cadena y queda un céntimo por debajo del tope.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $6,185.93
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $927.89
```

```catala
#[test]
declaration scope Test_Art11_Limit_927_90_At:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Limit_927_90_At:
  # Frontera `u` del tope: «En el caso de que el contribuyente tuviese derecho a practicar deducción
  # por gastos de escolaridad, el límite anterior se elevará a 927,90 euros». 6.186,00 euros de
  # escolaridad dan exactamente el tope.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $6,186.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $927.90
```

```catala
#[test]
declaration scope Test_Art11_Limit_927_90_Above:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Limit_927_90_Above:
  # Frontera `u + 0,01` del tope en el espacio de la entrada: 6.186,20 euros darían 927,93 euros y el
  # tope de 927,90 los absorbe.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $6,186.20
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $927.90
```

## Artículo 11.4 — tope de 1.031 euros (primer ciclo de Educación Infantil)

```catala
#[test]
declaration scope Test_Art11_First_Cycle_Limit_Below:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_First_Cycle_Limit_Below:
  # Frontera `u - 0,01` del tope del primer ciclo: 6.873,27 euros de escolaridad dan el 15 por
  # ciento, 1.030,9905 euros, que redondea a 1.030,99 con el único redondeo de la cadena.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $6,873.27
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: true
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,030.99
```

```catala
#[test]
declaration scope Test_Art11_First_Cycle_Limit_At:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_First_Cycle_Limit_At:
  # Frontera `u` del tope: «En el caso de hijos o descendientes que cursen durante el ejercicio
  # estudios del primer ciclo de Educación Infantil el límite … será de 1.031 euros por cada uno de
  # ellos». 6.873,33 euros dan 1.030,9995 euros, que redondea al tope exacto.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $6,873.33
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: true
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Art11_First_Cycle_Limit_Above:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_First_Cycle_Limit_Above:
  # Frontera `u + 0,01` del tope en el espacio de la entrada: 6.873,40 euros darían 1.031,01 euros y
  # el tope de 1.031,00 los absorbe.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $6,873.40
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: true
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Art11_First_Cycle_Limit_Replaces_The_Nine_Hundred_Twenty_Seven:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_First_Cycle_Limit_Replaces_The_Nine_Hundred_Twenty_Seven:
  # Art. 11.4, párrafo segundo: el tope del primer ciclo sustituye al del párrafo anterior. 6.900,00
  # euros de escolaridad darían 1.035,00 euros con el 15 por ciento; el tope aplicable es 1.031,00 y
  # no 927,90, que es el que regiría con el mismo gasto fuera del primer ciclo
  # (`Test_Art11_Limit_927_90_Above`).
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $6,900.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: true
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Art11_First_Cycle_Excludes_The_Uniform_Block:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_First_Cycle_Excludes_The_Uniform_Block:
  # Art. 11.2, párrafo segundo: en el primer ciclo la base «estará constituida exclusivamente por las
  # cantidades satisfechas por el concepto de escolaridad», así que el vestuario de ese hijo no entra
  # y la deducción es 150,00 euros (15 por ciento de 1.000,00) y no 200,00.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $1,000.00
       -- first_cycle_infant_education: true
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

## Artículo 11.2 — minoración de la base por becas y ayudas

```catala
#[test]
declaration scope Test_Art11_Grants_Reduce_The_Two_Blocks:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Grants_Reduce_The_Two_Blocks:
  # Art. 11.2, párrafo tercero: la base se minora en las becas. La beca de 200,00 euros se imputa a
  # la escolaridad (1.000,00 -> 800,00), así que la deducción es 15 % x 800,00 + 5 % x 500,00 =
  # 120,00 + 25,00 = 145,00 euros.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $500.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $200.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $145.00
```

```catala
#[test]
declaration scope Test_Art11_Grants_Exceeding_Schooling_Reduce_The_Uniform_Block:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Grants_Exceeding_Schooling_Reduce_The_Uniform_Block:
  # El exceso de la beca sobre la escolaridad consume el vestuario: de 1.200,00 euros, 1.000,00 se
  # imputan a la escolaridad y 200,00 al vestuario (500,00 -> 300,00). La deducción es 5 % x 300,00 =
  # 15,00 euros.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $500.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $1,200.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Art11_Grants_Exceeding_The_Whole_Base:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Grants_Exceeding_The_Whole_Base:
  # Una beca de 2.000,00 euros cubre los 1.500,00 euros de gastos: la base queda en cero —nunca
  # negativa, porque el precepto habla de una base de deducción— y la deducción es cero.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $500.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $2,000.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art11_First_Cycle_Grants_Reduce_Schooling_Only:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_First_Cycle_Grants_Reduce_Schooling_Only:
  # Art. 11.2, párrafos segundo y tercero, en el primer ciclo: la base es solo la escolaridad, de modo
  # que la beca de 500,00 euros la deja en 500,00 y el vestuario no interviene. Deducción: 15 % x
  # 500,00 = 75,00 euros.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $1,000.00
       -- first_cycle_infant_education: true
       -- grants_covering_expenses: $500.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $75.00
```

## Artículo 11.5 — prorrateo entre progenitores

```catala
#[test]
declaration scope Test_Art11_Share_Two_Taxpayers:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Share_Two_Taxpayers:
  # Art. 11.5: «el importe de la deducción se prorrateará por partes iguales en la declaración de cada
  # uno de ellos». 150,00 euros entre dos progenitores son 75,00 en cada declaración.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Art11_Share_Three_Taxpayers:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Share_Three_Taxpayers:
  # El precepto reparte «por partes iguales» y el número de contribuyentes lo aporta el llamador: entre
  # tres, 150,00 euros son 50,00 en cada declaración.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Art11_Zero_Sharing_Taxpayers_Guarded:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Zero_Sharing_Taxpayers_Guarded:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction = 0` está fuera de contrato (la precondición
  # es un entero ≥ 1) y la guarda `Integer.max of (…, 1)` lo lleva a un divisor 1, con lo que la
  # deducción no se divide y vale los 150,00 euros del hijo.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Art11_Negative_Sharing_Taxpayers_Guarded:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Negative_Sharing_Taxpayers_Guarded:
  # Un número negativo de contribuyentes también está fuera de contrato: la guarda lo lleva a 1 y el
  # signo negativo no invierte el importe de la deducción (ADR 003 §4.4).
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: -2
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

## Artículo 11 — redondeo único y suma de varios hijos

```catala
#[test]
declaration scope Test_Art11_Single_Rounding_Of_The_List:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Single_Rounding_Of_The_List:
  # ADR 003 §3.d.1: la lista se compone en `decimal` y se convierte a `money` una sola vez. Tres
  # hijos con 33,33 euros de vestuario dan 1,6665 euros cada uno; la suma exacta es 4,9995 y redondea
  # a 5,00 euros, mientras que el redondeo por hijo daría 1,67 x 3 = 5,01.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $0.00
       -- school_uniform_amount: $33.33
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     };
     Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $0.00
       -- school_uniform_amount: $33.33
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     };
     Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $0.00
       -- school_uniform_amount: $33.33
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $5.00
```

```catala
#[test]
declaration scope Test_Art11_Single_Rounding_Of_The_Prorateo:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Single_Rounding_Of_The_Prorateo:
  # ADR 003 §3.d.1: el prorrateo se hace en `decimal` y se redondea una sola vez al final. El 15 por
  # ciento de 100,05 euros es 15,0075 y su mitad 7,50375, que redondea a 7,50; redondear el 15 por
  # ciento antes de dividir daría 15,01 entre dos = 7,505 -> 7,51.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $100.05
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $7.50
```

```catala
#[test]
declaration scope Test_Art11_Two_Students_With_Different_Shares:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Two_Students_With_Different_Shares:
  # El prorrateo del art. 11.5 es por hijo: cada uno lleva su propio número de contribuyentes. El
  # primer hijo (150,00 euros entre dos) aporta 75,00 y el segundo (50,00 euros sin prorrateo) 50,00;
  # la deducción de la declaración es 125,00 euros.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 2
     };
     Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $0.00
       -- school_uniform_amount: $1,000.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $125.00
```

## Artículo 11 — límite de base imponible y datos fuera de dominio

```catala
#[test]
declaration scope Test_Art11_Income_Limit_Not_Met:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Income_Limit_Not_Met:
  # Art. 18.2: «Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos
  # 10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis aquellos contribuyentes cuya base imponible … no
  # supere la cantidad … resultante de multiplicar por 30.930 el número de miembros de dicha unidad
  # familiar». Con el límite sin cumplir no hay deducción aunque haya 1.000,00 euros de escolaridad.
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: $1,000.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art11_Negative_Schooling_Amount_Does_Not_Reduce:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction

scope Test_Art11_Negative_Schooling_Amount_Does_Not_Reduce:
  # Un gasto de escolaridad negativo es un dato fuera de dominio del llamador (ADR 003 §4.4): la base
  # se acota en cero y la deducción, que es una minoración en cuota, nunca es negativa (ADR 003 §4.1).
  definition result.students equals
    [Madrid_education_deductions.MadridStudentEducationExpenses {
       -- schooling_and_languages_amount: -$1,000.00
       -- school_uniform_amount: $0.00
       -- first_cycle_infant_education: false
       -- grants_covering_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.00
```

## Artículo 11 bis — porcentajes del apartado 1

```catala
#[test]
declaration scope Test_Art11Bis_Twenty_Five_Percent:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Twenty_Five_Percent:
  # Art. 11 bis.1, párrafo primero: «el 25 por ciento de las cuotas ingresadas por tales
  # cotizaciones». 1.000,00 euros de cuotas dan 250,00 euros, por debajo del tope de 463,95.
  definition result.household_employee_contributions equals $1,000.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Art11Bis_Forty_Percent:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Forty_Percent:
  # Art. 11 bis.1, párrafo segundo: «En el caso de contribuyentes que sean titulares de una familia
  # numerosa la deducción será del 40 por ciento de las cuotas ingresadas». Las mismas 1.000,00 euros
  # dan 400,00 euros, por debajo del tope de 618,60.
  definition result.household_employee_contributions equals $1,000.00
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $400.00
```

## Artículo 11 bis.1 — tope de 463,95 euros (sin familia numerosa)

```catala
#[test]
declaration scope Test_Art11Bis_Limit_463_95_Below:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Limit_463_95_Below:
  # Frontera `u - 0,01` del tope: 1.855,76 euros de cuotas dan el 25 por ciento, 463,94 euros, un
  # céntimo por debajo del tope.
  definition result.household_employee_contributions equals $1,855.76
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.94
```

```catala
#[test]
declaration scope Test_Art11Bis_Limit_463_95_At:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Limit_463_95_At:
  # Frontera `u` del tope: 1.855,80 euros de cuotas dan exactamente los 463,95 euros del límite
  # anual del párrafo primero.
  definition result.household_employee_contributions equals $1,855.80
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.95
```

```catala
#[test]
declaration scope Test_Art11Bis_Limit_463_95_Above:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Limit_463_95_Above:
  # Frontera `u + 0,01` del tope en el espacio de la entrada: 1.855,84 euros darían 463,96 euros y el
  # tope anual de 463,95 los absorbe.
  definition result.household_employee_contributions equals $1,855.84
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.95
```

## Artículo 11 bis.1 — tope de 618,60 euros (titular de familia numerosa)

```catala
#[test]
declaration scope Test_Art11Bis_Limit_618_60_Below:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Limit_618_60_Below:
  # Frontera `u - 0,01` del tope de la familia numerosa: 1.546,47 euros de cuotas dan el 40 por
  # ciento, 618,588 euros, que redondea a 618,59 con el único redondeo de la cadena.
  definition result.household_employee_contributions equals $1,546.47
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.59
```

```catala
#[test]
declaration scope Test_Art11Bis_Limit_618_60_At:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Limit_618_60_At:
  # Frontera `u` del tope: 1.546,50 euros de cuotas dan exactamente los 618,60 euros del límite anual
  # del párrafo segundo.
  definition result.household_employee_contributions equals $1,546.50
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Art11Bis_Limit_618_60_Above:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Limit_618_60_Above:
  # Frontera `u + 0,01` del tope en el espacio de la entrada: 1.546,54 euros darían 618,616 euros y el
  # tope de 618,60 los absorbe.
  definition result.household_employee_contributions equals $1,546.54
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Art11Bis_Large_Family_Selects_Its_Own_Limit:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Large_Family_Selects_Its_Own_Limit:
  # El 40 por ciento lleva su propio tope: 2.000,00 euros de cuotas darían 800,00 euros y el límite
  # aplicable es 618,60, no 463,95.
  definition result.household_employee_contributions equals $2,000.00
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Art11Bis_Twenty_Five_Percent_Keeps_Its_Own_Limit:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Twenty_Five_Percent_Keeps_Its_Own_Limit:
  # Y el 25 por ciento conserva el suyo: las mismas 2.000,00 euros de cuotas dan 500,00 euros, que el
  # límite de 463,95 absorbe. Los dos pares no se intercambian (nota 10 del módulo).
  definition result.household_employee_contributions equals $2,000.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.95
```

## Artículo 11 bis — límite de base imponible y datos fuera de dominio

```catala
#[test]
declaration scope Test_Art11Bis_Income_Limit_Not_Met:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Income_Limit_Not_Met:
  # Art. 18.2: el art. 11 bis está en la lista de deducciones sometidas al límite de base imponible.
  # Sin el límite no hay deducción aunque las cuotas sean de 1.000,00 euros.
  definition result.household_employee_contributions equals $1,000.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art11Bis_Zero_Contributions:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Zero_Contributions:
  # Sin cuotas ingresadas no hay base de la deducción: el 25 por ciento de cero es cero.
  definition result.household_employee_contributions equals $0.00
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art11Bis_Negative_Contributions_Do_Not_Reduce:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction

scope Test_Art11Bis_Negative_Contributions_Do_Not_Reduce:
  # Unas cuotas negativas son un dato fuera de dominio (ADR 003 §4.4) y la deducción en cuota se acota
  # en cero: no puede convertirse en un aumento de la cuota diferencial (ADR 003 §4.1).
  definition result.household_employee_contributions equals -$1,000.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0.00
```
