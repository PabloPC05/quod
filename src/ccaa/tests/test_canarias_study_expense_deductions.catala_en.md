> Using Canarias_study_expense_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CA-14 Deducciones por gastos de estudios de educación superior y por gastos de estudios no superiores

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$37,062.00` | art. 7.2, base liquidable de la cuantía incrementada | `$37,061.99`, `$37,062.00`, `$37,062.01` |
| `$46,455.00` | art. 7.3.c) y 7 bis.1, renta en tributación individual | `$46,454.99`, `$46,455.00`, `$46,455.01` |
| `$61,770.00` | art. 7.3.c) y 7 bis.1, renta en tributación conjunta | `$61,769.99`, `$61,770.00`, `$61,770.01` |
| `$8,000.00` | art. 7.3.d), renta del descendiente | `$7,999.99`, `$8,000.00`, `$8,000.01` |
| `$133.00` | art. 7 bis.1, tope del primer descendiente | `$132.99`, `$133.00`, `$133.01` |
| `$66.00` | art. 7 bis.1, tope adicional por cada restante | `$198.99` (133 + 65,99), `$199.00` (133 + 66), `$199.01` (133 + 66,01) |
| `25 años` | art. 7.1, «menor de 25 años» | `24`, `25`, `26` |

Los importes fijos del texto se prueban por su valor exacto y no como fronteras con céntimos:
`$1,800.00` y `$1,920.00` en el art. 7.2, `$900.00` en el art. 7.1.b) y el 40 % de la cuota íntegra
autonómica del art. 7.2, que se prueba con una cuota que no recorta, otra que iguala justo el límite,
otra que lo recorta y las dos fronteras de `$0` (`$0.00` y `$0.01` de cuota). El `$0` se prueba además
en `$0.00` y `$0.01` en la renta del descendiente y en el gasto del art. 7 bis.

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista vacía de los
dos *scope* —`$0.00` de deducción en los dos— y con las listas de un solo descendiente, que son la
mayoría de los casos; `negative_money` con una base imponible general negativa, que se conserva con su
signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1), con una cuota íntegra autonómica negativa, que deja el
tope del 40 % en `$0.00`, y con un gasto negativo en el art. 7 bis, que el suelo por sumando deja en
0,00 sin restar de los demás descendientes; `zero_divisor` con `taxpayers_sharing_deduction = 0` en
los dos *scope*, que el módulo acota en 1 antes de dividir (`Integer.max of (n, 1)`, ADR 003 §4.4), y
con las dos bases a `$0.00`. La clase `boundary_dates` no aplica: la spec congelada recibe la edad ya
cumplida en años (`completed_age`) y ninguna fecha, de modo que el 29 de febrero y el devengo los
resuelve el llamador con `Fiscal_types.CompletedAge` (ADR 003 §2.2 y §2.4).

Los importes esperados están calculados a mano desde los arts. 7 y 7 bis, sin ejecutar el módulo. En el
`scope` de educación superior cada descendiente aporta su cuantía —1.920 o 1.800 euros en la letra a)
según la base liquidable, 900 en la letra b)— dividida entre los contribuyentes con derecho, la suma se
arrastra en `decimal` y se acota en el 40 % de la cuota íntegra autonómica, con una sola conversión a
`money` al cerrar. En el del art. 7 bis el tope es `133 + 66 × (n − 1)` prorrateado entre los
contribuyentes y la deducción es el gasto acotado en ese tope. Los casos
`W2CA14_HE_Prorrateo_Dos_Descendientes_Siete` (2 × 1.920 / 7 = 548,57 y no 548,58) y
`W2CA14_NHE_Prorrateo_Tres` (133 / 3 = 44,33 y no 44,34) discriminan el redondeo único de los dos
*scope* (ADR 003 §3.d.1).

## Art. 7 — frontera de la base liquidable de 37.062 euros y cuantías fijas

```catala
#[test]
declaration scope Test_W2CA14_HE_Base_37062_Menos:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Base_37062_Menos:
  # Art. 7.2 y ADR 006 §6: con 37.061,99 euros de base liquidable la cuantía de la letra a) es la
  # incrementada de 1.920 euros.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $37,061.99
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
  assertion result.higher_education_deduction > $1,919.99
  assertion result.higher_education_deduction < $1,920.01
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Base_37062_Exacta:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Base_37062_Exacta:
  # Art. 7.2 y ADR 006 §6: «inferior a 37.062 euros» es `<`, así que los 37.062,00 euros exactos se
  # quedan en la cuantía general de 1.800 euros.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $37,062.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,800.00
  assertion result.higher_education_deduction > $1,799.99
  assertion result.higher_education_deduction < $1,800.01
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Base_37062_Mas:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Base_37062_Mas:
  # Art. 7.2: por encima de la frontera la cuantía general sigue siendo de 1.800 euros.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $37,062.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_ADR006_Control_Igual:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_ADR006_Control_Igual:
  # Caso de control de ADR 006 §6: base liquidable general 30.000,00 y del ahorro 7.062,00 suman
  # 37.062,00 exactos, de modo que la cuantía es de 1.800 euros. Cuota íntegra autonómica 6.000,00,
  # cuyo 40 % son 2.400,00 y no recorta.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $37,062.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,062.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $6,000.00
  assertion result.higher_education_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_ADR006_Control_Menos:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_ADR006_Control_Menos:
  # Caso de control de ADR 006 §6: la misma declaración con base del ahorro de 7.061,99 suma
  # 37.061,99 y la cuantía pasa a 1.920 euros: la frontera vale 120,00 euros y se mide en el céntimo.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $37,061.99
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,061.99
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $6,000.00
  assertion result.higher_education_deduction = $1,920.00
