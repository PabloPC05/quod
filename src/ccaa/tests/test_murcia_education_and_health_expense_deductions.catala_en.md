> Using Murcia_education_and_health_expense_deductions
> Using Fiscal_types

# Tests (Coder) — W2-MU-16. Deducciones por enseñanza de idiomas, cristales graduados y gastos de enfermedades raras (arts. 1.Diecisiete, 1.Veintiuno y 1.Veintitrés)

Los umbrales del ticket se prueban en sus tres puntos, y los importes se prueban en el espacio de la
entrada, que es donde se mueven las deducciones.

- **Límite de renta de 25.000,00 euros en individual** (art. 1.Diecisiete.1): 24.999,99 dan derecho a
  la deducción (`u - 0,01`), 25.000,00 no (`u`) y 25.000,01 tampoco (`u + 0,01`). «Sea inferior a» es
  `<` (ADR 003 §1.1), así que el valor exacto queda fuera. Los tres puntos llevan el importe íntegro
  en la base general, para que la frontera se lea como el literal del umbral, y
  `Test_W2MU16_Coder_Ingresos_Individual_Suma_De_Las_Dos_Bases` prueba además que lo que se compara
  es la suma de la general y la del ahorro.
- **Límite de renta de 40.000,00 euros en conjunta** (art. 1.Diecisiete.1): 39.999,99 dan derecho
  (`u - 0,01`), 40.000,00 no (`u`) y 40.000,01 tampoco (`u + 0,01`), con el importe íntegro en la base
  general y la suma de las dos bases en
  `Test_W2MU16_Coder_Ingresos_Conjunta_Suma_De_Las_Dos_Bases`.
- **Tope de 300,00 euros por hijo** (art. 1.Diecisiete.1): el 15 por 100 de 1.999,93 euros da 299,9895
  → 299,99 (`u - 0,01`), el de 2.000,00 euros da 300,00 exactos (`u`) y el de 2.000,07 euros da
  300,0105 → 300,01 antes del tope, que lo recorta a 300,00 (`u + 0,01`).
- **Tope de 100,00 euros por declaración** (art. 1.Veintiuno): el 30 por 100 de 333,30 euros da 99,99
  (`u - 0,01`), el de 333,33 euros da 99,999 → 100,00 (`u`) y el de 333,37 euros da 100,011 → 100,01
  antes del tope, que lo recorta a 100,00 (`u + 0,01`).
- **Límite de 300,00 euros por declaración** (art. 1.Veintitrés): 299,99 (`u - 0,01`), 300,00 (`u`) y
  300,01 recortado a 300,00 (`u + 0,01`).
- **El 15 por 100 y el 30 por 100** no son importes con céntimos: sus tres puntos son los del producto,
  14,99 / 15,00 / 15,01 euros de deducción (con 99,93, 100,00 y 100,07 euros de gasto) y 29,99 / 30,00
  / 30,01 (con 99,97, 100,00 y 100,03 euros de gasto). El **12 años** del art. 1.Veintiuno no es una
  frontera que este módulo pueda probar: la `catala-metadata` congelada recibe el importe ya depurado
  por el llamador y no la edad (decisión 6 del módulo).

Clases de entrada obligatorias del ticket:

- `negative_money`: un gasto de -$50.00 no resta de la deducción; aporta `$0` en los tres *scopes`
  (ADR 003 §4.1).
- `zero_divisor`: `taxpayers_sharing_deduction = 0` —el divisor del reparto del art. 1.Diecisiete.2,
  por debajo de su precondición— se blinda con `Integer.max of (…, 1)`, de modo que el reparto queda
  en la deducción íntegra del hijo y no en una división por cero (ADR 003 §4.4).
- `empty_and_singleton_list`: la lista vacía de hijos da `$0.00` sin regla aparte, porque
  `Decimal.sum` de una lista vacía es cero, y la lista de un solo hijo es el caso normal.
- `$0`: el gasto de `$0.00` y el de `$0.01` no generan deducción en ninguno de los tres *scopes* salvo
  en el de enfermedades raras, que al aplicarse el 100 por 100 de las cantidades devuelve `$0.01`.

Redondeo único al cerrar la suma (ADR 003 §3.d.1 y decisión 4 del módulo):
`Test_W2MU16_Coder_Idiomas_Redondeo_Unico_Al_Cerrar_La_Suma` fija el criterio con dos hijos de 0,10
euros —cada 15 por 100 es 0,015 y la suma 0,03, frente a los 0,04 de un redondeo por sumando—, y
`Test_W2MU16_Coder_Idiomas_Tope_Por_Hijo` separa el tope por hijo del tope agregado: 2.000,00 y
100,00 euros de gasto dan 300,00 + 15,00 = 315,00.

Los importes esperados están calculados a mano desde los tres artículos y el redondeo de `money` de
`src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo.

