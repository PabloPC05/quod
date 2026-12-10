> Using Madrid_foster_care_deductions
> Using Fiscal_types

# Tests (Coder) — W2-M-06 Deducción por acogimiento familiar de menores y por acogimiento no remunerado de mayores de 65 años y/o con discapacidad (arts. 6 y 7)

Los importes del ticket son **cuantías fijas** —618,60, 773,25 y 927,90 euros por el primer, segundo y
tercer menor en acogimiento familiar (art. 6.1) y 1.546,50 euros por persona acogida (art. 7.1)—, no
umbrales que se comparen con una base: se suman y se prorratean, así que cada test afirma el importe
exacto que resulta del supuesto y no hay `u - 0,01` / `u + 0,01` sobre ellos.

Los umbrales que sí existen en el texto son:

- **183 días** de acogimiento («más de ciento ochenta y tres días», art. 6.1 y 7.1): el umbral es un
  entero, de modo que la frontera se prueba con `182` (por debajo), `183` (el umbral exacto, que **no**
  da derecho porque la fórmula es «más de») y `184` (por encima), que es el `u-1` / `u` / `u+1` de un
  rango entero (ADR 003 §1.2.4).
- **65 años** de edad («mayor de sesenta y cinco años», art. 7.1 y 7.2): «mayor de» es edad cumplida
  `>= 65` (ADR 002 y ADR 003 §1.1 y §1.3), así que la frontera se prueba con `64`, `65` y `66`.
- **33 por 100** de discapacidad («igual o superior al 33 por 100», art. 7.1): la frontera llega como
  `Fiscal_types.DisabilityLevel` (art. 60.3 LIRPF), y sus tres constructores son los tres puntos:
  `None` (por debajo del 33 %), `Between33And65` (el 33 %) y `AtLeast65` (por encima).
- **4.º grado** de parentesco («grado igual o inferior al cuarto», art. 7.2): la frontera se prueba con
  `3`, `4` y `5`, y además con `0`, que es la precondición con la que el llamador declara que no existe
  vínculo.

Clases de entrada obligatorias del ticket:

- `zero_divisor`: `taxpayers_sharing_deduction = 0` es un valor fuera de contrato (la precondición del
  `scope` es un entero ≥ 1) y la guarda `Integer.max of (…, 1)` lo convierte en un divisor 1, en los dos
  `scope`.
- `empty_and_singleton_list`: lista vacía de menores y de personas acogidas, y listas de un solo
  elemento de cada tipo.

Casos propios de estos artículos: el menor adoptado en el período, que no computa para el número de
orden ni genera deducción (art. 6.2 y 6.3), y la exclusión del art. 7.2, que solo alcanza al acogido
mayor de 65 años ligado por consanguinidad o afinidad de grado igual o inferior al cuarto —una persona
con discapacidad menor de 65 años ligada por parentesco sí genera derecho—.

Los contadores negativos (`foster_care_days`, `taxpayers_sharing_deduction` y `relationship_degree`)
son datos fuera de dominio que el precepto no regula: se fija que un número negativo de días o de
contribuyentes no produce un importe negativo ni invierte el signo de la deducción, y que la guarda
`Integer.max of (…, 1)` lleva cualquier divisor negativo a 1.

## Artículo 6 — deducción por acogimiento familiar de menores

```catala
#[test]
declaration scope Test_Art6_Empty_List:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin menores en acogimiento familiar
  # no hay ninguna cuantía que sumar y la deducción es cero.
  definition result.fostered_minors equals []
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art6_Single_Minor_184_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Single_Minor_184_Days:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento, y `u+1` del umbral
  # de 183 días: 184 días de acogimiento dan derecho a la cuantía de la letra a).
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 184
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Art6_Single_Minor_183_Days_Exact:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Single_Minor_183_Days_Exact:
  # `u` del umbral de 183 días: el art. 6.1 exige convivir «más de ciento ochenta y tres
  # días», así que los 183 exactos no llegan al umbral (ADR 003 §1.1, fórmula «más de») y
  # el menor no genera deducción.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 183
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art6_Single_Minor_182_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Single_Minor_182_Days:
  # `u-1` del umbral de 183 días: por debajo del umbral tampoco hay deducción, ni para el
  # menor ni para el número de orden del art. 6.2.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 182
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art6_Second_Minor:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Second_Minor:
  # Art. 6.1 a) y b): primer menor 618,60 euros y segundo menor 773,25 euros. El número de
  # orden es la posición en la lista del llamador (decisión 1 del módulo).
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     };
     Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 190
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $1,391.85
```

```catala
#[test]
declaration scope Test_Art6_Third_And_Successive_Minors:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Third_And_Successive_Minors:
  # Art. 6.1 c): 927,90 euros por el tercer menor «o sucesivo», de modo que el cuarto y los
  # siguientes repiten la cuantía del tercero: 618,60 + 773,25 + 927,90 + 927,90.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 300
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     };
     Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 250
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     };
     Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     };
     Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 184
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $3,247.65
```

