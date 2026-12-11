> Using CastileLaMancha_education_deductions
> Using Fiscal_types

# Tests de frontera — W2-CM-03. Deducciones por gastos educativos y por gastos de guardería (arts. 3 y 3 bis)

Los dos artículos tienen porcentajes (el 100 por 100 de los libros, el 15 por 100 de las actividades y
el 30 por 100 de la custodia), tres escalas de tramos de base y dos clases de tope (el límite por hijo
del art. 3.2 y los máximos de 500 y 250 euros del art. 3 bis). Cada umbral se prueba en los tres puntos
de `AGENTS.md` §3 —`u − 0.01`, `u` y `u + 0.01`— y `$0` en `$0` y `$0.01`:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$12,000.00` | art. 3.2.a).1.º, «Hasta 12.000,00 euros: 200 euros por hijo» | `$11,999.99`, `$12,000.00`, `$12,000.01` |
| `$20,000.00` | art. 3.2.a).1.º, «Entre 12.000,01 y 20.000,00 euros» | `$19,999.99`, `$20,000.00`, `$20,000.01` |
| `$25,000.00` | art. 3.2.a).1.º, «Entre 20.000,01 y 25.000,00 euros» | `$24,999.99`, `$25,000.00`, `$25,000.01` |
| `$40,000.00` | art. 3.2.a).2.º, «Hasta 40.000 euros: 300 euros por hijo» | `$39,999.99`, `$40,000.00`, `$40,000.01` |
| `$6,500.00` | art. 3.2.b).1.º, «Hasta 6.500 euros: 100 euros por hijo» | `$6,499.99`, `$6,500.00`, `$6,500.01` |
| `$10,000.00` | art. 3.2.b).1.º, «Entre 6.500,01 y 10.000,00 euros» | `$9,999.99`, `$10,000.00`, `$10,000.01` |
| `$12,500.00` | art. 3.2.b).1.º, «Entre 10.000,01 y 12.500,00 euros» | `$12,499.99`, `$12,500.00`, `$12,500.01` |
| `$30,000.00` | art. 3.2.b).2.º, «Hasta 30.000 euros: 150 euros por hijo» | `$29,999.99`, `$30,000.00`, `$30,000.01` |
| `$27,000.00` | art. 13.2, «no sea superior a 27.000 euros en tributación individual» | `$26,999.99`, `$27,000.00`, `$27,000.01` |
| `$36,000.00` | art. 13.2, «o a 36.000 euros en tributación conjunta» | `$35,999.99`, `$36,000.00`, `$36,000.01` |
| 100 % | art. 3.1.a), las cantidades satisfechas en libros de texto | `$0`, `$0.01`, `$100.00`, `$123.45` |
| 15 % | art. 3.1.b), las actividades de las letras 1.ª a 4.ª | `$0`, `$0.01`, `$0.09`, `$0.10`, `$0.11`, `$100.00` |
| 30 % | art. 3 bis.1, las cantidades satisfechas por custodia | `$0`, `$0.01`, `$0.02`, `$0.05`, `$1,000.00` |
| `$500.00` | art. 3 bis.1, «un máximo de 500 euros por cada hija o hijo inscrito» | `$1,666.60`, `$2,000.00`, `$3,000.00`, `$4,000.00` |
| `$250.00` | art. 3 bis.3, «será de 250 euros» | `$700.00`, `$1,000.00`, `$3,000.00` |

La base de comparación del art. 3.2 es «la suma de la base imponible general y de la base imponible del
ahorro menos el mínimo por descendientes», así que las fronteras de sus tramos se prueban dejando las
dos bases en `$0` y poniendo el umbral en la base general, más dos casos que componen la resta con las
tres casillas y otro con base general negativa, que el precepto no manda acotar (ADR 003 §4.1). El
límite del art. 13.2 se mide sobre la suma de las dos bases, sin mínimo por descendientes, y también
tiene un caso que compone la suma.

El 100 por 100 es el tipo unitario: el importe de los libros entra en la suma tal cual, sin producto, y
sus tres fronteras se miden sobre el importe para comprobar que la deducción es el gasto y no una
fracción de él. El 15 por 100 y el 30 por 100 se miden en el céntimo en que el producto cambia de valor
(`15 % × $0.09 = 0,0135`, `15 % × $0.10 = 0,015`, `15 % × $0.11 = 0,0165`; `30 % × $0.02 = 0,006`,
`30 % × $0.05 = 0,015`), que es donde el redondeo único de cada cadena decide.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con importes negativos en cada
sumando del art. 3.1 por separado, en los dos a la vez, en las becas del art. 3.3, en los gastos de
custodia y en las becas del art. 3 bis.1; y `zero_divisor`, con el contador de hijos con derecho en
`0`, el de hijos inscritos en guardería en `0`, el de hijos que cumplen 3 años en `0` —los tres
divisores declarados por el ticket— y el número de contribuyentes con derecho en `0`, que es el divisor
del prorrateo del art. 3 bis.2.

Los importes esperados están calculados a mano desde los arts. 3, 3 bis y 13.2, sin ejecutar el
módulo. La cadena del art. 3 es `min(tope por hijo × hijos; 100 % × libros + 15 % × actividades) −
becas`, con los dos sumandos y la minoración acotados en `$0`; la del art. 3 bis es `min(tope agregado;
30 % × (gastos − becas)) × 1 / contribuyentes`, con el tope aplicado antes del reparto y ambas cadenas
compuestas en `decimal` y convertidas a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1).

## Artículo 3 — deducción por gastos educativos

## Art. 3.2.a).1.º — declaraciones conjuntas sin familia numerosa

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_11999_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_11999_99:
  # Conjunta sin familia numerosa, base de comparación $11,999.99: la cuantía por hijo del tramo correspondiente del art. 3.2.a).1.º es $200.00 y, con 500,00 de libros, el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $11,999.99
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_12000_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_12000_00:
  # Conjunta sin familia numerosa, base de comparación $12,000.00: la cuantía por hijo del tramo correspondiente del art. 3.2.a).1.º es $200.00 y, con 500,00 de libros, el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_12000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_12000_01:
  # Conjunta sin familia numerosa, base de comparación $12,000.01: la cuantía por hijo del tramo correspondiente del art. 3.2.a).1.º es $100.00 y, con 500,00 de libros, el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_19999_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_19999_99:
  # Conjunta sin familia numerosa, base de comparación $19,999.99, u - 0.01 del techo del tramo: «Entre 12.000,01 y 20.000,00 euros» sigue dando 100,00 por hijo y el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_20000_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_20000_00:
  # Conjunta sin familia numerosa, base de comparación $20,000.00: la cuantía por hijo del tramo correspondiente del art. 3.2.a).1.º es $100.00 y, con 500,00 de libros, el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_20000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_20000_01:
  # Conjunta sin familia numerosa, base de comparación $20,000.01: la cuantía por hijo del tramo correspondiente del art. 3.2.a).1.º es $75.00 y, con 500,00 de libros, el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_24999_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_24999_99:
  # Conjunta sin familia numerosa, base de comparación $24,999.99, u - 0.01 del techo del tramo: «Entre 20.000,01 y 25.000,00 euros» da 75,00 por hijo y el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_25000_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_25000_00:
  # Conjunta sin familia numerosa, base de comparación $25,000.00: la cuantía por hijo del tramo correspondiente del art. 3.2.a).1.º es $75.00 y, con 500,00 de libros, el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_25000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_25000_01:
  # Conjunta sin familia numerosa, base de comparación $25,000.01: la cuantía por hijo del tramo correspondiente del art. 3.2.a).1.º es $0.00 y, con 500,00 de libros, el tope muerde en esa cuantía.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

## Art. 3.2.a).2.º — declaraciones conjuntas con familia numerosa

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_Numerosa_39999_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_Numerosa_39999_99:
  # Conjunta con familia numerosa justo por debajo de 40.000: cuantía de 300,00 por hijo.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_Numerosa_40000_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_Numerosa_40000_00:
  # El límite «hasta 40.000 euros» pertenece al tramo y da los 300,00 de la cuantía por hijo (ADR 003 §1.2).
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Conjunta_Numerosa_40000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Conjunta_Numerosa_40000_01:
  # Un céntimo por encima de 40.000: el art. 3.2 no fija cuantía más allá de su último tramo y la deducción es 0,00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

## Art. 3.2.b).1.º — declaraciones individuales sin familia numerosa

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_6499_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_6499_99:
  # Individual sin familia numerosa, base de comparación $6,499.99: la cuantía por hijo del tramo correspondiente del art. 3.2.b).1.º es $100.00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $6,499.99
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_6500_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_6500_00:
  # Individual sin familia numerosa, base de comparación $6,500.00: la cuantía por hijo del tramo correspondiente del art. 3.2.b).1.º es $100.00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_6500_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_6500_01:
  # Individual sin familia numerosa, base de comparación $6,500.01: la cuantía por hijo del tramo correspondiente del art. 3.2.b).1.º es $75.00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_9999_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_9999_99:
  # Individual sin familia numerosa, base de comparación $9,999.99, u - 0.01 del techo del tramo: «Entre 6.500,01 y 10.000,00 euros» da 75,00 por hijo.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $9,999.99
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_10000_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_10000_00:
  # Individual sin familia numerosa, base de comparación $10,000.00: la cuantía por hijo del tramo correspondiente del art. 3.2.b).1.º es $75.00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_10000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_10000_01:
  # Individual sin familia numerosa, base de comparación $10,000.01: la cuantía por hijo del tramo correspondiente del art. 3.2.b).1.º es $50.00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_12499_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_12499_99:
  # Individual sin familia numerosa, base de comparación $12,499.99, u - 0.01 del techo del último tramo: «Entre 10.000,01 y 12.500,00 euros» da 50,00 por hijo, todavía con derecho.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_12500_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_12500_00:
  # Individual sin familia numerosa, base de comparación $12,500.00: la cuantía por hijo del tramo correspondiente del art. 3.2.b).1.º es $50.00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_12500_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_12500_01:
  # Individual sin familia numerosa, base de comparación $12,500.01: la cuantía por hijo del tramo correspondiente del art. 3.2.b).1.º es $0.00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

## Art. 3.2.b).2.º — declaraciones individuales con familia numerosa

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_Numerosa_29999_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_Numerosa_29999_99:
  # Individual con familia numerosa, base de comparación $29,999.99, u - 0.01 del techo «Hasta 30.000 euros»: 150,00 por hijo.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_Numerosa_30000_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_Numerosa_30000_00:
  # Individual con familia numerosa en el límite «hasta 30.000 euros»: 150,00 por hijo.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Individual_Numerosa_30000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Individual_Numerosa_30000_01:
  # Un céntimo por encima de 30.000 en individual con familia numerosa: sin cuantía en el precepto, la deducción es 0,00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

## Art. 3.2 — composición de la base de comparación y sus fronteras en `$0`

```catala
#[test]
declaration scope Test_W2CM03_Edu_Base_Suma_Y_Minimo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Base_Suma_Y_Minimo:
  # La base de comparación es «la suma de la base imponible general y de la base imponible del ahorro menos el mínimo por descendientes»: 15.000,00 + 2.000,00 − 5.000,00 = 12.000,00, el límite del primer tramo de la conjunta, que da 200,00 por hijo.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Base_Suma_Y_Minimo_Frontera:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Base_Suma_Y_Minimo_Frontera:
  # La misma composición con 4.999,99 de mínimo por descendientes da 12.000,01: el primer límite ya no muerde y la cuantía baja a 100,00 por hijo.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Base_Cero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Base_Cero:
  # Base de comparación en $0, extremo inferior del primer tramo: 200,00 por hijo.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Base_Un_Centimo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Base_Un_Centimo:
  # Base de comparación en $0.01: sigue en el primer tramo, 200,00 por hijo.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Base_Negativa_Conserva_El_Signo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Base_Negativa_Conserva_El_Signo:
  # Base de comparación negativa (base general de −1.000,00): el art. 3.2 no manda acotarla, la suma se compara con su signo y cae en el tramo inferior, 200,00 por hijo (ADR 003 §4.1).
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $200.00
```

## Art. 3.2 — el tope es por hijo y se agrega al número de hijos con derecho

```catala
#[test]
declaration scope Test_W2CM03_Edu_Tope_Agregado_Dos_Hijos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Tope_Agregado_Dos_Hijos:
  # Con dos hijos con derecho el tope del art. 3.2 aplicable al total es 2 x 200,00 = 400,00, y los 400,00 de libros entran completos.
  definition result.textbook_amounts_paid equals $400.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Tope_Agregado_Tres_Hijos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Tope_Agregado_Tres_Hijos:
  # Con tres hijos y 600,00 de tope agregado (3 x 200,00) los 700,00 de libros se quedan en 600,00.
  definition result.textbook_amounts_paid equals $700.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Sin_Hijos_Con_Derecho:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Sin_Hijos_Con_Derecho:
  # Sin hijos que generen derecho al mínimo por descendientes el contador vale 0, el tope agregado es 0,00 y los 400,00 de libros no dan deducción (clase `zero_divisor`).
  definition result.textbook_amounts_paid equals $400.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 0
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