```

## Art. 7.3.c) — límite de renta del contribuyente

```catala
#[test]
declaration scope Test_W2CA14_HE_Ind_46455_Menos:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Ind_46455_Menos:
  # Art. 7.3.c) y ADR 003 §1.1: 40.000,00 + 6.454,99 = 46.454,99 está dentro del límite individual.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,454.99
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Ind_46455_Exacto:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Ind_46455_Exacto:
  # Art. 7.3.c): «por importe superior a 46.455 euros» deja fuera solo lo que excede, así que los
  # 46.455,00 euros exactos conservan la deducción (`<=`).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Ind_46455_Mas:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Ind_46455_Mas:
  # Art. 7.3.c): el céntimo siguiente retira la deducción entera.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Conj_61770_Menos:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Conj_61770_Menos:
  # Art. 7.3.c): en tributación conjunta el umbral es de 61.770,00 euros y 50.000,00 + 11.769,99 está
  # dentro.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,769.99
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Conj_61770_Exacto:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Conj_61770_Exacto:
  # Art. 7.3.c): los 61.770,00 euros exactos de la unidad familiar conservan la deducción.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```


```catala
#[test]
declaration scope Test_W2CA14_HE_Conj_61770_Mas:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Conj_61770_Mas:
  # Art. 7.3.c): un céntimo más en tributación conjunta retira la deducción.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.01
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

## Art. 7.3.d) — frontera de 8.000 euros del descendiente

```catala
#[test]
declaration scope Test_W2CA14_HE_Renta_Desc_8000_Menos:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Renta_Desc_8000_Menos:
  # Art. 7.3.d): 7.999,99 euros de renta del descendiente están dentro del límite.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $7,999.99
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Renta_Desc_8000_Exacto:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Renta_Desc_8000_Exacto:
  # Art. 7.3.d): los 8.000,00 euros exactos conservan la deducción (`<=`).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $8,000.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Renta_Desc_8000_Mas:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Renta_Desc_8000_Mas:
  # Art. 7.3.d): un céntimo por encima de 8.000,00 euros retira la deducción.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $8,000.01
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Renta_Desc_Un_Centimo:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Renta_Desc_Un_Centimo:
  # Art. 7.3.d): la frontera del `$0` en `$0.01` de renta del descendiente, que sigue dando derecho.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.01
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

## Art. 7.1 — edad, soltería y dependencia económica

```catala
#[test]
declaration scope Test_W2CA14_HE_Edad_24:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Edad_24:
  # Art. 7.1: con 24 años cumplidos a la fecha de devengo el descendiente es «menor de 25 años».
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 24
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Edad_25:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Edad_25:
  # Art. 7.1: «menor de 25 años» es `<`, así que los 25 años cumplidos ya no dan derecho.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 25
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Edad_26:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Edad_26:
  # Art. 7.1: por encima de los 25 años tampoco hay derecho.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 26
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_No_Soltero:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_No_Soltero:
  # Art. 7.1: el descendiente o adoptado ha de ser soltero.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: false
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_No_Dependiente:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_No_Dependiente:
  # Art. 7.1: el descendiente ha de «depender económicamente» del contribuyente.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

## Art. 7.3.a) y b) — curso completo, 30 créditos y oferta pública en la isla

```catala
#[test]
declaration scope Test_W2CA14_HE_Curso_Incompleto:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Curso_Incompleto:
  # Art. 7.3.a): «cuando los estudios no abarquen un curso académico completo o un mínimo de 30
  # créditos» no procede la letra a) del apartado 1.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: false
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Oferta_Publica_Isla:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Oferta_Publica_Isla:
  # Art. 7.3.b): si en la isla de residencia existe oferta educativa pública de esos estudios, el
  # traslado no da derecho a la letra a).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: true
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

