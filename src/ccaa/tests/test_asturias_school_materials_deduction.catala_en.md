> Using Asturias_school_materials_deduction
> Using Fiscal_types

# Tests (Coder) — W2-AS-11 Deducción por libros de texto y material escolar (Asturias, art. 14 ter)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$26,000.00` | art. 14 ter.2, límite de base imponible en tributación individual | `$25,999.99`, `$26,000.00`, `$26,000.01` |
| `$37,000.00` | art. 14 ter.2, límite de base imponible en tributación conjunta | `$36,999.99`, `$37,000.00`, `$37,000.01` |
| `$6,500.00` | art. 14 ter.1.b), tramo 1 individual, «Hasta 6 500,00 euros» | `$6,499.99`, `$6,500.00`, `$6,500.01` |
| `$10,000.00` | art. 14 ter.1.b), tramo 2 individual, «Entre 6 500,01 y 10 000,00» | `$9,999.99`, `$10,000.00`, `$10,000.01` |
| `$12,000.00` | art. 14 ter.1.a), tramo 1 conjunta, «Hasta 12 000,00 euros» | `$11,999.99`, `$12,000.00`, `$12,000.01` |
| `$20,000.00` | art. 14 ter.1.a), tramo 2 conjunta, «Entre 12 000,01 y 20 000,00 euros» | `$19,999.99`, `$20,000.00`, `$20,000.01` |
| `$50.00` | art. 14 ter.1.a), tramo 3 conjunta y 1.b), tramo 1 individual | `$49.99`, `$50.00`, `$50.01` |
| `$37.50` | art. 14 ter.1.b), tramo 2 individual | `$37.49`, `$37.50`, `$37.51` |
| `$25.00` | art. 14 ter.1.b), tramo 3 individual | `$24.99`, `$25.00`, `$25.01` |
| `$100.00` | art. 14 ter.1.a), tramo 1 conjunta | `$99.99`, `$100.00`, `$100.01` |
| `$75.00` | art. 14 ter.1.a), tramo 2 conjunta, y 1.c) en individual | `$74.99`, `$75.00`, `$75.01` |
| `$150.00` | art. 14 ter.1.c), «150 euros en el supuesto de declaración conjunta» | `$149.99`, `$150.00`, `$150.01` |

En los seis umbrales de importe el caso de `u - 0,01` es un gasto que no alcanza el límite y se
deduce entero, el de `u` un gasto que coincide con él y el de `u + 0,01` un gasto por encima, que la
deducción acota en el límite: así se prueba a la vez la frontera del gasto y la del tope. El importe
`$0` se prueba en `$0` (beca que agota la deducción, gasto nulo, salida sin derecho) y en `$0.01`
(beca de 99,99 euros y gasto de un céntimo).

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista vacía
(`$0.00` de deducción) y con las listas de un solo descendiente, que son la mayoría de los casos;
`negative_money` con un gasto negativo, que el suelo en `$0` deja en 0,00 sin restar de los demás
descendientes, y con una base imponible general negativa, que se conserva con su signo (arts. 48.a y
50.3 LIRPF, ADR 003 §4.1); `zero_divisor` con `taxpayers_sharing_deduction = 0`, que el módulo acota
en 1 antes de dividir (`Integer.max of (n, 1)`), y con las dos bases a `$0.00`.

Los importes esperados están calculados a mano desde el art. 14 ter, sin ejecutar el módulo. La
cadena de cada descendiente es `min(gasto; límite) − beca`, con suelo en 0 y sin productos ni
divisiones intermedias; la suma se hace en `decimal`, se multiplica por la fracción del prorrateo y
se convierte a `money` una sola vez, de modo que el único redondeo es el del cierre (ADR 003 §3.d.1).
Los casos `Prorrateo_Un_Solo_Redondeo` (200,00 / 3 = 66,67 y no 66,66) y `Beca_Por_Descendiente`
(100,00 y no 50,00) discriminan las dos lecturas alternativas.

## Art. 14 ter.2 — límites de base imponible del acceso a la deducción