```catala
#[test]
declaration scope Test_Art6_Adopted_Minor_Does_Not_Count_For_The_Ordinal:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Adopted_Minor_Does_Not_Count_For_The_Ordinal:
  # Art. 6.2, párrafo segundo: «En ningún caso, se computarán los menores que hayan sido
  # adoptados durante dicho período impositivo por el contribuyente», y art. 6.3: el
  # acogimiento preadoptivo en que se produce la adopción no da lugar a esta deducción. El
  # primer menor de la lista no computa, así que el que queda con derecho ocupa el primer
  # puesto y cobra 618,60 euros, no 773,25.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 300
       -- adopted_during_period: true
       -- taxpayers_sharing_deduction: 1
     };
     Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Art6_All_Minors_Adopted:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_All_Minors_Adopted:
  # Si todos los menores han sido adoptados en el período no queda ninguna persona con
  # derecho (art. 6.2 y 6.3) y la deducción es cero, sin perjuicio de la deducción del
  # art. 4 que aplica su propio `scope`.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 365
       -- adopted_during_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art6_Prorated_Between_Two_Taxpayers:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Prorated_Between_Two_Taxpayers:
  # Art. 6.4: el importe se prorratea por partes iguales en la declaración de cada uno de
  # los cónyuges o miembros de la unión de hecho que tributen individualmente:
  # 618,60 / 2 = 309,30 euros.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $309.30
```

```catala
#[test]
declaration scope Test_Art6_Prorated_Single_Rounding_Of_The_Sum:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Prorated_Single_Rounding_Of_The_Sum:
  # Art. 6.1 y 6.4 con dos menores prorrateados entre dos contribuyentes:
  # 618,60 / 2 = 309,30 y 773,25 / 2 = 386,625. La cadena se compone en `decimal` y el
  # redondeo a `money` es único, al final de la suma: 695,925 -> 695,93 euros (ADR 003
  # §3.c.1 y §3.d.1). Redondear por persona antes de sumar daría el mismo céntimo aquí, pero
  # la regla que se fija es la del redondeo único.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 2
     };
     Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $695.93
```

```catala
#[test]
declaration scope Test_Art6_Zero_Divisor:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Zero_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction = 0` está fuera de contrato (la
  # precondición es un entero ≥ 1) y la guarda `Integer.max of (…, 1)` lo convierte en un
  # divisor 1, de modo que el importe queda entero en lugar de dividir por cero.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Art6_Income_Limit_Not_Met:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Income_Limit_Not_Met:
  # Art. 18.1, párrafo primero: por encima de 26.414,22 euros de base imponible individual
  # (37.322,20 en conjunta) no se aplica la deducción del art. 6. El límite llega resuelto
  # del ticket W2-M-17 como booleano.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals false
  assertion result.family_foster_care_deduction = $0.00
```

## Artículo 7 — deducción por acogimiento no remunerado de mayores de 65 años y/o con discapacidad

```catala
#[test]
declaration scope Test_Art7_Empty_List:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin personas acogidas no hay cuantía.
  definition result.fostered_persons equals []
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art7_Over_65_Single_Person:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Over_65_Single_Person:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento, y `u` del umbral de 65
  # años: 65 años exactos cumplen «mayor de sesenta y cinco años» (ADR 002 y ADR 003 §1.3)
  # y la persona acogida genera los 1.546,50 euros del art. 7.1.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 65
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Age_64_Without_Disability:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Age_64_Without_Disability:
  # `u-1` del umbral de 65 años: con 64 años cumplidos y sin discapacidad acreditada la
  # persona no es «mayor de sesenta y cinco años» ni tiene el 33 por 100 del art. 7.1, así
  # que no genera deducción.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 64
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art7_Age_66:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Age_66:
  # `u+1` del umbral de 65 años: por encima del umbral la cuantía es la misma del art. 7.1,
  # sin escalones.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 66
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Under_65_With_33_Percent_Disability:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Under_65_With_33_Percent_Disability:
  # `u` del umbral del 33 por 100: `Between33And65` es el grado igual o superior al 33 por
  # 100 del art. 7.1, así que una persona de 40 años con ese grado genera la deducción; la
  # edad no es una segunda condición acumulativa, porque el precepto une los dos supuestos
  # con «o».
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 40
       -- disability_level: Between33And65
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Under_65_With_At_Least_65_Percent_Disability:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Under_65_With_At_Least_65_Percent_Disability:
  # `u+1` del umbral del 33 por 100: el grado `AtLeast65` supera el 33 por 100 y la cuantía
  # del art. 7.1 no distingue entre grados.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 30
       -- disability_level: AtLeast65
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Days_183_Exact:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Days_183_Exact:
  # `u` del umbral de 183 días: el art. 7.1 exige convivir «más de ciento ochenta y tres
  # días al año», de modo que los 183 exactos no dan derecho (ADR 003 §1.1).
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 183
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art7_Days_184:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Days_184:
  # `u+1` del umbral de 183 días: un día más de convivencia ya cumple el requisito.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 184
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Regional_Grants_Received:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Regional_Grants_Received:
  # Art. 7.1: la deducción solo procede «cuando no diera lugar a la obtención de ayudas o
  # subvenciones de la Comunidad de Madrid». Si el acogimiento dio lugar a esas ayudas, la
  # persona no genera derecho.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: true
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art7_Over_65_Kinship_Third_Degree:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Over_65_Kinship_Third_Degree:
  # Art. 7.2: el acogimiento de un mayor de 65 años ligado al contribuyente por
  # consanguinidad o afinidad de grado igual o inferior al cuarto no da derecho. Con grado 3
  # la exclusión opera.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 3
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art7_Over_65_Kinship_Fourth_Degree:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Over_65_Kinship_Fourth_Degree:
  # `u` del umbral del cuarto grado: el art. 7.2 alcanza al parentesco de grado «igual o
  # inferior al cuarto», de modo que el cuarto grado también queda excluido.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 4
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art7_Over_65_Kinship_Fifth_Degree:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Over_65_Kinship_Fifth_Degree:
  # `u+1` del umbral del cuarto grado: un grado superior al cuarto queda fuera de la
  # exclusión del art. 7.2 y el acogido genera la deducción.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 5
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Over_65_No_Kinship_Degree_Zero:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Over_65_No_Kinship_Degree_Zero:
  # Precondición de `relationship_degree`: 0 declara que no existe vínculo de parentesco, de
  # modo que el acogido mayor de 65 años sí genera la deducción. Sin esta lectura, un dato de
  # «sin vínculo» codificado con 0 quedaría excluido por el art. 7.2, que solo habla de
  # parentesco de consanguinidad o afinidad.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Under_65_With_Disability_And_Kinship:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Under_65_With_Disability_And_Kinship:
  # Alcance de la exclusión del art. 7.2: solo alcanza al «supuesto de acogimiento de mayores
  # de sesenta y cinco años». Una persona de 40 años con el 33 por 100 de discapacidad ligada
  # al contribuyente por parentesco de segundo grado sí genera la deducción.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 40
       -- disability_level: Between33And65
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 2
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Two_Persons_One_Excluded_By_Kinship:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Two_Persons_One_Excluded_By_Kinship:
  # Art. 7.1 y 7.2 con dos personas acogidas: la mayor de 65 años ligada por parentesco de
  # primer grado no genera derecho y la otra, que cumple el art. 7.1 sin vínculo, sí. Queda
  # una cuantía de 1.546,50 euros.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 80
       -- disability_level: None
       -- foster_care_days: 300
       -- received_regional_grants: false
       -- relationship_degree: 1
       -- taxpayers_sharing_deduction: 1
     };
     Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 67
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Prorated_Among_Three_Taxpayers:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Prorated_Among_Three_Taxpayers:
  # Art. 7.3: cuando la persona acogida genera el derecho para más de un contribuyente
  # simultáneamente, el importe se prorratea por partes iguales: 1.546,50 / 3 = 515,50 euros.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $515.50