## Art. 7.1.b) — 900 euros en la misma isla con traslado de domicilio

```catala
#[test]
declaration scope Test_W2CA14_HE_Letra_B_900:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Letra_B_900:
  # Art. 7.1.b): 900 euros para quien cursa en su misma isla trasladando el domicilio a una vivienda
  # arrendada, colegio mayor o residencia de estudiantes.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: false
       -- moved_domicile_within_the_island: true
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $900.00
  assertion result.higher_education_deduction > $899.99
  assertion result.higher_education_deduction < $900.01
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Letra_B_Sin_Requisitos_73ab:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Letra_B_Sin_Requisitos_73ab:
  # Art. 7.3, último párrafo: a la letra b) solo le alcanzan las letras c) y d), de modo que ni el
  # curso incompleto ni la oferta pública en la isla le quitan los 900 euros.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: false
       -- moved_domicile_within_the_island: true
       -- full_course_or_minimum_30_credits: false
       -- public_offering_on_residence_island: true
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Letra_B_Renta_Contribuyente_Mas:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Letra_B_Renta_Contribuyente_Mas:
  # Art. 7.3, último párrafo, y letra c): la renta de la unidad familiar por encima del umbral sí le
  # quita los 900 euros a la letra b).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: false
       -- moved_domicile_within_the_island: true
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Letra_B_Renta_Descendiente_Mas:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Letra_B_Renta_Descendiente_Mas:
  # Art. 7.3, último párrafo, y letra d): la renta del descendiente por encima de 8.000,00 euros
  # también le quita los 900 euros a la letra b).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: false
       -- moved_domicile_within_the_island: true
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $8,000.01
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Sin_Traslado_Ni_Fuera:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Sin_Traslado_Ni_Fuera:
  # Art. 7.1: quien cursa en su isla sin trasladar el domicilio no está en ninguna de las dos letras.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: false
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

## Art. 7.2 — el 40 % de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CA14_HE_Cuota_40_No_Recorta:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Cuota_40_No_Recorta:
  # Art. 7.2: con cuota íntegra autonómica de 6.000,00 euros el 40 % son 2.400,00 y la deducción de
  # 1.920,00 no se recorta.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $6,000.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Cuota_40_Igual:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Cuota_40_Igual:
  # Art. 7.2: una cuota de 4.800,00 euros da un tope de 1.920,00, exactamente la cuantía de la letra
  # a), que se concede íntegra.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $4,800.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Cuota_40_Recorta:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Cuota_40_Recorta:
  # Art. 7.2: una cuota de 4.799,98 euros da un tope de 1.919,99 —40 % de 4.799,98 = 1.919,992, que
  # redondea al céntimo una sola vez (ADR 003 §3.d.1)— y la deducción se acota en él.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $4,799.98
  assertion result.higher_education_deduction = $1,919.99
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Cuota_Cero:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Cuota_Cero:
  # Art. 7.2: la frontera del `$0` en `$0.00` de cuota íntegra autonómica; el tope es 0,00.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $0.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Cuota_Un_Centimo:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Cuota_Un_Centimo:
  # Art. 7.2: la frontera del `$0` en `$0.01` de cuota íntegra autonómica; el 40 % de un céntimo es
  # 0,004 y el tope redondeado al céntimo es 0,00.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $0.01
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Cuota_Negativa:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Cuota_Negativa:
  # Art. 7.2 y ADR 003 §4.1: una cuota íntegra autonómica negativa deja el tope en 0,00 y la deducción
  # no resta.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.higher_education_deduction = $0.00
```

## Art. 7.4 — prorrateo entre los contribuyentes con derecho