## Art. 3.1.a) — el 100 por 100 de los libros de texto

```catala
#[test]
declaration scope Test_W2CM03_Edu_Libros_Cero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Libros_Cero:
  # El 100 por 100 de un gasto de $0 en libros da 0,00.
  definition result.textbook_amounts_paid equals $0
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Libros_Un_Centimo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Libros_Un_Centimo:
  # El 100 por 100 de $0.01 de libros da 0,01: el tipo unitario no pierde el céntimo.
  definition result.textbook_amounts_paid equals $0.01
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Libros_Cien:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Libros_Cien:
  # El 100 por 100 de 100,00 de libros da 100,00, sin producto y por tanto sin redondeo.
  definition result.textbook_amounts_paid equals $100.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Libros_Decimales:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Libros_Decimales:
  # El 100 por 100 de $123.45 de libros da $123.45.
  definition result.textbook_amounts_paid equals $123.45
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $123.45
```

## Art. 3.1.b) — el 15 por 100 de las actividades

```catala
#[test]
declaration scope Test_W2CM03_Edu_Actividades_Cero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Actividades_Cero:
  # El 15 por 100 de $0 de actividades da 0,00.
  definition result.textbook_amounts_paid equals $0
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Actividades_Un_Centimo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Actividades_Un_Centimo:
  # El 15 por 100 de $0.01 es 0,0015 y se redondea al céntimo en 0,00.
  definition result.textbook_amounts_paid equals $0
  definition result.educational_activity_amounts_paid equals $0.01
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Actividades_Nueve_Centimos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Actividades_Nueve_Centimos:
  # El 15 por 100 de $0.09 es 0,0135 y da 0,01.
  definition result.textbook_amounts_paid equals $0
  definition result.educational_activity_amounts_paid equals $0.09
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Actividades_Diez_Centimos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Actividades_Diez_Centimos:
  # El 15 por 100 de $0.10 es 0,015 exacto, la mitad del céntimo, y se redondea alejándose de cero en 0,02 (`src/core/fiscal_types.catala_en.md` §4).
  definition result.textbook_amounts_paid equals $0
  definition result.educational_activity_amounts_paid equals $0.10
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.02
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Actividades_Once_Centimos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Actividades_Once_Centimos:
  # El 15 por 100 de $0.11 es 0,0165 y da 0,02.
  definition result.textbook_amounts_paid equals $0
  definition result.educational_activity_amounts_paid equals $0.11
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.02
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Actividades_Cien:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Actividades_Cien:
  # El 15 por 100 de 100,00 de actividades da 15,00.
  definition result.textbook_amounts_paid equals $0
  definition result.educational_activity_amounts_paid equals $100.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Libros_IActividades:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Libros_IActividades:
  # Los dos sumandos del art. 3.1: 100,00 de libros más el 15 por 100 de 100,00 de actividades dan 115,00, por debajo del tope de 200,00.
  definition result.textbook_amounts_paid equals $100.00
  definition result.educational_activity_amounts_paid equals $100.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $115.00
```