```catala
#[test]
declaration scope Test_W2AS11_Ind_26_000_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_26_000_Menos:
  # Frontera inferior del límite de acceso individual (art. 14 ter.2): la suma de las bases es
  # 20.000,00 + 5.999,99 = 25.999,99, dentro del último tramo individual, cuyo límite por
  # descendiente es de 25 euros.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,999.99
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_26_000:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_26_000:
  # El límite exacto de 26.000,00 euros conserva el derecho: «no resulte superior a 26 000 euros»
  # es `<=` (ADR 003 §1.1).
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_26_000_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_26_000_Mas:
  # El céntimo siguiente retira la deducción por completo (art. 14 ter.2): no queda el tramo
  # inferior de la tabla, sino cero.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_37_000_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_37_000_Menos:
  # Frontera inferior del límite de acceso conjunto (art. 14 ter.2): 30.000,00 + 6.999,99 =
  # 36.999,99, en el tramo de 50 euros por descendiente.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_37_000:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_37_000:
  # El límite exacto de 37.000,00 euros conserva el derecho en la declaración conjunta.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_37_000_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_37_000_Mas:
  # Un céntimo por encima de 37.000,00 en conjunta no da derecho a nada (art. 14 ter.2).
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

## Art. 14 ter.1.a) y b) — la tabla de tramos por modalidad

```catala
#[test]
declaration scope Test_W2AS11_Conj_12_000_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_12_000_Menos:
  # Tramo primero de la letra a) por abajo: con 11.999,99 euros de suma de bases el límite es el
  # de «Hasta 12 000,00 euros», 100 euros por descendiente.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_12_000:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_12_000:
  # El límite exacto de 12.000,00 euros pertenece al primer tramo —el texto lo publica como su
  # cota superior «Hasta 12 000,00 euros»—, así que sigue dando 100 euros.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_12_000_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_12_000_Mas:
  # El céntimo siguiente entra en el segundo tramo de la letra a) y el límite baja a 75 euros.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_20_000_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_20_000_Menos:
  # Frontera inferior del segundo tramo de la letra a): 19.999,99 euros dan 75 euros.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_20_000:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_20_000:
  # El límite exacto de 20.000,00 euros cierra el segundo tramo de la letra a) y sigue dando 75
  # euros; el céntimo siguiente ya vale 50.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_20_000_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_20_000_Mas:
  # Un céntimo por encima de 20.000,00 en conjunta entra en el tercer tramo: 50 euros por
  # descendiente.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_6_500_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_6_500_Menos:
  # Frontera inferior del primer tramo de la letra b): con 6.499,99 euros de suma de bases el
  # límite individual es de 50 euros por descendiente.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $1,499.99
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_6_500:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_6_500:
  # El límite exacto de 6.500,00 euros cierra el primer tramo individual («Hasta 6 500,00
  # euros»): el importe del límite pertenece al tramo que lo nombra.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $1,500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_6_500_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_6_500_Mas:
  # El céntimo siguiente entra en el segundo tramo de la letra b) y el límite baja a 37,50 euros.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $1,500.01
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_10_000_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_10_000_Menos:
  # Frontera inferior del segundo tramo individual: 9.999,99 euros dan 37,50 euros.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $9,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_10_000:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_10_000:
  # El límite exacto de 10.000,00 euros cierra el segundo tramo individual y sigue dando 37,50
  # euros.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_10_000_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_10_000_Mas:
  # Un céntimo por encima de 10.000,00 en individual entra en el tercer tramo: 25 euros por
  # descendiente.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