```catala
#[test]
declaration scope Test_W2CA14_HE_Prorrateo_Dos:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Prorrateo_Dos:
  # Art. 7.4: 1.920,00 euros entre dos contribuyentes con derecho son 960,00.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $960.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Prorrateo_Tres:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Prorrateo_Tres:
  # Art. 7.4: 1.920,00 euros entre tres contribuyentes con derecho son 640,00.
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $640.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Prorrateo_Dos_Descendientes_Siete:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Prorrateo_Dos_Descendientes_Siete:
  # Arts. 7.1 y 7.4: dos descendientes fuera de la isla, cada uno de 1.920,00 / 7 = 274,2857…; la
  # suma es 548,5714… y el único redondeo al cierre da 548,57 y no los 548,58 de redondear cada
  # sumando (ADR 003 §3.d.1).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 7
     };
     Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 22
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 7
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $548.57
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Divisor_Cero:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Divisor_Cero:
  # Art. 7.4 y ADR 003 §4.4: un número de contribuyentes fuera de contrato (0) se acota en 1 antes
  # de dividir, así que la deducción no se divide y no revienta (clase `zero_divisor`).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

## Listas vacías, varios descendientes y bases negativas

```catala
#[test]
declaration scope Test_W2CA14_HE_Lista_Vacia:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Lista_Vacia:
  # Art. 7.1: sin descendientes la lista llega vacía y la deducción es 0,00 (clase
  # `empty_and_singleton_list`).
  definition result.students equals
    []
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Dos_Descendientes_A_Y_B:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Dos_Descendientes_A_Y_B:
  # Arts. 7.1.a) y 7.1.b): un descendiente fuera de la isla (1.920,00) y otro en la misma isla con
  # traslado (900,00) suman 2.820,00, por debajo del tope del 40 % de 10.000,00 euros (4.000,00).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     };
     Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: false
       -- moved_domicile_within_the_island: true
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 23
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $2,820.00
```

```catala
#[test]
declaration scope Test_W2CA14_HE_Base_General_Negativa:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction
scope Test_W2CA14_HE_Base_General_Negativa:
  # Art. 7.3.c) y ADR 003 §4.1: una base imponible general negativa se conserva con su signo, así que
  # −5.000,00 + 10.000,00 = 5.000,00 está dentro del límite y la deducción se concede (clase
  # `negative_money`).
  definition result.students equals
    [Canarias_study_expense_deductions.CanariasHigherEducationStudent {
       -- studies_outside_residence_island: true
       -- moved_domicile_within_the_island: false
       -- full_course_or_minimum_30_credits: true
       -- public_offering_on_residence_island: false
       -- student_income: $0.00
       -- completed_age: 20
       -- single: true
       -- economically_dependent: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

## Art. 7 bis — fronteras de 133 y 66 euros

```catala
#[test]
declaration scope Test_W2CA14_NHE_Uno_133_Menos:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Uno_133_Menos:
  # Art. 7 bis.1: un gasto de 132,99 euros, por debajo del tope de 133 euros del primer descendiente,
  # se deduce entero.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $132.99
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $132.99
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Uno_133_Exacto:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Uno_133_Exacto:
  # Art. 7 bis.1: un gasto de 133,00 euros coincide con el tope del primer descendiente.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $133.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Uno_133_Mas:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Uno_133_Mas:
  # Art. 7 bis.1: un gasto de 133,01 euros se acota en el tope de 133,00.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $133.01
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Dos_199_Menos:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Dos_199_Menos:
  # Art. 7 bis.1: con dos descendientes el tope es 133 + 66 = 199 euros; un gasto de 133,00 + 65,99 =
  # 198,99 se deduce entero.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $133.00
       -- taxpayers_sharing_deduction: 1
     };
     Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $65.99
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $198.99
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Dos_199_Exacto:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Dos_199_Exacto:
  # Art. 7 bis.1: los 66 euros adicionales del segundo descendiente, 133,00 + 66,00 = 199,00, caben
  # justos en el tope.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $133.00
       -- taxpayers_sharing_deduction: 1
     };
     Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $66.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $199.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Dos_199_Mas:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Dos_199_Mas:
  # Art. 7 bis.1: 133,00 + 66,01 = 199,01 euros de gasto se acotan en el tope de 199,00.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $133.00
       -- taxpayers_sharing_deduction: 1
     };
     Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $66.01
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $199.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Tres_265:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Tres_265:
  # Art. 7 bis.1: con tres descendientes el tope es 133 + 2 × 66 = 265 euros; un gasto de 300,00 se
  # acota en él.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $100.00
       -- taxpayers_sharing_deduction: 1
     };
     Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $100.00
       -- taxpayers_sharing_deduction: 1
     };
     Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $100.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $265.00
```

## Art. 7 bis.1, párrafo segundo — límite de renta

```catala
#[test]
declaration scope Test_W2CA14_NHE_Ind_46455_Menos:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Ind_46455_Menos:
  # Art. 7 bis.1, párrafo segundo: 40.000,00 + 6.454,99 = 46.454,99 está dentro del límite individual.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,454.99
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Ind_46455_Exacto:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Ind_46455_Exacto:
  # Art. 7 bis.1, párrafo segundo: los 46.455,00 euros exactos conservan la deducción (`<=`).
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Ind_46455_Mas:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Ind_46455_Mas:
  # Art. 7 bis.1, párrafo segundo: el céntimo siguiente retira la deducción entera.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Conj_61770_Menos:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Conj_61770_Menos:
  # Art. 7 bis.1, párrafo segundo: en conjunta el umbral es de 61.770,00 euros y 50.000,00 +
  # 11.769,99 está dentro.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,769.99
  definition result.filing_mode equals Joint
  assertion result.non_higher_education_deduction = $133.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Conj_61770_Exacto:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Conj_61770_Exacto:
  # Art. 7 bis.1, párrafo segundo: los 61.770,00 euros exactos de la unidad familiar conservan la
  # deducción.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  assertion result.non_higher_education_deduction = $133.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Conj_61770_Mas:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Conj_61770_Mas:
  # Art. 7 bis.1, párrafo segundo: un céntimo más en conjunta retira la deducción.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.01
  definition result.filing_mode equals Joint
  assertion result.non_higher_education_deduction = $0.00
```

## Art. 7 bis.2 — prorrateo del tope y de la deducción

```catala
#[test]
declaration scope Test_W2CA14_NHE_Prorrateo_Dos:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Prorrateo_Dos:
  # Art. 7 bis.2: el tope de 133 euros de un descendiente, repartido «por partes iguales» entre dos
  # contribuyentes, es 66,50, y el gasto de 200,00 se acota en él.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $66.50
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Prorrateo_Tres:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Prorrateo_Tres:
  # Art. 7 bis.2: 133 / 3 = 44,3333… y el único redondeo al cierre da 44,33 y no 44,34 (ADR 003
  # §3.d.1).
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $44.33
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Prorrateo_Maximo_Lista:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Prorrateo_Maximo_Lista:
  # Art. 7 bis.2: el número de contribuyentes es una circunstancia de la declaración y el módulo se
  # queda con el mayor de los declarados en la lista (3), así que el tope de dos descendientes,
  # 133 + 66 = 199, se divide entre tres y son 66,33 (nota 10 de la cabecera del módulo).
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 1
     };
     Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $66.33
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Divisor_Cero:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Divisor_Cero:
  # Art. 7 bis.2 y ADR 003 §4.4: un número de contribuyentes fuera de contrato (0) se acota en 1
  # antes de dividir (clase `zero_divisor`), así que el tope del primer descendiente se concede
  # entero.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $200.00
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```

## Listas vacías, gastos en cero y gastos negativos

```catala
#[test]
declaration scope Test_W2CA14_NHE_Lista_Vacia:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Lista_Vacia:
  # Art. 7 bis.1: sin descendientes la lista llega vacía, el tope es 0,00 —no los 67 euros de la
  # fórmula con n = 0— y la deducción también (clase `empty_and_singleton_list`).
  definition result.school_expenses equals
    []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Gasto_Cero:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Gasto_Cero:
  # Art. 7 bis.1: la frontera del `$0` en `$0.00` de gasto justificado.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $0.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Gasto_Un_Centimo:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Gasto_Un_Centimo:
  # Art. 7 bis.1: la frontera del `$0` en `$0.01` de gasto, que se deduce entero.
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $0.01
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CA14_NHE_Gasto_Negativo:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction
scope Test_W2CA14_NHE_Gasto_Negativo:
  # Art. 7 bis.1 y ADR 003 §4.1: un gasto negativo se acota en 0,00 por sumando, así que no resta de
  # los demás descendientes y la deducción es el gasto del segundo (clase `negative_money`).
  definition result.school_expenses equals
    [Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: -$50.00
       -- taxpayers_sharing_deduction: 1
     };
     Canarias_study_expense_deductions.CanariasSchoolExpense {
       -- deductible_expenses: $100.00
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $100.00
```