## Art. 3.2 y 3.3 — el tope se aplica antes de la minoración por becas

```catala
#[test]
declaration scope Test_W2CM03_Edu_Becas_Cero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Becas_Cero:
  # Sin becas, la deducción es el importe acotado: 400,00 de libros se quedan en los 200,00 del tope por hijo.
  definition result.textbook_amounts_paid equals $400.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Becas_Parciales:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Becas_Parciales:
  # Una beca de 100,00 minora el importe ya acotado: 200,00 − 100,00 = 100,00. Si la minoración se aplicara antes del tope el resultado sería 200,00.
  definition result.textbook_amounts_paid equals $400.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $100.00
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Becas_Igual_Al_Tope:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Becas_Igual_Al_Tope:
  # Una beca igual al tope deja la deducción en 0,00.
  definition result.textbook_amounts_paid equals $400.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $200.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Becas_Mayores_Que_El_Tope:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Becas_Mayores_Que_El_Tope:
  # Una beca mayor que el tope no puede volver negativa la deducción: se acota en 0,00 (ADR 003 §4.1).
  definition result.textbook_amounts_paid equals $400.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $500.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Becas_Negativas:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Becas_Negativas:
  # Una beca negativa es un dato fuera de dominio y se acota en $0: la deducción sigue siendo el tope de 200,00 y no sube a 300,00.
  definition result.textbook_amounts_paid equals $400.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals -$100.00
  assertion result.education_expenses_deduction = $200.00
```

