> Using Aragon_school_materials_deduction
> Using Fiscal_types

# Tests (Coder) — W2-AR-08 Deducción por libros de texto y material escolar (art. 110-11)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$12,000.00` | art. 110-11.2.1.a), «Hasta 12.000 euros: 100 euros por descendiente» | `$11,999.99`, `$12,000.00`, `$12,000.01` |
| `$20,000.00` | art. 110-11.2.1.a), «Entre 12.000,01 y 20.000,00 euros: 50 euros por descendiente» | `$19,999.99`, `$20,000.00`, `$20,000.01` |
| `$25,000.00` | art. 110-11.2.1.a) y 110-11.5.a), último tramo y límite de acceso en tributación conjunta | `$24,999.99`, `$25,000.00`, `$25,000.01` |
| `$6,500.00` | art. 110-11.2.2.a), «Hasta 6.500 euros: 50 euros por descendiente» | `$6,499.99`, `$6,500.00`, `$6,500.01` |
| `$10,000.00` | art. 110-11.2.2.a), «Entre 6.500,01 y 10.000,00 euros: 37,50 euros por descendiente» | `$9,999.99`, `$10,000.00`, `$10,000.01` |
| `$12,500.00` | art. 110-11.2.2.a) y 110-11.5.a), último tramo y límite de acceso en tributación individual | `$12,499.99`, `$12,500.00`, `$12,500.01` |
| `$30,000.00` | art. 110-11.5.b), límite de acceso individual de la familia numerosa | `$29,999.99`, `$30,000.00`, `$30,000.01` |
| `$40,000.00` | art. 110-11.5.b), límite de acceso conjunta de la familia numerosa | `$39,999.99`, `$40,000.00`, `$40,000.01` |

Los ocho importes fijos del art. 110-11.2 (100, 50, 37,50, 150, 50, 37,50, 25 y 75 euros) y sus
importes incrementados en un 20 por 100 por el art. 160-2.6 (120, 60, 45, 180, 60, 45, 30 y 90) se
prueban cada uno en su tramo, con un gasto por descendiente superior al propio límite para que sea el
límite —y no el gasto— el que fije el resultado. El importe `$0` se prueba en `$0` y en `$0.01`.

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista vacía
(`$0.00` de deducción) y con todas las listas de un solo descendiente; `negative_money` con un gasto
negativo, que el `Money.max` deja en `$0` sin restar de los demás descendientes, y con una base
imponible general negativa, que se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1);
`zero_divisor` con las dos bases y el gasto a `$0.00` (el módulo no divide, pero la frontera de una
base nula se prueba igual).

Los importes esperados están calculados a mano desde el art. 110-11 y el art. 160-2.6, sin ejecutar
el módulo. No hay producto ni división encadenados sobre `money`: los límites del apartado 2 y sus
incrementos del 20 por 100 son céntimos exactos, y la única resta —la beca del apartado 3— se hace
sobre la deducción ya acotada (ADR 003 §3.d.1).

## Art. 110-11.2.1.a) — la tabla de las declaraciones conjuntas

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_11_999_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_11_999_99:
  # Frontera inferior del primer tramo conjunto: con 11.999,99 euros de suma de bases el límite por
  # descendiente es el de «Hasta 12.000 euros», 100,00, y el gasto de 500,00 no lo alcanza.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $11,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_12_000_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_12_000_00:
  # El límite exacto del primer tramo sigue dentro de «Hasta 12.000 euros»: 100,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_12_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_12_000_01:
  # Un céntimo más entra en «Entre 12.000,01 y 20.000,00 euros»: el techo por descendiente baja de
  # 100,00 a 50,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_19_999_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_19_999_99:
  # Frontera inferior del segundo tramo conjunto: 50,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_20_000_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_20_000_00:
  # El límite exacto del segundo tramo: 20.000,00 euros siguen en «Entre 12.000,01 y 20.000,00
  # euros», 50,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_20_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_20_000_01:
  # Un céntimo más entra en «Entre 20.000,01 y 25.000,00 euros»: el techo baja a 37,50.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_24_999_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_24_999_99:
  # Frontera inferior del último tramo conjunto: 37,50 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_25_000_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_25_000_00:
  # El umbral de 25.000,00 euros es a la vez el techo del último tramo del art. 110-11.2.1.a) y el
  # límite de acceso del art. 110-11.5.a): «no supere» es `<=` (ADR 003 §1.1), así que el importe
  # exacto conserva el derecho con 37,50 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AR08_Conjunta_25_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Conjunta_25_000_01:
  # Un céntimo por encima de 25.000,00 euros retira el derecho en tributación conjunta sin familia
  # numerosa (art. 110-11.5.a): la deducción es 0,00 aunque el descendiente tenga 500,00 de gasto.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