## Art. 14 ter.1 — los topes por descendiente de cada tramo

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_100_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_100_Menos:
  # Tope de 100 euros del primer tramo conjunto por abajo: un gasto de 99,99 euros no lo alcanza
  # y se deduce entero.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $99.99
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_100:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_100:
  # Tope de 100 euros exacto: el gasto coincide con el límite y la deducción es el límite.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $100.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_100_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_100_Mas:
  # Un céntimo por encima del tope de 100 euros: la deducción se queda en el límite y no en el
  # gasto.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $100.01
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_75_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_75_Menos:
  # Tope de 75 euros del segundo tramo conjunto por abajo: un gasto de 74,99 euros se deduce
  # entero.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $74.99
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $74.99
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_75:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_75:
  # Tope de 75 euros exacto en la tabla conjunta.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $75.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_75_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_75_Mas:
  # Un céntimo por encima del tope de 75 euros: la deducción se queda en 75,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $75.01
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_Familia_Numerosa_75:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_Familia_Numerosa_75:
  # Art. 14 ter.1.c) en tributación individual: con el título de familia numerosa el importe
  # máximo es de 75 euros por descendiente, y no el tramo de 50 de la letra b).
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_50_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_50_Menos:
  # Tope de 50 euros del tercer tramo conjunto por abajo: un gasto de 49,99 euros se deduce
  # entero.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $49.99
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $49.99
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_50:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_50:
  # Tope de 50 euros exacto en la tabla conjunta.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $50.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_Tope_50_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_Tope_50_Mas:
  # Un céntimo por encima del tope de 50 euros: la deducción se queda en 50,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $50.01
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_Tope_50:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_Tope_50:
  # Los 50 euros del primer tramo individual (letra b) con 5.000,00 euros de base: el gasto es
  # superior al límite y la deducción es el límite.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_Tope_37_50_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_Tope_37_50_Menos:
  # Tope de 37,50 euros del segundo tramo individual por abajo: un gasto de 37,49 euros se
  # deduce entero.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $37.49
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.49
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_Tope_37_50:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_Tope_37_50:
  # Tope de 37,50 euros exacto en la tabla individual.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $37.50
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_Tope_37_50_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_Tope_37_50_Mas:
  # Un céntimo por encima del tope de 37,50 euros: la deducción se queda en 37,50.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $37.51
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_Tope_25_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_Tope_25_Menos:
  # Tope de 25 euros del tercer tramo individual por abajo: un gasto de 24,99 euros se deduce
  # entero.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $24.99
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $24.99
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_Tope_25:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_Tope_25:
  # Tope de 25 euros exacto en la tabla individual.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $25.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AS11_Ind_Tope_25_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_Tope_25_Mas:
  # Un céntimo por encima del tope de 25 euros: la deducción se queda en 25,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $25.01
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_FN_150_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_FN_150_Menos:
  # Tope de 150 euros de la letra c) en conjunta por abajo: un gasto de 149,99 euros se deduce
  # entero.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $149.99
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_FN_150:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_FN_150:
  # Tope de 150 euros exacto de la letra c) en declaración conjunta.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $150.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_FN_150_Mas:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_FN_150_Mas:
  # Un céntimo por encima del tope de 150 euros: la deducción se queda en 150,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $150.01
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS11_Conj_FN_No_Recorre_La_Tabla:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Conj_FN_No_Recorre_La_Tabla:
  # La familia numerosa no recorre la tabla: con 30.000,00 euros de base en conjunta —tramo de 50
  # euros de la letra a)— el título eleva el tope a 150,00. Sin título la misma base daría 50,00
  # (ver `Conj_37_000_Menos`).
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

## Art. 14 ter.3 — el prorrateo del importe entre los contribuyentes con derecho

```catala
#[test]
declaration scope Test_W2AS11_Ind_FN_Fuera_De_Base:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Ind_FN_Fuera_De_Base:
  # El límite de base del apartado 2 alcanza también a la familia numerosa: con 26.000,01 euros en
  # individual el título no salva la deducción.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $26,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS11_Prorrateo_Dos_Contribuyentes:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Prorrateo_Dos_Contribuyentes:
  # Art. 14 ter.3: el importe de la deducción se prorratea por partes iguales entre los
  # contribuyentes con derecho. 100,00 / 2 = 50,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Prorrateo_Tres_Contribuyentes:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Prorrateo_Tres_Contribuyentes:
  # 100,00 / 3 = 33,3333… y la conversión a `money` lo redondea una sola vez a 33,33.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2AS11_Prorrateo_Cuatro_Contribuyentes:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Prorrateo_Cuatro_Contribuyentes:
  # 100,00 / 4 = 25,00 exactos: el reparto no altera la suma de las partes.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AS11_Prorrateo_Cero_Contribuyentes:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Prorrateo_Cero_Contribuyentes:
  # Clase `zero_divisor`: el número de contribuyentes que comparten la deducción es una
  # precondición del llamador y el divisor se acota en 1 (`Integer.max of (n, 1)`, ADR 003 §4.4),
  # de modo que un cero no llega nunca al denominador y la deducción no se pierde: 100,00 / 1.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS11_Prorrateo_Un_Solo_Redondeo:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Prorrateo_Un_Solo_Redondeo:
  # Dos descendientes con 500,00 euros de gasto cada uno y tres contribuyentes: la suma se hace
  # en `decimal` (100,00 + 100,00 = 200,00) y se reparte antes de convertir, 200,00 / 3 =
  # 66,6667… → 66,67. Redondear cada parte por separado daría 33,33 + 33,33 = 66,66 (ADR 003
  # §3.d.1).
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     };
     Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $66.67
```