## Clase `negative_money` — el suelo de `$0` en cada sumando del art. 3.1

```catala
#[test]
declaration scope Test_W2CM03_Edu_Negativo_Libros:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Negativo_Libros:
  # Un gasto negativo de libros aporta 0,00 en lugar de restar: sin actividades la deducción es 0,00.
  definition result.textbook_amounts_paid equals -$50.00
  definition result.educational_activity_amounts_paid equals $0
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Negativo_Libros_No_Resta_De_Actividades:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Negativo_Libros_No_Resta_De_Actividades:
  # El suelo es por sumando: −50,00 de libros y el 15 por 100 de 100,00 de actividades dan 15,00 y no −35,00.
  definition result.textbook_amounts_paid equals -$50.00
  definition result.educational_activity_amounts_paid equals $100.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Negativo_Actividades_No_Resta_De_Libros:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Negativo_Actividades_No_Resta_De_Libros:
  # Al contrario: 300,00 de libros y 100,00 negativos de actividades dejan la deducción en el tope de 200,00.
  definition result.textbook_amounts_paid equals $300.00
  definition result.educational_activity_amounts_paid equals -$100.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM03_Edu_Negativo_En_Los_Dos_Sumandos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_W2CM03_Edu_Negativo_En_Los_Dos_Sumandos:
  # Los dos sumandos negativos: la deducción es 0,00 y nunca negativa.
  definition result.textbook_amounts_paid equals -$50.00
  definition result.educational_activity_amounts_paid equals -$50.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0
  assertion result.education_expenses_deduction = $0.00
```