## Art. 110-11.2.2.a) — la tabla de las declaraciones individuales

```catala
#[test]
declaration scope Test_W2AR08_Individual_6_499_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_6_499_99:
  # Frontera inferior del primer tramo individual: 50,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $6,499.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR08_Individual_6_500_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_6_500_00:
  # El límite exacto de «Hasta 6.500 euros» sigue en el primer tramo: 50,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR08_Individual_6_500_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_6_500_01:
  # Un céntimo más entra en «Entre 6.500,01 y 10.000,00 euros»: 37,50 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AR08_Individual_9_999_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_9_999_99:
  # Frontera inferior del segundo tramo individual: 37,50 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $9,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AR08_Individual_10_000_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_10_000_00:
  # El límite exacto de «hasta 10.000,00 euros» sigue en el segundo tramo: 37,50.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AR08_Individual_10_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_10_000_01:
  # Un céntimo más entra en «Entre 10.000,01 y 12.500,00 euros»: 25,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AR08_Individual_12_499_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_12_499_99:
  # Frontera inferior del último tramo individual: 25,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AR08_Individual_12_500_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_12_500_00:
  # 12.500,00 euros es el techo del último tramo individual y el límite de acceso del art.
  # 110-11.5.a): el importe exacto conserva el derecho con 25,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AR08_Individual_12_500_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Individual_12_500_01:
  # Un céntimo por encima de 12.500,00 euros retira el derecho en tributación individual sin familia
  # numerosa: 0,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

## Art. 110-11.2.1.b) y 2.2.b) — la cuantía fija de la familia numerosa

```catala
#[test]
declaration scope Test_W2AR08_Numerosa_Individual_29_999_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Numerosa_Individual_29_999_99:
  # Con familia numerosa la cuantía individual no depende del importe de las bases: 75,00 fijos por
  # descendiente (art. 110-11.2.2.b)).
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR08_Numerosa_Individual_30_000_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Numerosa_Individual_30_000_00:
  # El límite de acceso individual de la familia numerosa (art. 110-11.5.b) admite el importe
  # exacto de 30.000,00 euros: 75,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR08_Numerosa_Individual_30_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Numerosa_Individual_30_000_01:
  # Un céntimo más agota el límite propio de la familia numerosa en individual: 0,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR08_Numerosa_Individual_12_500_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Numerosa_Individual_12_500_01:
  # La familia numerosa no se mide con el límite general del art. 110-11.5.a): con 12.500,01 euros,
  # que retiran la deducción a quien no tiene el título, sigue dando 75,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR08_Numerosa_Conjunta_39_999_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Numerosa_Conjunta_39_999_99:
  # Cuantía fija conjunta de la familia numerosa: 150,00 por descendiente (art. 110-11.2.1.b)).
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR08_Numerosa_Conjunta_40_000_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Numerosa_Conjunta_40_000_00:
  # El límite de acceso conjunto de la familia numerosa admite el importe exacto de 40.000,00
  # euros: 150,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR08_Numerosa_Conjunta_40_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Numerosa_Conjunta_40_000_01:
  # Un céntimo más agota el límite propio de la familia numerosa en conjunta: 0,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR08_Numerosa_Conjunta_25_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Numerosa_Conjunta_25_000_01:
  # La cuantía fija de la familia numerosa no recorre la tabla del art. 110-11.2.1.a): con 25.000,01
  # euros —fuera del límite general— sigue dando 150,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