## 1. Art. 1.Diecisiete.1 y .2 — límite de renta de 25.000 euros en individual

```catala
#[test]
declaration scope Test_W2MU16_Coder_Ingresos_Individual_u_menos_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Ingresos_Individual_u_menos_0_01:
  # u - 0,01 del límite de renta en individual: 24.999,99 euros son «inferior a 25.000 euros», así que
  # la deducción se aplica: 15 % de 100,00 = 15,00.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Ingresos_Individual_u:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Ingresos_Individual_u:
  # u del límite: 25.000,00 euros exactos no son «inferiores a 25.000 euros» y el límite es estricto
  # en las dos modalidades (ADR 003 §1.1), así que la deducción es cero.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Ingresos_Individual_u_mas_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Ingresos_Individual_u_mas_0_01:
  # u + 0,01 del límite: 25.000,01 euros, un céntimo por encima del umbral, retiran la deducción. El
  # importe del punto va íntegro en la base general para que la frontera se lea como el literal del
  # umbral; la suma de las dos bases se prueba en el test siguiente.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Ingresos_Individual_Suma_De_Las_Dos_Bases:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Ingresos_Individual_Suma_De_Las_Dos_Bases:
  # El límite se mide sobre la suma de la base imponible general y la del ahorro (art. 1.Diecisiete.1),
  # no sobre una sola de ellas: 24.000,00 + 1.000,01 = 25.000,01 euros retiran la deducción, mientras
  # que la base general por sí sola —24.000,00 euros— la habría concedido.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $1,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

## 2. Art. 1.Diecisiete.1 — límite de renta de 40.000 euros en conjunta

```catala
#[test]
declaration scope Test_W2MU16_Coder_Ingresos_Conjunta_u_menos_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Ingresos_Conjunta_u_menos_0_01:
  # u - 0,01 del límite en tributación conjunta: 39.999,99 euros dan derecho a la deducción. El
  # precepto fija un umbral propio para cada modalidad y el punto va íntegro en la base general para
  # que la frontera se lea como el literal del umbral.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Ingresos_Conjunta_u:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Ingresos_Conjunta_u:
  # u del límite en conjunta: 40.000,00 euros exactos quedan fuera del «inferior a» del precepto.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Ingresos_Conjunta_u_mas_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Ingresos_Conjunta_u_mas_0_01:
  # u + 0,01 del límite en conjunta: 40.000,01 euros retiran la deducción.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Ingresos_Conjunta_Suma_De_Las_Dos_Bases:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Ingresos_Conjunta_Suma_De_Las_Dos_Bases:
  # La suma de las dos bases es la que se compara con el umbral de 40.000 euros: 30.000,00 + 10.000,01
  # = 40.000,01 euros retiran la deducción en conjunta, mientras que la base general por sí sola
  # —30.000,00 euros— la habría concedido.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

## 3. Art. 1.Diecisiete.1 — el 15 por 100

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_15_por_100_u_menos_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_15_por_100_u_menos_0_01:
  # u - 0,01 del producto del 15 por 100: 99,93 × 15 % = 14,9895, que redondeado una sola vez es
  # 14,99.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $99.93
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $14.99
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_15_por_100_u:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_15_por_100_u:
  # u del producto del 15 por 100: 100,00 × 15 % = 15,00 exactos.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_15_por_100_u_mas_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_15_por_100_u_mas_0_01:
  # u + 0,01 del producto del 15 por 100: 100,07 × 15 % = 15,0105, que redondeado es 15,01.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.07
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $15.01
```

## 4. Art. 1.Diecisiete.1 — tope de 300 euros por hijo

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Tope_300_u_menos_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Tope_300_u_menos_0_01:
  # u - 0,01 del tope por hijo: 1.999,93 × 15 % = 299,9895 → 299,99, un céntimo por debajo de los
  # 300 euros del art. 1.Diecisiete.1.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $1,999.93
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Tope_300_u:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Tope_300_u:
  # u del tope por hijo: 2.000,00 × 15 % = 300,00 exactos, que es el límite «por hijo» del precepto.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $2,000.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Tope_300_u_mas_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Tope_300_u_mas_0_01:
  # u + 0,01 del tope por hijo: 2.000,07 × 15 % = 300,0105, que compuesto es $300.01 antes del tope;
  # el límite lo recorta a 300,00.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $2,000.07
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Tope_300_Cuanto_Mas_Gasto:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Tope_300_Cuanto_Mas_Gasto:
  # El tope es un límite absoluto por hijo: 10.000,00 × 15 % son 1.500,00 y la deducción sigue siendo
  # 300,00. No hay proporcionalidad por encima del límite.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $10,000.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Tope_Por_Hijo:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Tope_Por_Hijo:
  # ADR 004 §8: el tope es por hijo. 2.000,00 al 15 % son 300,00 (agota su límite) y 100,00 al 15 %
  # son 15,00: total 315,00. Un tope único sobre la suma habría dado 300,00.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $2,000.00
     }; Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $315.00
```