## Artículo 3 bis — deducción por gastos de guardería

El art. 3 bis añade el límite de base imponible del art. 13.2 de la misma ley, que no está en su texto
sino en el de las normas comunes, y los dos topes por hijo (500 euros con carácter general y 250 en el
período en que el hijo cumple 3 años).

## Art. 13.2 — límite de base imponible en tributación individual

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Individual_26999_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Individual_26999_99:
  # Individual, base imponible de 26.999,99: por debajo del límite de 27.000 euros del art. 13.2 y la deducción es el 30 por 100 de 1.000,00, 300,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Individual_27000_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Individual_27000_00:
  # Individual, base imponible de 27.000,00 exactos: «no sea superior a 27.000 euros» es `<=` y la deducción se aplica (ADR 003 §1.1).
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Individual_27000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Individual_27000_01:
  # Individual, base imponible de 27.000,01: un céntimo por encima del límite del art. 13.2 y la deducción es 0,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Individual_Base_Cero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Individual_Base_Cero:
  # Individual con base imponible en $0: el límite se cumple y la deducción es 300,00 (extremo inferior del umbral).
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Individual_Base_Un_Centimo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Individual_Base_Un_Centimo:
  # Individual con base imponible en $0.01: el límite se cumple y la deducción es 300,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

## Art. 13.2 — límite de base imponible en tributación conjunta

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Conjunta_35999_99:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Conjunta_35999_99:
  # Conjunta, base imponible de 35.999,99: por debajo del límite de 36.000 euros del art. 13.2, deducción de 300,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Conjunta_36000_00:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Conjunta_36000_00:
  # Conjunta, base imponible de 36.000,00 exactos: el límite del art. 13.2 pertenece al supuesto con derecho y la deducción es 300,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Conjunta_36000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Conjunta_36000_01:
  # Conjunta, base imponible de 36.000,01: un céntimo por encima del límite y la deducción es 0,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Conjunta_27000_01:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Conjunta_27000_01:
  # Conjunta con base imponible de 27.000,01: el límite de la conjunta es 36.000, así que la deducción sigue siendo 300,00 y los dos umbrales del art. 13.2 no son intercambiables.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Conjunta_Suma_De_Bases:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Conjunta_Suma_De_Bases:
  # El límite se mide sobre «la suma de la base imponible general y la del ahorro»: 30.000,00 + 6.000,00 = 36.000,00 y la deducción es 300,00; con 6.000,01 la suma supera el límite y es 0,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Conjunta_Suma_De_Bases_Excedida:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Conjunta_Suma_De_Bases_Excedida:
  # La misma suma con 6.000,01 de base del ahorro da 36.000,01 y retira el derecho a la deducción (0,00).
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```

## Art. 3 bis.1 — el 30 por 100 de las cantidades satisfechas

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Gastos_Cero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Gastos_Cero:
  # El 30 por 100 de $0 de gastos da 0,00.
  definition result.childcare_expenses_paid equals $0
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Gastos_Un_Centimo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Gastos_Un_Centimo:
  # El 30 por 100 de $0.01 es 0,003 y se redondea en 0,00.
  definition result.childcare_expenses_paid equals $0.01
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Gastos_Dos_Centimos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Gastos_Dos_Centimos:
  # El 30 por 100 de $0.02 es 0,006 y da 0,01.
  definition result.childcare_expenses_paid equals $0.02
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Gastos_Cinco_Centimos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Gastos_Cinco_Centimos:
  # El 30 por 100 de $0.05 es 0,015 exacto y se redondea alejándose de cero en 0,02 (`src/core/fiscal_types.catala_en.md` §4).
  definition result.childcare_expenses_paid equals $0.05
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.02
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Gastos_Mil:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Gastos_Mil:
  # El 30 por 100 de 1.000,00 de gastos de custodia da 300,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

## Art. 3 bis.1 — el máximo de 500 euros por cada hijo inscrito

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Tope_Quinientos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Tope_Quinientos:
  # Con 2.000,00 de gastos el 30 por 100 son 600,00 y el tope de 500 euros por hijo deja la deducción en 500,00.
  definition result.childcare_expenses_paid equals $2,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Tope_Justo_Por_Debajo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Tope_Justo_Por_Debajo:
  # Con 1.666,60 de gastos el 30 por 100 son 499,98 y el tope todavía no muerde.
  definition result.childcare_expenses_paid equals $1,666.60
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $499.98
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Tope_Dos_Hijos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Tope_Dos_Hijos:
  # El máximo es por cada hijo inscrito: con dos hijos y 3.000,00 de gastos el 30 por 100 son 900,00 y el tope de 2 x 500,00 deja 900,00.
  definition result.childcare_expenses_paid equals $3,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 2
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Tope_Dos_Hijos_Muerde:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Tope_Dos_Hijos_Muerde:
  # Con dos hijos y 4.000,00 de gastos el 30 por 100 son 1.200,00 y el tope de 2 x 500,00 lo deja en 1.000,00.
  definition result.childcare_expenses_paid equals $4,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 2
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $1,000.00
```