## Art. 160-2.6 — el incremento del 20 por 100 con fiscalidad diferenciada

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Conjunta_12_000_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Conjunta_12_000_00:
  # Art. 160-2.6.1 sobre el primer tramo conjunto: 100,00 incrementados un 20 por 100 son 120,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Conjunta_12_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Conjunta_12_000_01:
  # El incremento sigue al tramo: 50,00 × 1,20 = 60,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Conjunta_20_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Conjunta_20_000_01:
  # Último tramo conjunto: 37,50 × 1,20 = 45,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $45.00
```

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Individual_6_500_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Individual_6_500_00:
  # Art. 160-2.6.2 sobre el primer tramo individual: 50,00 × 1,20 = 60,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Individual_6_500_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Individual_6_500_01:
  # Segundo tramo individual: 37,50 × 1,20 = 45,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $45.00
```

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Individual_10_000_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Individual_10_000_01:
  # Último tramo individual: 25,00 × 1,20 = 30,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Numerosa_Individual:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Numerosa_Individual:
  # La remisión del art. 160-2.6.2 es al punto 2.2 entero, letra b) incluida: la cuantía fija
  # individual de la familia numerosa 75,00 × 1,20 son 90,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $90.00
```

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Numerosa_Conjunta:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Numerosa_Conjunta:
  # Misma remisión para el punto 2.1: 150,00 × 1,20 = 180,00 por descendiente.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $180.00
```

```catala
#[test]
declaration scope Test_W2AR08_Diferenciada_Individual_12_500_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Diferenciada_Individual_12_500_01:
  # El régimen de fiscalidad diferenciada incrementa la cuantía, no el límite de acceso del art.
  # 110-11.5.a): con 12.500,01 euros en individual la deducción sigue siendo 0,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $0.00
```

## Art. 110-11.2 — la base del tramo es la suma de las dos bases imponibles

```catala
#[test]
declaration scope Test_W2AR08_Suma_De_Bases:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Suma_De_Bases:
  # El tramo se mide sobre la suma: 15.000,00 generales más 10.000,00 del ahorro son 25.000,00, el
  # último tramo conjunto (37,50) y no el primero que daría la base general sola (100,00).
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2AR08_Base_General_Negativa:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Base_General_Negativa:
  # Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003
  # §4.1): −5.000,00 + 16.000,00 = 11.000,00 y el tramo es el primero (100,00), no el de la base del
  # ahorro sola (16.000,00 daría 50,00).
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $16,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR08_Bases_Y_Gasto_Cero:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Bases_Y_Gasto_Cero:
  # Las dos bases a 0,00 y un gasto de 0,00: el requisito de acceso se cumple (0,00 no supera
  # ningún umbral), el gasto es la frontera inferior de la deducción y el resultado es 0,00. Es el
  # caso de base nula de la clase `zero_divisor` del ticket.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $0.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR08_Gasto_De_Un_Centimo:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Gasto_De_Un_Centimo:
  # Con bases a 0,00 el tramo es el primero y el gasto no llega al límite: la deducción es el gasto,
  # 0,01 (el importe `$0` se prueba en `$0` y en `$0.01`).
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $0.01
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.01
```

## Art. 110-11.1 — la deducción es el 100 % del gasto, acotado por el límite

```catala
#[test]
declaration scope Test_W2AR08_Gasto_Menor_Que_El_Limite:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Gasto_Menor_Que_El_Limite:
  # Sin porcentaje corrector: con un gasto de 80,00 por debajo del límite de 100,00 la deducción es
  # el gasto entero, no una fracción suya.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $80.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $80.00
```

```catala
#[test]
declaration scope Test_W2AR08_Gasto_En_El_Limite:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Gasto_En_El_Limite:
  # Gasto igual al límite del primer tramo conjunto: 100,00, sin recorte.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $100.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR08_Gasto_Un_Centimo_Mas:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Gasto_Un_Centimo_Mas:
  # Un céntimo de gasto por encima del límite ya no cambia la deducción: el techo es 100,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $100.01
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR08_Gasto_Un_Centimo_Menos:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Gasto_Un_Centimo_Menos:
  # Un céntimo por debajo del límite: la deducción recoge el gasto exacto, 99,99.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $99.99
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $99.99
```

## Art. 110-11.3 — la minoración por becas y ayudas