## 5. Art. 1.Diecisiete.2 — prorrateo entre declarantes

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Prorrateo_Dos_Declarantes:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Prorrateo_Dos_Declarantes:
  # Art. 1.Diecisiete.2: 15 % de 1.000,00 = 150,00, repartidos por partes iguales entre dos
  # declarantes: 75,00 en cada declaración.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $1,000.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.language_learning_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Prorrateo_Divisor_Cero:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Prorrateo_Divisor_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction = 0` está por debajo de la precondición del
  # art. 1.Diecisiete.2 («partes iguales» exige al menos uno), pero el módulo blinda el divisor con
  # `Integer.max of (…, 1)` (ADR 003 §4.4), así que el reparto queda en la deducción íntegra del hijo:
  # 15 % de 1.000,00 = 150,00, y no una división por cero.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $1,000.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.language_learning_deduction = $150.00
```

## 6. Art. 1.Diecisiete.1 — lista vacía, importe cero y redondeo

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Sin_Hijos:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Sin_Hijos:
  # Clase `empty_and_singleton_list`: sin hijos no hay gasto que deducir. `Decimal.sum` de la lista
  # vacía es cero, así que la salida es $0.00 sin regla aparte.
  definition result.entitled_children equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Gasto_Cero:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Gasto_Cero:
  # Clase `$0`: un gasto de $0.00 no genera deducción.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Gasto_Un_Centimo:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Gasto_Un_Centimo:
  # Clase `$0`: un gasto de $0.01 da 15 % × 0,01 = 0,0015, que redondeado una sola vez es 0,00.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $0.01
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Gasto_Negativo:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Gasto_Negativo:
  # Clase `negative_money`: un gasto de -$50.00 es una entrada fuera de dominio y aporta $0, no resta
  # de la deducción del otro hijo (ADR 003 §4.1): 0,00 + 15,00 = 15,00.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: -$50.00
     }; Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $100.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Idiomas_Redondeo_Unico_Al_Cerrar_La_Suma:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_W2MU16_Coder_Idiomas_Redondeo_Unico_Al_Cerrar_La_Suma:
  # Decisión 4 del módulo y ADR 003 §3.d.1: la cadena se compone en `decimal` y se convierte a `money`
  # una sola vez sobre la suma. Dos hijos de 0,10 euros dan 0,015 + 0,015 = 0,03; un redondeo por
  # sumando habría dado 0,02 + 0,02 = 0,04.
  definition result.entitled_children equals
    [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $0.10
     }; Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense {
       -- language_course_expense: $0.10
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.03
```