## Art. 3 bis.3 — el límite de 250 euros del hijo que cumple 3 años

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Tres_Anos_Tope_Doscientos_Cincuenta:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Tres_Anos_Tope_Doscientos_Cincuenta:
  # Un hijo que cumple 3 años en el período tiene un límite de 250 euros: el 30 por 100 de 1.000,00 son 300,00 y la deducción se queda en 250,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Tres_Anos_Sin_Morder:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Tres_Anos_Sin_Morder:
  # Con 700,00 de gastos el 30 por 100 son 210,00, por debajo del límite de 250 euros del art. 3 bis.3.
  definition result.childcare_expenses_paid equals $700.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $210.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Tres_Anos_Mezcla:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Tres_Anos_Mezcla:
  # Dos hijos, uno de ellos en el período en que cumple 3 años: el tope agregado es 500,00 x 1 + 250,00 x 1 = 750,00 y el 30 por 100 de 3.000,00 (900,00) se queda en 750,00.
  definition result.childcare_expenses_paid equals $3,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 2
  definition result.children_reaching_three_years equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Tres_Anos_Ninguno:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Tres_Anos_Ninguno:
  # El contador de hijos que cumplen 3 años en el período vale 0: el tope agregado es el de un hijo inscrito, 500,00, y el 30 por 100 de 2.000,00 se queda en 500,00 (clase `zero_divisor`).
  definition result.childcare_expenses_paid equals $2,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Sin_Hijos_Inscritos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Sin_Hijos_Inscritos:
  # Sin hijos inscritos el tope agregado es 0,00 y los 1.000,00 de gastos no generan deducción (clase `zero_divisor`).
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 0
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