```catala
#[test]
declaration scope Test_W2AR08_Beca_Minora_Tras_El_Limite:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Beca_Minora_Tras_El_Limite:
  # La beca minora «la deducción resultante de la aplicación de los apartados anteriores», es decir
  # la deducción ya acotada: 500,00 de gasto se acotan en 100,00 y la beca de 40,00 deja 60,00. Si
  # la minoración se hiciera sobre el gasto, el resultado sería 100,00 (460,00 acotados).
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $40.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AR08_Beca_Agota_La_Deduccion:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Beca_Agota_La_Deduccion:
  # Una beca igual al límite deja la deducción en 0,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $100.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR08_Beca_Mayor_Suelo_Cero:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Beca_Mayor_Suelo_Cero:
  # Una beca de 150,00 sobre una deducción de 100,00 no deja un sumando negativo: el suelo en `$0`
  # del art. 110-11.3 y ADR 003 §4.1 lo deja en 0,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $150.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR08_Beca_Sobre_Gasto_Menor:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Beca_Sobre_Gasto_Menor:
  # Gasto por debajo del límite (80,00) y beca de 30,00: 80,00 − 30,00 = 50,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $80.00
       -- public_scholarship_for_same_expenses: $30.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR08_Beca_En_Tramo_Bajo:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Beca_En_Tramo_Bajo:
  # Último tramo individual (25,00) con beca de 10,00: 25,00 − 10,00 = 15,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $10.00
     }]
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $15.00
```

## Art. 110-11.2 — el límite y la beca son por descendiente, no por declaración

```catala
#[test]
declaration scope Test_W2AR08_Dos_Descendientes_Agotan_Su_Limite:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Dos_Descendientes_Agotan_Su_Limite:
  # Cada descendiente agota su propio límite de 100,00: 100,00 + 100,00 = 200,00 y no 100,00. Si el
  # límite fuera de la deducción entera, el segundo descendiente no deduciría nada.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $1,000.00
       -- public_scholarship_for_same_expenses: $0.00
     };
     Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $1,000.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR08_Dos_Descendientes_Uno_Agota:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Dos_Descendientes_Uno_Agota:
  # Un descendiente con 1.000,00 de gasto agota su límite (100,00) y el otro aporta 20,00 sin
  # llegar al suyo: 120,00. La lectura con un importe agregado daría 100,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $1,000.00
       -- public_scholarship_for_same_expenses: $0.00
     };
     Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $20.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2AR08_Dos_Descendientes_Numerosa:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Dos_Descendientes_Numerosa:
  # La cuantía fija conjunta de la familia numerosa también es por descendiente: 150,00 + 30,00 =
  # 180,00, con el segundo aportando su gasto por debajo del límite.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     };
     Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $30.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $180.00
```

```catala
#[test]
declaration scope Test_W2AR08_Dos_Descendientes_Becas_Distintas:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Dos_Descendientes_Becas_Distintas:
  # La beca del art. 110-11.3 se resta por descendiente: 100,00 − 0,00 y 50,00 − 50,00 = 100,00. Si
  # la minoración fuera sobre el total, el resultado sería 100,00 − 50,00 = 50,00.
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     };
     Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $50.00
       -- public_scholarship_for_same_expenses: $50.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

## Clases de entrada — lista vacía y gasto negativo

```catala
#[test]
declaration scope Test_W2AR08_Lista_Vacia:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Lista_Vacia:
  # Lista vacía: sin descendientes con derecho al mínimo estatal (art. 110-11.4) no hay gasto que
  # deducir y la suma es 0,00. Extremo inferior del recorrido de la lista.
  definition result.descendants equals []
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR08_Gasto_Negativo:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Gasto_Negativo:
  # Un gasto negativo —entrada fuera de dominio, clase `negative_money` del ticket— aporta 0,00 en
  # lugar de restar de los demás descendientes: 0,00 + 30,00 = 30,00 (ADR 003 §4.1).
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: -$50.00
       -- public_scholarship_for_same_expenses: $0.00
     };
     Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $30.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2AR08_Base_Negativa_Individual:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction
scope Test_W2AR08_Base_Negativa_Individual:
  # Base general negativa en individual: −1.000,00 + 0,00 = −1.000,00 no supera ningún umbral y el
  # tramo es el primero (50,00). El signo se conserva y la deducción no se recorta (ADR 003 §4.1).
  definition result.descendants equals
    [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_expenses: $0.00
     }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```