```

```catala
#[test]
declaration scope Test_Art7_Zero_Divisor:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Zero_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction = 0` está fuera de contrato (la
  # precondición es un entero ≥ 1) y la guarda `Integer.max of (…, 1)` lo convierte en un
  # divisor 1, de modo que el importe queda entero en lugar de dividir por cero.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Art7_Income_Limit_Not_Met:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Income_Limit_Not_Met:
  # Art. 18.1, párrafo primero: el límite de base imponible se aplica también a la deducción
  # del art. 7. El booleano llega resuelto del ticket W2-M-17.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: 200
       -- received_regional_grants: false
       -- relationship_degree: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals false
  assertion result.unpaid_elderly_foster_care_deduction = $0.00
```

## Contadores negativos fuera de dominio

```catala
#[test]
declaration scope Test_Art6_Negative_Foster_Care_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Negative_Foster_Care_Days:
  # Un número de días negativo es un dato fuera de dominio que el precepto no regula: no
  # llega al umbral «más de 183 días» y el menor no genera deducción, sin que el `scope`
  # recorte el contador a cero (ADR 003 §4.4: la precondición es del llamador).
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: -1
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art6_Negative_Taxpayers:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Art6_Negative_Taxpayers:
  # Un número negativo de contribuyentes está fuera de la precondición (entero ≥ 1) y la
  # guarda `Integer.max of (…, 1)` lo lleva a 1: el importe queda entero y no se invierte el
  # signo de la deducción.
  definition result.fostered_minors equals
    [Madrid_foster_care_deductions.MadridFosteredMinor {
       -- foster_care_days: 200
       -- adopted_during_period: false
       -- taxpayers_sharing_deduction: -2
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Art7_Negative_Days_And_Degree:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Art7_Negative_Days_And_Degree:
  # Persona de 70 años con días negativos: tampoco alcanza el umbral de 183 días ni genera
  # deducción. El grado negativo no interviene porque el filtro ya la ha descartado por los
  # días; se fija así que ningún contador negativo produce un importe.
  definition result.fostered_persons equals
    [Madrid_foster_care_deductions.MadridFosteredPerson {
       -- age: 70
       -- disability_level: None
       -- foster_care_days: -10
       -- received_regional_grants: false
       -- relationship_degree: -1
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0.00
```