## 7. Art. 1.Veintiuno — el 30 por 100 y el tope de 100 euros

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_30_por_100_u_menos_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_30_por_100_u_menos_0_01:
  # u - 0,01 del producto del 30 por 100: 99,97 × 30 % = 29,991 → 29,99.
  definition result.optical_aid_expenses equals $99.97
  assertion result.optical_aid_deduction = $29.99
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_30_por_100_u:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_30_por_100_u:
  # u del producto del 30 por 100: 100,00 × 30 % = 30,00 exactos.
  definition result.optical_aid_expenses equals $100.00
  assertion result.optical_aid_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_30_por_100_u_mas_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_30_por_100_u_mas_0_01:
  # u + 0,01 del producto del 30 por 100: 100,03 × 30 % = 30,009 → 30,01.
  definition result.optical_aid_expenses equals $100.03
  assertion result.optical_aid_deduction = $30.01
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_Tope_100_u_menos_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_Tope_100_u_menos_0_01:
  # u - 0,01 del tope: 333,30 × 30 % = 99,99, un céntimo por debajo de los 100 euros del precepto.
  definition result.optical_aid_expenses equals $333.30
  assertion result.optical_aid_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_Tope_100_u:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_Tope_100_u:
  # u del tope: el importe de gasto que da los 100,00 euros exactos no existe en céntimos —100 ÷ 0,30
  # es 333,3333…—, así que el punto se prueba en el espacio de la salida: 333,33 × 30 % = 99,999, que
  # compuesto es 100,00, justo el límite.
  definition result.optical_aid_expenses equals $333.33
  assertion result.optical_aid_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_Tope_100_u_mas_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_Tope_100_u_mas_0_01:
  # u + 0,01 del tope: 333,37 × 30 % = 100,011, que compuesto es $100.01 antes del tope; el máximo de
  # 100 euros del art. 1.Veintiuno lo recorta a 100,00.
  definition result.optical_aid_expenses equals $333.37
  assertion result.optical_aid_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_Tope_100_Cuanto_Mas_Gasto:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_Tope_100_Cuanto_Mas_Gasto:
  # El tope es un límite absoluto por declaración: 1.000,00 × 30 % son 300,00 y la deducción sigue
  # siendo 100,00.
  definition result.optical_aid_expenses equals $1,000.00
  assertion result.optical_aid_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_Gasto_Cero:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_Gasto_Cero:
  # Clase `$0`: sin cantidades satisfechas no hay deducción.
  definition result.optical_aid_expenses equals $0.00
  assertion result.optical_aid_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_Gasto_Un_Centimo:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_Gasto_Un_Centimo:
  # Clase `$0`: 30 % × 0,01 = 0,003, que redondeado es 0,00.
  definition result.optical_aid_expenses equals $0.01
  assertion result.optical_aid_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Cristales_Gasto_Negativo:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_W2MU16_Coder_Cristales_Gasto_Negativo:
  # Clase `negative_money`: una cantidad satisfecha negativa no puede restar de la cuota, así que la
  # salida se acota en $0 (ADR 003 §4.1).
  definition result.optical_aid_expenses equals -$50.00
  assertion result.optical_aid_deduction = $0.00
```

## 8. Art. 1.Veintitrés — el límite de 300 euros

```catala
#[test]
declaration scope Test_W2MU16_Coder_Raras_Limite_300_u_menos_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_W2MU16_Coder_Raras_Limite_300_u_menos_0_01:
  # u - 0,01 del límite: 299,99 euros satisfechos, por debajo de los 300 del art. 1.Veintitrés, se
  # deducen íntegros porque el precepto no fija porcentaje.
  definition result.rare_disease_expenses equals $299.99
  assertion result.rare_disease_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Raras_Limite_300_u:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_W2MU16_Coder_Raras_Limite_300_u:
  # u del límite: 300,00 euros exactos, que es el máximo que admite el precepto.
  definition result.rare_disease_expenses equals $300.00
  assertion result.rare_disease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Raras_Limite_300_u_mas_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_W2MU16_Coder_Raras_Limite_300_u_mas_0_01:
  # u + 0,01 del límite: 300,01 euros satisfechos se recortan a 300,00.
  definition result.rare_disease_expenses equals $300.01
  assertion result.rare_disease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Raras_Limite_300_Cuanto_Mas_Gasto:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_W2MU16_Coder_Raras_Limite_300_Cuanto_Mas_Gasto:
  # El límite es absoluto por declaración: con 1.000,00 euros satisfechos la deducción sigue siendo
  # 300,00.
  definition result.rare_disease_expenses equals $1,000.00
  assertion result.rare_disease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Raras_Gasto_Cero:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_W2MU16_Coder_Raras_Gasto_Cero:
  # Clase `$0`: sin cantidades satisfechas no hay deducción.
  definition result.rare_disease_expenses equals $0.00
  assertion result.rare_disease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Raras_Gasto_Un_Centimo:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_W2MU16_Coder_Raras_Gasto_Un_Centimo:
  # Clase `$0`: al aplicarse el 100 por 100 de las cantidades, un céntimo satisfecho se deduce entero.
  definition result.rare_disease_expenses equals $0.01
  assertion result.rare_disease_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2MU16_Coder_Raras_Gasto_Negativo:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_W2MU16_Coder_Raras_Gasto_Negativo:
  # Clase `negative_money`: una cantidad satisfecha negativa no puede restar de la cuota, así que la
  # salida se acota en $0 (ADR 003 §4.1).
  definition result.rare_disease_expenses equals -$50.00
  assertion result.rare_disease_deduction = $0.00
```