## Art. 3 bis.2 — el prorrateo entre contribuyentes con derecho

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Prorrateo_Dos:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Prorrateo_Dos:
  # Dos contribuyentes con derecho: el importe ya acotado se reparte por partes iguales y la deducción es 300,00 / 2 = 150,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Prorrateo_Tres:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Prorrateo_Tres:
  # Tres contribuyentes con derecho: 300,00 / 3 = 100,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Prorrateo_Despues_Del_Tope:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Prorrateo_Despues_Del_Tope:
  # El reparto se aplica al importe ya acotado por el máximo de 500 euros: 500,00 / 2 = 250,00. Si se repartiera antes del tope el resultado sería 300,00.
  definition result.childcare_expenses_paid equals $2,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Prorrateo_Divisor_Cero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Prorrateo_Divisor_Cero:
  # Un número de contribuyentes igual a 0 es un dato fuera de dominio: el divisor se blinda con `Integer.max of (…, 1)` y la deducción no se divide (300,00), en lugar de fallar o de volverse infinita (ADR 003 §4.4).
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

## Art. 3 bis.1 — la minoración por becas y ayudas

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Becas_Parciales:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Becas_Parciales:
  # Una beca de 400,00 minora los gastos antes de aplicar el 30 por 100: 30 % x (1.000,00 − 400,00) = 180,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $400.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Becas_Iguales_Al_Gasto:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Becas_Iguales_Al_Gasto:
  # Una beca igual al gasto deja los gastos netos en 0,00 y la deducción en 0,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $1,000.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Becas_Mayores_Que_El_Gasto:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Becas_Mayores_Que_El_Gasto:
  # Una beca mayor que el gasto no puede volver negativos los gastos netos: se acotan en $0 y la deducción es 0,00 (ADR 003 §4.1).
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $1,500.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Gasto_Negativo:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Gasto_Negativo:
  # Un gasto de custodia negativo es un dato fuera de dominio: los gastos netos se acotan en $0 y la deducción es 0,00 (clase `negative_money`).
  definition result.childcare_expenses_paid equals -$100.00
  definition result.childcare_scholarships_received equals $0
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Beca_Negativa:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Beca_Negativa:
  # Una beca negativa no puede aumentar los gastos de custodia: se acota en $0 y la deducción sigue siendo 300,00 y no 330,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals -$100.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM03_Guarderia_Gasto_Negativo_Y_Beca_Negativa:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_W2CM03_Guarderia_Gasto_Negativo_Y_Beca_Negativa:
  # Los dos importes fuera de dominio a la vez: gastos netos de $0 y deducción de 0,00, nunca negativa.
  definition result.childcare_expenses_paid equals -$100.00
  definition result.childcare_scholarships_received equals -$50.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