```catala
#[test]
declaration scope Test_W2AS11_Prorrateo_Dos_Descendientes_Dos_Contribuyentes:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Prorrateo_Dos_Descendientes_Dos_Contribuyentes:
  # El reparto opera sobre el importe total y no sobre el límite: 100,00 + 100,00 = 200,00 entre
  # dos contribuyentes son 100,00, mientras que dividir el límite antes de aplicarlo daría 50,00
  # por descendiente y 100,00 sólo por casualidad.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     };
     Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $100.00
```

## Art. 14 ter.4 — la minoración por becas y ayudas

```catala
#[test]
declaration scope Test_W2AS11_Beca_Minora_La_Deduccion:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Beca_Minora_La_Deduccion:
  # Art. 14 ter.4: la beca minora la deducción ya limitada, no el gasto. 100,00 − 40,00 = 60,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $40.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AS11_Beca_Por_Descendiente:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Beca_Por_Descendiente:
  # La minoración es «por cada descendiente» y cada uno se acota en cero por separado: el primero
  # aporta 0,00 (100,00 − 150,00) y el segundo 100,00, total 100,00. Minorar sobre el total daría
  # 200,00 − 150,00 = 50,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $150.00
     };
     Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS11_Beca_Agota_La_Deduccion:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Beca_Agota_La_Deduccion:
  # Una beca igual al límite deja el sumando en 0,00: es el cero del recorrido del importe.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $100.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS11_Beca_Un_Centimo_Menos:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Beca_Un_Centimo_Menos:
  # Una beca de 99,99 euros deja 0,01 euros de deducción: la frontera inferior del importe, probada
  # en `$0.01`.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $99.99
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AS11_Beca_Supera_La_Deduccion:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Beca_Supera_La_Deduccion:
  # Una beca de 100,01 euros —un céntimo por encima del límite— no deja un sumando negativo: el
  # suelo en 0,00 lo impide (ADR 003 §4.1).
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $100.01
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS11_Beca_Tambien_Se_Prorratea:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Beca_Tambien_Se_Prorratea:
  # La cadena del apartado 4 se cierra antes del reparto del apartado 3: (100,00 − 40,00) / 2 =
  # 30,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $40.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2AS11_Lista_Vacia:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes no hay gasto que deducir y `Decimal.sum`
  # de la lista vacía es cero, así que la salida es 0,00.
  definition result.school_expenses equals []
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS11_Gasto_Negativo:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Gasto_Negativo:
  # Clase `negative_money`: un gasto negativo —entrada fuera de dominio— aporta 0,00 en lugar de
  # restar de los demás descendientes: 0,00 + 30,00 = 30,00 (ADR 003 §4.1).
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: -$50.00
       -- scholarships_for_same_expense: $0.00
     };
     Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $30.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $30.00
```

## Clases de entrada — lista vacía, importes negativos, divisor cero y el cero del importe

```catala
#[test]
declaration scope Test_W2AS11_Base_Negativa_Individual:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Base_Negativa_Individual:
  # Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003
  # §4.1): −1.000,00 + 0,00 no supera ningún umbral y el tramo es el primero, 50,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Base_Cero:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Base_Cero:
  # Las dos bases a cero son el extremo inferior de la tabla: 0,00 cae en el primer tramo
  # individual y da 50,00.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $500.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS11_Gasto_Cero:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Gasto_Cero:
  # Importe `$0` del recorrido: un gasto de 0,00 euros no genera deducción.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $0.00
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS11_Gasto_Un_Centimo:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction
scope Test_W2AS11_Gasto_Un_Centimo:
  # El céntimo siguiente al cero: con el límite muy por encima, la deducción es el gasto entero,
  # 0,01.
  definition result.school_expenses equals
    [Asturias_school_materials_deduction.AsturiasSchoolExpense {
       -- deductible_expense: $0.01
       -- scholarships_for_same_expense: $0.00
     }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.01
```
